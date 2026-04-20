# github-stars-sync

[English](./README.md) · [简体中文](./README_CN.md)

A [Claude Code](https://claude.ai/code) skill that syncs your GitHub starred repositories into a Notion database — incrementally, without duplicates.

## What it does

- Fetches all your GitHub starred repos via the `gh` CLI
- Compares against your existing Notion database entries
- Imports only the **new** ones (no duplicates on repeated runs)
- Organizes repos by name, description, URL, language, and star count

## Requirements

- [Claude Code](https://claude.ai/code) with this skill installed
- [gh CLI](https://cli.github.com/) — `brew install gh` then `gh auth login`
- [Notion MCP plugin](https://www.notion.so/profile/integrations) connected in Claude Code

## Installation

```bash
# Clone into your Claude skills directory
git clone https://github.com/Tangweiwei227/github-stars-sync \
  ~/.claude/skills/github-stars-sync
```

Claude Code auto-discovers skills placed in `~/.claude/skills/`.

## Usage

Just tell Claude:

> "Sync my GitHub stars to Notion"

Or in Chinese:

> "同步 GitHub 收藏到 Notion"

Claude will walk you through first-time setup (creating the Notion database) and handle all subsequent incremental syncs automatically.

## Notion Database Schema

| Field | Type | Notes |
|-------|------|-------|
| Name | Title | `owner/repo` full name |
| Description | Text | Repo description |
| URL | URL | GitHub repo link |
| Language | Select | Python, TypeScript, JavaScript, Go, Rust, Java, C, C++, Shell, Other |
| Stars | Number | Star count at time of sync |

## First-Time Setup

1. Create (or pick) a Notion page to host the database
2. Tell Claude the page URL — it will create the database and find the `data_source_id` automatically
3. Run the sync — done

On subsequent runs, Claude only adds repos starred since the last sync.

## License

MIT
