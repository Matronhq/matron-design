---
screen: chats-list
rev: 4
prototype_build: 00950b55b64ff6a46a5c2bfa659c295117cb057814d8cc9756b32af8fa97b106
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

## Rev log

| rev | date | change |
|---|---|---|
| 1 | 2026-12-08 | Initial new-look reference |
| 2 | 2026-12-09 | Pinned new-look build and its design defaults |
| 3 | 2026-12-22 | Use the shared branch glyph for helper sessions. |
| 4 | 2026-12-22 | Use avatar-free rows with one-line titles and inline status metadata. |
