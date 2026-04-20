# github-stars-sync

[English](./README.md) · [简体中文](./README_CN.md)

一个 [Claude Code](https://claude.ai/code) 技能，将你的 GitHub 收藏仓库同步到 Notion 数据库——增量同步，不会重复导入。

## 功能介绍

- 通过 `gh` CLI 获取你所有的 GitHub 收藏仓库
- 与已有的 Notion 数据库记录进行比对
- 仅导入**新增**收藏（重复执行不会产生重复数据）
- 按名称、描述、链接、编程语言、Star 数整理归档

## 环境要求

- [Claude Code](https://claude.ai/code)（已安装本技能）
- [gh CLI](https://cli.github.com/) — `brew install gh`，然后 `gh auth login`
- Claude Code 中已连接 [Notion MCP 插件](https://www.notion.so/profile/integrations)

## 安装

```bash
# 克隆到 Claude 技能目录
git clone https://github.com/Tangweiwei227/github-stars-sync \
  ~/.claude/skills/github-stars-sync
```

放入 `~/.claude/skills/` 后，Claude Code 会自动发现该技能。

## 使用方法

直接告诉 Claude：

> "同步 GitHub 收藏到 Notion"

或英文：

> "Sync my GitHub stars to Notion"

首次使用时，Claude 会引导你创建 Notion 数据库；后续每次运行只会导入新增的收藏仓库。

## Notion 数据库字段

| 字段 | 类型 | 说明 |
|------|------|------|
| Name | 标题 | `owner/repo` 完整名称 |
| Description | 文本 | 仓库描述 |
| URL | 链接 | GitHub 仓库地址 |
| Language | 选择 | Python、TypeScript、JavaScript、Go、Rust、Java、C、C++、Shell、Other |
| Stars | 数字 | 同步时的 Star 数量 |

## 首次配置

1. 在 Notion 中创建（或选择）一个页面用于存放数据库
2. 将页面 URL 告诉 Claude，它会自动创建数据库并获取 `data_source_id`
3. 执行同步，完成

后续运行时，Claude 只会添加上次同步之后新增的收藏仓库。

## 开源协议

MIT
