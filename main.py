"""Apify Actor: Telegram channel search and stats, served by the Gramdex API (https://gramdex.online).

Buyers pay per result through Apify's pay-per-event pricing (event "result"); Apify bills them and pays Gramdex.
The Gramdex API key lives in the Actor's secret environment variable GRAMDEX_API_KEY, never in the input."""
import asyncio
import os
import re

import httpx
from apify import Actor

API = os.environ.get("GRAMDEX_API_URL", "https://gramdex.online/api/v1").rstrip("/")
USERNAME = re.compile(r"(?:https?://)?(?:t|telegram)\.me/(?:s/)?([A-Za-z0-9_]{4,32})|@?([A-Za-z][A-Za-z0-9_]{3,31})$")


def _name(raw):
    m = USERNAME.search((raw or "").strip())
    return (m.group(1) or m.group(2)) if m else None


async def _get(client, path, params=None):
    for attempt in range(4):  # a busy minute on the API: wait and try again
        r = await client.get(API + path, params=params)
        if r.status_code == 429 and attempt < 3:
            await asyncio.sleep(15 * (attempt + 1))
            continue
        if r.status_code == 404:
            return None
        if r.status_code in (400, 401, 403):
            try:
                detail = r.json().get("detail")
            except ValueError:
                detail = r.text[:200]
            raise ValueError(f"Gramdex API: {detail}")
        r.raise_for_status()
        return r.json()


async def _emit(items, left, event="channel"):
    """Push and charge, never past the run's cap or the buyer's spending limit. Returns how many went out."""
    items = items[:left]
    if not items:
        return 0
    # pushed and charged together: Apify stores only as many as the buyer's spending limit allows
    res = await Actor.push_data(items, charged_event_name=event)
    if res is not None and res.event_charge_limit_reached:
        return -1  # the buyer's maximum spend for this run is reached
    return len(items)


async def main():
    async with Actor:
        inp = await Actor.get_input() or {}
        key = os.environ.get("GRAMDEX_API_KEY", "")
        if not key:
            await Actor.fail(status_message="This Actor is not configured: GRAMDEX_API_KEY is missing.")
            return
        mode, cap = inp.get("mode", "search"), max(1, min(int(inp.get("maxResults") or 100), 10000))
        done = 0
        try:
            done = await _run(inp, key, mode, cap)
        except ValueError as e:  # a wrong input: tell the buyer in plain words instead of a stack trace
            await Actor.fail(status_message=str(e))
            return
        await Actor.set_status_message(f"{done} results")
        Actor.log.info("Done: %s results", done)


async def _run(inp, key, mode, cap):
    done = 0
    async with httpx.AsyncClient(timeout=60, headers={"X-API-Key": key, "User-Agent": "gramdex-apify-actor/1.0"}) as client:
        if mode == "channels":
            for raw in inp.get("usernames") or []:
                name = _name(raw)
                if not name or done >= cap:
                    continue
                item = await _get(client, f"/channels/{name}")
                n = await _emit([item] if item else [], cap - done)
                if n < 0:
                    break
                done += n
        elif mode == "posts":
            q = (inp.get("query") or "").strip()
            if not q:
                raise ValueError("The posts mode needs words to search for.")
            for page in range(1, 51):
                params = {"q": q, "days": int(inp.get("days") or 0), "page": page}
                langs = inp.get("languages") or []
                if langs:
                    params["lang"] = langs[0]
                data = await _get(client, "/posts", params) or {}
                rows = data.get("results") or []
                n = await _emit(rows, cap - done, "post")
                if n < 0:
                    break
                done += n
                if not rows or done >= cap or page * 50 >= (data.get("total") or 0):
                    break
        else:
            params = [("q", inp.get("query") or ""), ("sort", inp.get("sort") or "subs")]
            params += [("lang", c) for c in inp.get("languages") or []] + [("kind", k) for k in inp.get("kinds") or []]
            for k, v in (("cat", inp.get("category")), ("smin", inp.get("minSubscribers")), ("smax", inp.get("maxSubscribers"))):
                if v not in (None, ""):
                    params.append((k, v))
            for page in range(1, 501):
                data = await _get(client, "/channels", params + [("page", page)]) or {}
                rows = data.get("results") or []
                n = await _emit(rows, cap - done)
                if n < 0:
                    break
                done += n
                if not rows or done >= cap or page * (data.get("per_page") or 30) >= (data.get("total") or 0):
                    break
    return done


if __name__ == "__main__":
    asyncio.run(main())
