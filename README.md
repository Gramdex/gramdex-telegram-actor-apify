# Telegram Channel Scraper: Search, Stats & Posts

Find Telegram channels, groups and bots by topic, language and size. Every result comes with stats that we **measured ourselves**, not the numbers a chat claims about itself: the language it really posts in, subscribers and growth, posts per day, engagement, and how often other channels cite it. You can also search the text of public channel posts.

**No Telegram account, phone number, API ID or proxies needed.** Results come from [Gramdex](https://gramdex.online), an index of more than 100,000 Telegram chats in dozens of languages. New chats are added every day and existing ones are measured again all the time.

## Why this Actor

- **Fast and reliable.** It doesn't scrape Telegram live, so you don't get blocked, logged out or rate limited. A search of 1,000 channels takes seconds.
- **Measured stats.** The language comes from what a chat actually posts, not from its title. Growth comes from subscriber history. The citation index shows how often other channels forward or link it, so you can tell real influence from bought subscribers.
- **Clean, structured output.** One row per chat, the same fields every time, ready for a spreadsheet, a CRM or your own code.
- **Light on cost.** It runs in 256 MB and finishes in seconds, and **Maximum results** caps every run.

## What you can do

| Mode | What you get |
|---|---|
| **Search channels, groups and bots** | Chats matching your words, languages, kinds, category and subscriber range, sorted by size, growth, engagement, activity, newest, quality or citation index |
| **Stats for specific channels** | Paste usernames or t.me links and get full stats, plus 90 days of subscriber history for each |
| **Search posts** | What public channels wrote, with `AND`, `OR`, `NOT`, `"exact phrases"` and `word*` prefixes |

## Use cases

- **Telegram advertising.** Build a list of channels in your niche and language, filter by size and engagement, and leave out the ones with dead audiences before you pay for a post.
- **Influencer and partner discovery.** Find the channels other channels quote most (`Sort by: Citation index`): the real opinion leaders of a topic.
- **Market and competitor research.** Map every channel about a product, a brand, a crypto token or an industry in a given country.
- **Journalism and OSINT.** Find who is talking about an event, in which languages, and since when. Then search the posts themselves.
- **Lead generation.** Collect channels and groups of businesses, communities and creators, with links ready for outreach.
- **Growth tracking.** Run the stats mode on a list of channels every day or week, and watch subscribers and posting rates over time.

## How to use it

1. Choose **What to get**.
2. Fill in the fields for that mode (see the examples below).
3. Set **Maximum results**: this caps the cost of the run.
4. Click **Start**. Download the results as JSON, CSV, Excel or HTML, or read them through the Apify API.

### Example: English crypto channels with over 10,000 subscribers, fastest growing first

```json
{
  "mode": "search",
  "query": "crypto",
  "languages": ["en"],
  "kinds": ["channel"],
  "minSubscribers": 10000,
  "sort": "growth",
  "maxResults": 200
}
```

### Example: stats for channels you already know

```json
{
  "mode": "channels",
  "usernames": ["durov", "https://t.me/telegram", "@bbcnews"],
  "maxResults": 3
}
```

### Example: posts about an event in the last 7 days

```json
{
  "mode": "posts",
  "query": "\"data breach\" OR leak* NOT giveaway",
  "days": 7,
  "maxResults": 500
}
```

## Input

| Field | Used in | Meaning |
|---|---|---|
| What to get | all | `search`, `channels` or `posts` |
| Words | search, posts | Words in the name or description. For posts: `AND`, `OR`, `NOT`, `"phrases"`, `word*` |
| Languages | search, posts | Two-letter codes: `en`, `ru`, `es`, `ar`, `fa`, `he`, `de`, `pt`... Search takes several. Posts mode uses the first one |
| Kinds | search | `channel`, `group`, `bot`. Empty: all |
| Category slug | search | As in the Gramdex catalog, e.g. `news`, `crypto`, `tech` |
| Minimum / maximum subscribers | search | Size range |
| Sort by | search | Subscribers, growth, engagement, most active, newest, quality, citation index |
| Usernames | channels | Usernames, @names or t.me links |
| Posts from the last N days | posts | 0: any time |
| Maximum results | all | You pay per result, so this caps the cost |

## Output

One item per chat:

```json
{
  "username": "example_news",
  "title": "Example News",
  "kind": "channel",
  "language": "en",
  "subscribers": 1200000,
  "growth_7d": 0.4,
  "growth_30d": 1.9,
  "posts_per_day": 0.3,
  "engagement": 0.412,
  "quality": 92,
  "citation_index": 3.1,
  "cited_by": 870,
  "verified_owner": true,
  "last_post_at": "2026-11-27T18:04:00",
  "url": "https://t.me/example_news"
}
```

| Field | Meaning |
|---|---|
| `language` | The language the chat really posts in, detected from its posts |
| `growth_7d`, `growth_30d` | Subscriber change in percent |
| `posts_per_day` | Average posting rate |
| `engagement` | Average views per post divided by subscribers (0.412 means a post is seen by about 41% of them) |
| `quality` | 0 to 100, a transparent score: recent posting 30, posting rate 20, engagement 25, size 15, a filled profile 10 |
| `citation_index`, `cited_by` | How often other channels forward or link this one, and how many do |
| `verified_owner` | The owner proved ownership to Gramdex |

Post search returns `channel`, `post_id`, `at`, `views`, `text` and `url`.

## Pricing

The current price is shown at the top of this page. Typical runs:

| Run | Results |
|---|---|
| Quick check of a few channels | 1 to 10 |
| A niche list for one campaign | 100 to 500 |
| A full market map | 1,000 to 10,000 |

A run stops at **Maximum results**, and it also respects the spending limit you set on Apify, so you never pay more than you planned.

## Integrations and API

Like every Apify Actor, you can schedule it, connect it to Make, Zapier, n8n, Google Sheets or a webhook, and run it from code.

Python:

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("gramdex/telegram-channel-search").call(run_input={
    "mode": "search", "query": "fitness", "languages": ["es"], "maxResults": 100,
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item["username"], item["subscribers"])
```

JavaScript:

```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: '<YOUR_APIFY_TOKEN>' });
const run = await client.actor('gramdex/telegram-channel-search').call({
    mode: 'channels', usernames: ['durov', 'telegram'],
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

## Use it from AI agents

Every Apify Actor can be called by AI agents through the [Apify MCP server](https://mcp.apify.com). Add it to Claude, Cursor, VS Code or any MCP client, and your agent can find Telegram channels and read their stats in the middle of a task: "find Spanish fitness channels over 50k subscribers and rank them by engagement".

## FAQ

**Do I need a Telegram account?**
No. You don't need an account, a phone number, an API ID or proxies.

**How fresh is the data?**
Chats are measured again on a rolling schedule: active and large chats more often. `last_post_at` tells you when a chat last posted.

**Is this legal?**
The Actor returns only public information: public chats and their public posts. Private chats and adult chats are never included, and neither are chats waiting for review. You are responsible for how you use the data, including local law and privacy rules such as GDPR.

**A channel I need is missing.**
Add it at [gramdex.online](https://gramdex.online): it is measured and joins the index, and later runs return it. The stats mode skips usernames that are not in the index, and you are not charged for them.

**Can I get more than this Actor offers?**
Yes. Gramdex also offers monitoring and alerts, intelligence search, exports and a direct API for teams. See [gramdex.online/en/business](https://gramdex.online/en/business).

**Something doesn't work.**
Open an issue on the Issues tab of this Actor and we will answer there.

**Did it save you time?** A rating on this page helps other people find it.
