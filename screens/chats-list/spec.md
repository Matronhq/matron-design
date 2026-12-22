---
screen: chats-list
rev: 3
prototype_build: 0458bacbb6ad0287a2cc8f376b38ba9ed7037c26149a1e21fe616d604feebe86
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
- rule: Rows have equal height with or without helpers. Use the same branch glyph as Helper sessions in the chat menu, with a helper count; teal when any helper runs, grey when all are idle. Unread badge sums parent and helper unread counts. The icon’s accessible label reads “Open N sub-agents”; the visible label is the number only. Follows our new-look web build; the reference activates the matching sidebar icon study.
- states: list
- tokens: status.working, text.tertiary, badge.needs-you, type.label, size.glyph
- pairs: status.working/surface.page, text.tertiary/surface.page, surface.page/badge.needs-you
- measures: yes

## Rev log

| rev | date | change |
|---|---|---|
| 1 | 2026-12-08 | Initial new-look reference |
| 2 | 2026-12-09 | Pinned new-look build and its design defaults |
| 3 | 2026-12-22 | Use the shared branch glyph for helper sessions. |
