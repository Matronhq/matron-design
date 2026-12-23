---
screen: item-panel
rev: 5
prototype_build: 0fbd39e1d1d500d7c3558c832c8f5305464a0df47297af620e51ff9eef19bbc5
platforms: iphone, mac, web
uses: item-viewer, reply-card, reading-sheet
---

# Item panel

Lengths are CSS px or Apple points. Generic fixtures use a fixed clock and locale.

## States

| id | fixture | platforms | themes | shows |
|---|---|---|---|---|
| open | state-open.json | iphone, mac, web | light, dark | Item opened from chat, originating chat retained |
| open-narrow | state-open-narrow.json | mac, web | light, dark | Item reading sheet in a narrow chat window |
| lightbox | state-lightbox.json | iphone, mac, web | light, dark | Lightbox |

## Rules

### IP-1 Presentation
- rule: Open an item link beside the originating chat on Mac and web. The desktop viewer is 470px wide by default and overlays the chat from 1000px up to 1100px. On iPhone and below 1000px, use a reading sheet that starts 16px below the top safe area and ends at the bottom safe area or keyboard. Keep the body scrollable and the reply footer in flow below it. Close returns to the originating scroll position.
- states: open, open-narrow
- tokens: width.item-panel, width.item-overlay-breakpoint, width.reading-sheet-breakpoint, space.7, radius.sheet, line.default, surface.page, surface.reading-scrim
- measures: yes

### IP-2 Detail
- rule: Show item title, shared detail metadata, thread and reply controls. Open in For you opens the item in For you with the shared [FY-17 detail header](../for-you/spec.md#fy-17-item-detail-header). Close returns to chat. Answering updates the originating reply card.
- states: open, open-narrow
- tokens: type.body, type.label, text.primary, text.tertiary, accent.fill
- pairs: text.primary/surface.card, text.tertiary/surface.card, accent.fill/surface.card
- measures: yes

### IP-3 Item media lightbox
- rule: The lightbox opens the tapped item image and navigates only media belonging to that item. Previous and Next stop at the ends; the counter reads File N of total.
- states: lightbox
- tokens: surface.card, radius.sheet
- measures: yes

## Rev log

| rev | date | change |
|---|---|---|
| 1 | 2026-12-08 | Initial new-look reference |
| 2 | 2026-12-09 | Pinned new-look build and its design defaults |
| 3 | 2026-12-22 | Shared item header gives the chat link the first ellipsis. |
| 4 | 2026-12-23 | Clarify where Open in For you opens the item. |
| 5 | 2026-12-23 | Use a safe-area reading sheet on iPhone and narrow windows, with an in-flow reply footer. |
