---
screen: chats-list
rev: 5
prototype_build: efc19f0e7840ab8497b15bea30b900c14ebd83b5e55b07ca6db67b15ba9c904c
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
- rule: Use a single-line topic or pin title with an ellipsis. Omit letter avatars. An explicit pin emoji, pin glyph, or branch glyph can sit inline with the title. Align the metadata and message preview with the title column. Show a status dot and available box and mission names in the metadata, and keep timestamps and counts at the trailing edge. Rows have equal height with or without helpers. Use the same branch glyph as Helper sessions in the chat menu, with a helper count coloured teal when any helper runs and grey when all are idle. The unread badge sums parent and helper unread counts. The icon’s accessible label reads “Open N sub-agents” and its visible label is the number only.
- states: list
- tokens: status.working, text.tertiary, badge.needs-you, type.label, size.glyph
- pairs: status.working/surface.page, text.tertiary/surface.page, surface.page/badge.needs-you
- measures: yes

### CL-2 Box filters
- rule: Show All followed by one entry per box. Use distinct box names in the sample filter row.
- states: list
- tokens: type.label
- measures: no

## Rev log

| rev | date | change |
|---|---|---|
| 1 | 2026-12-08 | Initial new-look reference |
| 2 | 2026-12-09 | Pinned new-look build and its design defaults |
| 3 | 2026-12-22 | Use the shared branch glyph for helper sessions. |
| 4 | 2026-12-22 | Use avatar-free rows with one-line titles and inline status metadata. |
| 5 | 2026-12-23 | Use unique sample labels in the Box filter. |
