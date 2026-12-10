---
screen: chats-list
rev: 2
prototype_build: 53de995df110d6b5dc4e0ca700ba063b5ab0386d13039557265e1e66f94a8623
platforms: iphone, mac, web
uses: chat-list-row, count-badge
---

# Chats list

Lengths are CSS px or Apple points. Generic fixtures use a fixed clock and locale.

## States

| id | fixture | platforms | themes | shows |
|---|---|---|---|---|
| list | state-list.json | iphone, mac, web | light, dark | Running and idle subagents; unread counts |


## Rules

### CL-1 Rows
- rule: Rows have equal height with or without helpers. Show a branch glyph and helper count; teal when any helper runs, grey when all are idle. Unread badge sums parent and helper unread counts. The icon’s accessible label reads “Open N sub-agents”; the visible label is the number only. Follows the merged web implementation; the reference activates the matching sidebar icon study.
- states: list
- tokens: status.working, text.tertiary, badge.needs-you, type.label, size.glyph
- pairs: status.working/surface.page, text.tertiary/surface.page, surface.page/badge.needs-you
- measures: yes

## Rev log

| rev | date | change |
|---|---|---|
| 1 | 2026-12-08 | Initial new-look reference |
| 2 | 2026-12-09 | Pinned final build and shipped defaults |
