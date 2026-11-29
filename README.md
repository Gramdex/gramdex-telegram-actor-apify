# Telegram Channel Search & Stats

Find public Telegram channels, groups and bots by topic, language and size, and get stats that were **measured, not self-reported**: the language a chat really posts in, subscribers and their growth, posts per day, engagement, and how many other channels cite it. You can also search what public channels posted.

No Telegram account, phone number or proxies needed. Results come from [Gramdex](https://gramdex.online), an index of more than 100,000 Telegram chats that is re-measured continuously.

## What you can do

- **Search channels, groups and bots** by words, language, kind, category and subscriber range, sorted by size, growth, engagement, activity, quality or citation index.
- **Get stats for channels you already know**: paste usernames or t.me links and get full stats plus 90 days of subscriber history.
- **Search posts** of public channels with AND, OR, NOT, "exact phrases" and word* prefixes.

## Who uses it

Marketers looking for channels to advertise in, researchers and journalists mapping a topic or a country, analysts tracking growth, and anyone who needs a clean list of Telegram chats instead of scrolling Telegram search.

## Input

| Field | Meaning |
|---|---|
| What to get | Search, stats for specific channels, or post search |
| Words | Words to look for (post search supports AND, OR, NOT, "phrases", word*) |
| Languages | Two-letter codes: en, ru, fa, ar, he, es... |
| Kinds | channel, group, bot |
| Category slug | e.g. news, crypto, tech |
| Minimum / maximum subscribers | Size range |
| Sort by | Subscribers, growth, engagement, activity, newest, quality, citation index |
| Usernames | For stats: usernames or t.me links |
| Maximum results | Caps what a run can cost |

## Output (one item per chat)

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
  "engagement": 41.2,
  "quality": 92,
  "citation_index": 3.1,
  "cited_by": 870,
  "verified_owner": true,
  "last_post_at": "2026-11-27T18:04:00",
  "url": "https://t.me/example_news"
}
```

Post search returns `channel`, `post_id`, `at`, `views`, `text` and `url`.

## Pricing

You pay per result. A run never costs more than **Maximum results** allows, and Apify's spending limit for the run is respected.

## Notes

- Only public chats are returned. Adult chats are not included.
- Need more (monitoring, alerts, intelligence search, exports, a direct API)? See [gramdex.online](https://gramdex.online/en/business).
