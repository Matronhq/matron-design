# matron-design

The design source for Matron's apps: tokens, per-screen specs, reference frames, fixtures and the checks that keep them honest. The apps (web, Mac, iPhone, later Android) read from here; nothing here is built into a release.

## What lives here

| path | what |
|---|---|
| `tokens/tokens.json`, `tokens/schema.json` | The one token source: roles for space, type, controls, layout, motion, colour and shadow, light and dark, each with a `current` and a `new` value set. The original `new` roles come from the design prototype; further roles capture values used in the web implementation. `current` is TODO until each app team fills it from its own app. Lengths are points or px; ratios (line-height multiplier, saturation) are named with a `Ratio` suffix (CSS `--matron-line-body-ratio`, Swift `MatronRatios.lineBodyRatio`), percentages sit in `MatronPercents`, and plain numbers (font weights, stacking layers, counts) sit in `MatronNumbers`. Font-relative tracking uses em (CSS `--matron-tracking-page-title-em`, Swift `MatronEms.trackingPageTitleEm`); durations use seconds (CSS `--matron-duration-quick-seconds`, Swift `MatronSeconds.durationQuickSeconds`). None of these non-point values is a point length. |
| `generated/` | Committed output of `tools/generate`: `css/matron-tokens.css` and `swift/MatronTokens.swift`. CI fails if it differs from a fresh generate. |
| `components/components.md` | One row per shared component: states, tokens, native API, fallback. |
| `screens/<screen>/spec.md` | Rules with stable ids (`FY-1`...), states, visible strings, tokens, fixtures and a rev log. |
| `frames/` | Reference PNGs per state, platform and theme, `frames.json` (which prototype build each came from, with hashes) and `metrics.json` (measured sizes and colour roles per rule id). |
| `fixtures/` | The mock data behind each state, with a fixed clock and locale. |
| `protocol/needs.md` | Fields a screen shows, whether the protocol carries them today, and the fallback. |
| `tools/` | `generate`, `checks/`, `contact-sheet/`, `fidelity/`. |

## How an app uses it

1. The app pins one exact commit of this repo in a one-line file, `design.lock`. Tags such as `v1.0` are labels for people only; apps pin commits.
2. The app commits the generated token file for its platform. Release builds read the committed file and fetch nothing.
3. The app's CI fetches the pinned commit and checks two things: the committed token file still matches a fresh generate, and its screenshots still match the frames (contact sheet and fidelity check below).
4. Moving to a newer design commit is a normal PR in the app that changes `design.lock` and the token file together.

To fill the `current` set for your target, edit your target's entries in `tokens/tokens.json` by PR, then run `tools/generate --look current --target web --out build/` (or `apple`). `--out` is required for `current`, so the committed `generated/` files always stay the new look. It stops with an error while any value for that target, in either theme, is still TODO.

### Choosing a role

Use the existing type size scale with the regular, medium, semibold and bold weights. Line roles without a ratio suffix are fixed line boxes in points or px; ratio roles multiply the text size and can be inherited. Choose the appropriate line role for the text or control rather than treating a line box as a font size.

The shared spacing, corner, glyph and control roles also serve the rail, phone tabs, sheets, chat bubbles, message composer and previews. A component-specific width, height or offset is kept separate when it describes that component's own layout. Equal numbers alone do not make a font size, glyph size, control height and spacing the same role.

Tint tokens are percentages for mixing a role colour with another surface or transparency; retain the palette roles and the mix destination instead of baking a colour for the default palette. Use the themed colour roles directly for the box dots and usage chart series. Keep breakpoint selection, safe-area and container calculations, runtime values and platform font fallbacks in the app, using the shared metrics in those calculations.

## Frames, screenshots and checks

- Frames are reference renders of the prototype build named in `frames/frames.json`. With screens stacked on an earlier revision, `screen_builds` in the token source, frame catalog and metrics records each screen’s build; inherited frames retain their original provenance. They are committed files, not release downloads.
- An app PR that changes what users see attaches native screenshots for each platform it touches, named like the frames: `<state>--<platform>--<theme>.png`.
- `tools/contact-sheet/contact_sheet.py --native DIR` puts each native screenshot beside its frame, one block per state; a missing screenshot prints "not shot".
- `tools/fidelity/compare.py NATIVE.json --platform iphone` compares an app's measurements with `frames/metrics.json`.

## Checks

Run `python3 tools/checks/run_all.py`. Python standard library only.

| check | fails when |
|---|---|
| schema | tokens or a fixture breaks its schema, or its counts, ids or time labels do not follow from the items |
| contrast | a declared text pair is under its minimum (AA) in light or dark |
| drift | `generated/` differs from a fresh `tools/generate`, or a generated file is not tracked |
| generator test | the generator mishandles a filled-in `current` set, a per-theme n/a or a per-theme TODO |
| spec-stamp | a spec, its metrics, frames, fixtures, tokens, components or rev disagree |
| ownership | a tracked file has no declared owner |
| leak-check | a secret or private data (emails, IPs, internal hostnames, home paths) is in the tree |
| org-leak-check (CI only) | the change matches the organisation's private leak patterns, a commit uses a machine-local address, or a same-repository PR uses a non-noreply address |

CI runs on GitHub-hosted runners. Third-party actions are pinned by commit SHA. The organisation's shared leak check follows its maintained `main` branch so central policy fixes reach this repository too.

## Changing things

- Changes are PRs only. The repo owner merges each at an exact head; rebases happen before the ask, since they move the head.
- Never edit `generated/` or `frames/` by hand. Change the source and regenerate.
- Nothing private goes in this repo: no names, emails, hosts, internal paths or ticket numbers. The leak-check workflow enforces the machine-checkable part.

When stamping screen build provenance, use `tools/stamp-screen-builds SCREEN SHA256` (repeat pairs for multiple screens), then run `tools/generate`. The stamp keeps the source note idempotent. When a digest changes, update `prototype_build` in the affected screen's `spec.md`, increment its rev and add a rev-log entry, and update the fixtures to carry that rev. Then the frames have to be rendered again from the new build: `frames/` (the PNGs, `frames/frames.json` and `frames/metrics.json`) carries the old pins, so `spec-stamp` fails until it is regenerated. This repo has no command for that step. The frames are rendered from the prototype build, which is not published, by the design owner's frame tooling, which scrubs the private content out of the frames. Ask the design owner for a re-render at the new digest, in the same PR. Do not hand-edit `frames/`, and do not stamp a new digest onto old frames. Run `python3 tools/checks/run_all.py` to verify the restamp.
