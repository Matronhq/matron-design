---
screen: chats-list
rev: 6
prototype_build: 0fbd39e1d1d500d7c3558c832c8f5305464a0df47297af620e51ff9eef19bbc5
platforms: iphone, mac, web
uses: chat-list-row, count-badge, list-tabs
---

# Chats list

Lengths are CSS px or Apple points. Generic fixtures use a fixed clock and locale.

## States

| id | fixture | platforms | themes | shows |
|---|---|---|---|---|
| list | state-list.json | iphone, mac, web | light, dark | Running and idle subagents; unread counts |


## Rules

### CL-1 Rows
- rule: Use a single-line topic or pin title with an ellipsis. Omit letter avatars. An explicit pin emoji, pin glyph, or branch glyph can sit inline with the title. Align the metadata and message preview with the title column. Show a status dot and available box and mission names in the metadata, and keep timestamps and counts at the trailing edge. Use 8px block padding and a 3px gap before each secondary line. Rows have equal height with or without helpers. Use the same branch glyph as Helper sessions in the chat menu, with a helper count coloured teal when any helper runs and grey when all are idle. The unread badge sums parent and helper unread counts. The icon’s accessible label reads “Open N sub-agents” and its visible label is the number only.
- states: list
- tokens: status.working, text.tertiary, badge.needs-you, type.label, size.glyph, space.4, space.chat-row-line-gap
- pairs: status.working/surface.page, text.tertiary/surface.page, surface.page/badge.needs-you
- measures: yes

### CL-2 Box filters
- rule: Show All followed by one entry per box. Use distinct box names in the sample filter row.
- states: list
- tokens: type.label
- measures: no

### CL-3 Needs you tab
- rule: Put the count of chats that need the user in the Needs you tab.
- states: list
- tokens: type.label, accent.fill
- measures: yes

## Rev log

| rev | date | change |
|---|---|---|
| 1 | 2026-12-08 | Initial new-look reference |
| 2 | 2026-12-09 | Pinned new-look build and its design defaults |
| 3 | 2026-12-22 | Use the shared branch glyph for helper sessions. |
| 4 | 2026-12-22 | Use avatar-free rows with one-line titles and inline status metadata. |
| 5 | 2026-12-23 | Use unique sample labels in the Box filter. |
| 6 | 2026-12-23 | Use 8px row padding and a 3px line gap. Count Needs you in the tab strip. |
