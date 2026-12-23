---
screen: item-panel
rev: 4
prototype_build: 0458bacbb6ad0287a2cc8f376b38ba9ed7037c26149a1e21fe616d604feebe86
platforms: iphone, mac, web
uses: item-viewer, reply-card
---

# Item panel

Lengths are CSS px or Apple points. Generic fixtures use a fixed clock and locale.

## States

| id | fixture | platforms | themes | shows |
|---|---|---|---|---|
| open | state-open.json | iphone, mac, web | light, dark | Item opened from chat, originating chat retained |
| lightbox | state-lightbox.json | iphone, mac, web | light, dark | Lightbox |

## Rules

### IP-1 Presentation
- rule: Open an item link beside the originating chat on Mac/web; iPhone uses a partial sheet up to 78% of viewport or 529. The desktop viewer is 470 wide by default; at window widths below 1100 the web viewer overlays instead of squeezing the chat. Close returns to the same scroll position. The frames use the pinned prototype default.
- states: open
- tokens: width.item-panel, width.item-overlay-breakpoint, height.item-sheet, height.item-sheet-percent, radius.sheet, line.default, surface.card
- measures: yes

### IP-2 Detail
- rule: Show item title, shared detail metadata, thread and reply controls. Open in For you opens the item in For you with the shared [FY-17 detail header](../for-you/spec.md#fy-17-item-detail-header). Close returns to chat. Answering updates the originating reply card.
- states: open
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
