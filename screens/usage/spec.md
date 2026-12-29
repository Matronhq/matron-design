---
screen: usage
rev: 2
prototype_build: 53de995df110d6b5dc4e0ca700ba063b5ab0386d13039557265e1e66f94a8623
platforms: iphone, mac, web
uses: usage-overview
---

# Usage

Lengths are CSS px or Apple points. Generic fixtures use a fixed clock and locale.

## States

| id | fixture | platforms | themes | shows |
|---|---|---|---|---|
| overview | state-overview.json | iphone, mac, web | light, dark | Week overview grouped by model |
| day-account | state-day-account.json | iphone, mac, web | light, dark | Day filter grouped by account |
| month-machine | state-month-machine.json | iphone, mac, web | light, dark | Month filter grouped by machine |
| custom-range | state-custom-range.json | iphone, mac, web | light, dark | Custom date picker open |


## Rules

### US-1 Filters
- rule: One overview under Usage, with Day, Week, Month, Custom and By account, By model, By machine. Custom validates the date range. All accounts stays one overview, not one per account.
- states: overview, day-account, month-machine, custom-range
- tokens: type.meta, text.primary, surface.card, radius.card
- pairs: text.primary/surface.card
- measures: yes

### US-2 Allowance and estimates
- rule: Show Allowance samples and recorded token share, including cached usage. Unknown samples remain unknown; disclose partial data. Estimate sums input, output, cache-read and cache-write tokens multiplied by their model-specific rates per million tokens. Amount at API prices is an estimate, not the actual bill; omit unpriced rows and show Estimate unavailable when no estimate exists.
- states: overview, day-account, month-machine
- tokens: usage.ok, usage.track, text.tertiary, type.label, type.body
- pairs: text.tertiary/surface.card
- measures: yes

## Rev log

| rev | date | change |
|---|---|---|
| 1 | 2026-12-08 | Initial new-look reference |
| 2 | 2026-12-09 | Pinned new-look build and its design defaults |
