---
name: github-stars-sync
description: >
  Sync GitHub starred repositories to a Notion database — incrementally,
  without duplicates. Use this skill whenever the user says anything like
  "sync my github stars", "update notion with new stars", "add new starred
  repos to notion", or "同步 GitHub 收藏到 Notion". The skill fetches all
  current stars via gh CLI, compares against existing Notion records, and
  imports only the new ones in batches.
---

# GitHub Stars → Notion Sync

## First-Time Setup

Before the first sync, you need two pieces of information from the user:

1. **Notion database page URL** — the Notion page that contains (or will contain) the GitHub Stars database. Ask the user to paste the URL.
2. **Notion data_source_id** — found by fetching the page with `notion-fetch` and reading the `data-source url` from the result. It looks like `collection://xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx`.

Once you have both, create the database if it doesn't exist yet using `notion-create-database` with these fields:
- `Name` (title)
- `Description` (rich_text)
- `URL` (url)
- `Language` (select): Python, TypeScript, JavaScript, Go, Rust, Java, C, C++, Shell, Other
- `Stars` (number)

Then confirm the `data_source_id` with the user so they can note it for future runs.

## Sync Workflow

### Step 1 — Fetch GitHub Stars

```bash
python <skill-dir>/scripts/sync.py fetch > /tmp/gh_stars.json
```

Replace `<skill-dir>` with the absolute path to this skill's directory (the folder containing this SKILL.md). The script calls `gh api user/starred --paginate` and writes a JSON array of all starred repos.

If `gh` is not installed: tell the user to run `brew install gh`.
If `gh` is not logged in: tell the user to run `gh auth login`.

### Step 2 — Get existing Notion records

Use `notion-fetch` on the Notion page URL to discover the database and its view URLs. Then use `notion-query-database-view` to paginate through all existing entries. Extract just the `Name` property values and save:

```python
import json
# names = list of all Name strings from Notion query results
with open('/tmp/notion_names.json', 'w') as f:
    json.dump(names, f)
```

### Step 3 — Compute the diff

```bash
python <skill-dir>/scripts/sync.py diff /tmp/notion_names.json < /tmp/gh_stars.json > /tmp/diff.json
```

The output JSON contains:
- `new_count`: number of new repos to add
- `batches`: list of page-object arrays (≤100 per batch), ready to pass to `notion-create-pages`

If `new_count` is 0, report "No new starred repos — Notion is already up to date." and stop.

### Step 4 — Import new repos

For each batch in `diff['batches']`, call `notion-create-pages` with:
- `parent`: `{"type": "data_source_id", "data_source_id": "<your-data-source-id>"}`
- `pages`: the batch array

Report progress after each batch (e.g., "Batch 1/3 done — 100 repos added").

### Step 5 — Summary

Report:
- Total GitHub stars fetched
- Already in Notion (skipped)
- Newly added this run
- Any errors encountered

## Edge Cases

- **gh not installed**: `brew install gh` then `gh auth login`.
- **Notion MCP not connected**: User needs to re-authorize via the Notion MCP plugin.
- **Large star counts**: The script chunks into ≤100 per batch automatically — process batches sequentially.
- **Duplicate prevention**: Comparison is by `owner/repo` full name, which is the same value stored in the Notion `Name` field. Case-sensitive exact match.
- **Missing description**: Repos with no description get an empty string — this is fine.
