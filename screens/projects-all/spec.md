---
screen: projects-all
rev: 2
prototype_build: 53de995df110d6b5dc4e0ca700ba063b5ab0386d13039557265e1e66f94a8623
platforms: iphone, mac, web
uses: project-tile, view-toggle
---

# All projects

Lengths are CSS px or Apple points. Generic fixtures use a fixed clock and locale.

## States

| id | fixture | platforms | themes | shows |
|---|---|---|---|---|
| tiles | state-tiles.json | iphone, mac, web | light, dark | All projects in tiles |
| list | state-list.json | iphone, mac, web | light, dark | All projects in list |


## Rules

### PA-1 Directory
- rule: “Tiles” and “List” switch (icon-only on phone, accessible names retained) changes the presentation without changing the filter. Desktop tiles have a 240 minimum and at most three columns; iPhone uses two equal columns. Tile gap is 12 desktop and 8 phone.
- states: tiles, list
- tokens: width.project-tile-min, space.6, space.4, radius.card
- measures: yes

### PA-2 Tile
- rule: Tile shows art or neutral Projects glyph, name up to two lines, recent activity and marks; secondary text uses tertiary colour and long labels truncate.
- states: tiles
- tokens: surface.card, surface.sunken, text.tertiary, type.title, line.body
- pairs: text.tertiary/surface.card, text.primary/surface.card
- measures: yes

## Rev log

| rev | date | change |
|---|---|---|
| 1 | 2026-12-08 | Initial new-look reference |
| 2 | 2026-12-09 | Pinned new-look build and its design defaults |
