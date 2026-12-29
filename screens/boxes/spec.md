---
screen: boxes
rev: 1
prototype_build: 53de995df110d6b5dc4e0ca700ba063b5ab0386d13039557265e1e66f94a8623
platforms: iphone, mac, web
uses: box-status
---

# Boxes

## States

| id | fixture | platforms | themes | shows |
|---|---|---|---|---|
| now | state-now.json | iphone, mac, web | light, dark | Now |
| usage | state-usage.json | iphone, mac, web | light, dark | Usage |

## Rules

### BX-1 Tabs and cards
- rule: Boxes has Now and Usage only. Now shows box and account status with reset treatment; Usage retains history and filters. No Refresh, legacy operations, or Security & APIs section.
- states: now, usage
- tokens: surface.card, radius.card, type.body
- measures: yes

## Rev log

| rev | date | change |
|---|---|---|
| 1 | 2026-12-09 | New-look design default |
