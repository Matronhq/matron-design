---
screen: item-panel
rev: 7
prototype_build: f6f690bb93c2ae9280fb9df70fd599b7de57a582da77062c5dfbfb2c27ab8a03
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
- rule: Keep the originating chat in place when opening an item, Tasks or a helper. On desktop, place all three panels beside the chat at 1100px and wider, overlay the chat from 1000px to under 1100px, and use reading sheets below 1000px. This replaces the split panes the Mac app keeps below 1000pt today. The desktop item viewer, Tasks and helper pane share a default width of 380px and a resize range of 320px to 520px. Use a reading sheet on iPhone, where the native large detent is allowed. On Mac, start the sheet below the window buttons, about 28pt from the window top, or use a native window sheet. Dim the Mac window behind the sheet and keep the window buttons above the scrim. Omit the touch grabber on Mac. On web, start the sheet 16px below the page top. Show a grabber as a visual cue. Dragging it with a pointer or by touch leaves the sheet in place. In the browser reference, the scrim starts below the simulated browser bar. Extend the sheet surface to the bottom edge. Keep the body scrollable and the reply footer in flow below it, with content and footer above the bottom safe area or keyboard. Closing an item returns to the originating scroll position.
- states: open, open-narrow
- tokens: width.item-panel, width.item-panel-min, width.item-panel-max, width.item-overlay-breakpoint, width.reading-sheet-breakpoint, space.7, radius.sheet, line.default, surface.page, surface.reading-scrim
- measures: yes

### IP-2 Detail
- rule: Show item title, shared detail metadata, thread and reply controls. Open in For you opens the item in For you with the shared [FY-17 detail header](../for-you/spec.md#fy-17-item-detail-header). Close returns to chat. In a reading sheet, give Open in For you and Close 44 × 44px targets with a 10px gap and a 16px trailing inset. In the desktop panel, use 122 × 26px for Open in For you and 32 × 32px for Close. Answering updates the originating reply card. Use line.message (1.6) for the item description and thread comments.
- states: open, open-narrow
- tokens: type.body, type.label, text.primary, text.tertiary, accent.fill, line.message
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
| 6 | 2026-12-23 | Share placement and the 380px default and resize limits across item viewer, Tasks and helpers. Use platform-specific scrims and sheet tops, show the web grabber, and keep the reply footer above the safe area or keyboard. Update the item viewer’s desktop actions and narrow sheet controls and insets. |
| 7 | 2026-12-24 | Item descriptions and comments use the same 1.6 line spacing as messages. The frames already showed 1.6. |
