# For you on Apple: mapping the design spec and tokens

For the maintainer of matron-apple. Sources: matron-design (`screens/for-you/spec.md` rev 2, `tokens/tokens.json`, `generated/swift/MatronTokens.swift`) and our new-look web build. Rule ids (FY-n) refer to the spec.

Below, "web" means that new-look build (its `model.ts`, its `TABS`, its "New For you look" switch, its Done and Spare counts, its consent handling), not upstream web today. Where a line describes upstream web, it says "upstream web today".

## 1. What the token package gives you

**Adding it.** matron-design has a root `Package.swift`: package and library product both named `MatronTokens`, iOS 18 and macOS 15, one target built from `generated/swift`. Two ways in:

- SPM: add the design repo to `MatronShared/Package.swift` pinned with `.revision("<commit>")` (never a tag), and add `MatronTokens` to the `MatronDesignSystem` target. The token package uses tools version 6.0; MatronShared uses 5.10. That should work on a Swift 6 toolchain, but check it.
- Vendored, as the design README describes: pin the commit in a one-line `design.lock`, commit a copy of `generated/swift/MatronTokens.swift`, and have CI check that the copy matches the pinned commit. Release builds then fetch nothing.

**What it exposes.** It is plain Swift, with no SwiftUI:

| type | holds | examples |
|---|---|---|
| `MatronMetrics` | lengths in points (`CGFloat`) | `space6 = 12` (row side padding), `typeRowTitle = 15`, `heightPill = 24` (row button), `widthList = 435`, `sizeGlyph = 18`, `radiusButton = 8` |
| `MatronNumbers` | font weights and stacking layers | `weightMedium = 500`, `weightSemibold = 600`, `weightBold = 700` |
| `MatronRatios`, `MatronPercents` | multipliers and percentages | `lineBodyRatio = 1.4`, `glassTintDarkPercent = 46` |
| `MatronPalette` | every colour role and shadow, as two static values `.light` and `.dark` | `MatronPalette.light.accentFill` is (10, 96, 109); `.dark.accentFill` is (110, 205, 220) |
| `MatronColor`, `MatronShadowLayer` | sRGB with 0–255 channels and 0–1 alpha; shadow x, y, blur, spread and colour | |

**Light and dark.** The package does not switch themes for you. It gives two palettes. The app needs one small adapter in `MatronDesignSystem`: a `Color`/`UIColor`/`NSColor` built with a dynamic provider that reads `.light` or `.dark`. The `adaptive(...)` helper in `MatronShared/Sources/DesignSystem/MatronPalette.swift` already does this. Weights need a mapping from 500/600/700 to `Font.Weight`. Shadows need mapping to `.shadow` (one call per layer).

**Gaps.**
- There is only one dark palette. Today iPhone dark (`MatronDarkSurface`) and Mac dark use different colours. The new look would make them the same.
- The `current` value sets for `apple` are all TODO. `tools/generate --look current --target apple` refuses to run, so the tokens cannot describe the old look yet. Keep the old look on its existing code (section 5).
- All sizes are fixed points. There is no Dynamic Type mapping. Today the app uses text styles (`.subheadline`, `.caption2`).
- Line heights (`lineMeta = 16.8`, `lineRowTitle = 19.5`) have no direct SwiftUI equivalent. Approximate them with `lineSpacing` or fixed frame heights.
- The spec's open points are still open. OP-3: latest-message colour differs between iPhone and Mac. OP-5: `textSecondary` and `textTertiary` are the same in light. OP-6: filing age or latest-activity age.

## 2. Files that change

Today For you is called "Decisions" in the code. iPhone uses SwiftUI `DecisionsListView`. Mac uses the same view for header, tabs, search and empty state, around an AppKit list with hand-drawn rows (built that way for scroll speed).

| matron-apple file | what changes |
|---|---|
| `MatronShared/Package.swift` (or a vendored target) | Add `MatronTokens`. |
| `MatronShared/Sources/DesignSystem/` (new file, e.g. `MatronTokens+SwiftUI.swift`) | The colour, weight and shadow adapter from section 1. |
| `MatronShared/Sources/Models/` (new, e.g. `ForYouRules.swift`) | Pure rules ported from the new-look build's `model.ts`: row button, age label, meta parts, tab membership, search match (FY-2, 3, 7, 9, 10, 11). Test them against `fixtures/for-you/*.json`. |
| `MatronShared/Sources/Models/ForYouTab.swift` | Already has Needs you, Done and Spare allowance. Do not add All open: the spec and the web `TABS` (`webOnly: true`) keep it on web only (FY-2). Counts go beside each label. |
| `MatronShared/Sources/DesignSystem/Items/DecisionsListView.swift` | New-look header: "For you" plus a round count badge (FY-1). Underlined tabs with counts instead of the segmented picker (FY-2). One row button instead of the Approve/Decline line under consent rows (FY-10, 11). Empty state copy (FY-14). |
| `MatronShared/Sources/DesignSystem/Items/ItemRow.swift` | Better as a new row view than an edit. `ItemRow` is also used by `ItemsListView`. Three lines (FY-4), glyph column at 12 with text at 40 (FY-5), title 15 on one line (FY-6), time top right (FY-7), one-line latest message (FY-8), meta line (FY-9), muted closed and spare rows (FY-13). |
| `MatronShared/Sources/DesignSystem/Items/ItemGlyph.swift` | New look: glyph in `textTertiary` at 18, not the kind tint (FY-5). |
| `MatronShared/Sources/DesignSystem/Items/NeedsYouBadge.swift` | Header badge: `badgeNeedsYou` fill, page-coloured text, 27×22 (FY-1). |
| `MatronShared/Sources/DesignSystem/BoxChip.swift` | Meta-line box chip: dot plus name, 11 (FY-9). It already has a stable colour per box. |
| `Matron/App/DecisionsTabRoot.swift`, `Matron/App/AppShellView.swift` | iPhone: fixed 28 bold title that never collapses (FY-1). The glass magnifier opening a 44 field with Cancel already exists on iOS 26 (FY-3). The row opens a pushed page (FY-16). No selection (FY-12). |
| `MatronMac/Features/Decisions/MacItemRowCell.swift` | Mac: a new hand-drawn cell for the new row (FY-4 to FY-13). The selected row uses `surfaceCard` with square corners (FY-12). |
| `MatronMac/Features/Decisions/MacDecisionsRows.swift` | Mac right-click menu in this order: secondary option (Decline on approvals), Mark done, Open in detail, Copy link, Dismiss in `statusFailed`. No Mark done or Dismiss on approvals; omit answer actions when the answer needs detail (including step-up approvals), retaining Open in detail (FY-15). Today it has Seen and Open conversation. |
| `MatronMac/Features/Decisions/MacDecisionsAppKitList.swift`, `MacDecisionsSource.swift` | Search field "Search For you" under the header (FY-3). Tab counts (FY-2). |
| `MatronMac/Features/ChatList/MacChatListView.swift` (`sidebarWidths`) | List column ideal width 435 instead of 400. It stays draggable (FY-16). |

**iPhone vs Mac.** iPhone has a 28 bold title, row title weight 600, a magnifier that opens search, pushed detail, no selected row and no row menu in the spec. Mac has a 20 semibold title, row title weight 700, a search field always visible, a 435 column with the detail beside it, a selected row, and the right-click menu. The All open tab is web-only on both.

## 3. Behaviour to match

The following describes the intended design behaviour.

- **Row button (FY-10, 11), `rowButton`.** A row has at most one button. Closed, spare and answered rows have none. An approval shows its yes answer (Approve or Accept), filled. A notice awaiting the user shows Seen, filled. Questions and decisions show their options only in the opened detail. Multi-select has no row options. Tasks have no button. *Apple today:* notices get Seen (`TrackerItem.offersSeen`). Consent asks get both answers on a line under the row (`TrackerItem.rowConsentAnswers`, drawn in `DecisionsListView.consentAnswers`). Questions and decisions get no row button.
- **Consent answers.** The row only offers an answer when every action is one of Approve, Accept or Decline and the item is not multi-select. This matches `rowConsentAnswers` in `MatronShared/Sources/Models/TrackerItem.swift` exactly. Keep that rule. Only change the drawing: yes on the row, no in the menu, except when the answer needs detail (FY-15).
- **No close on approvals.** An open approval never offers Mark done or Dismiss. The journal closes it once the ask is decided. *Apple today:* the row menu has no close option at all, so this is new with FY-15.
- **Tabs (FY-2), `inTab`.** Needs you: open, awaiting the user, not spare. The header badge equals this count. Done: closed. Spare: open tasks labelled `spare-allowance` and not `dispatched`. *Apple today:* `ItemsPanelViewModel.awaitingYou`, `decided` (with `TrackerItem.isDoneForUser`) and `spareAllowance` (with `isSpareAllowanceTask`). Two of these differ from the spec. See open questions 2 and 3.
- **Age label (FY-7), `ageLabel`.** "N min" under an hour, "N h" under a day, then "N d", counted from filing. Spare rows show "queued". *Apple today:* open rows show no time. Done rows show "Answered · 2 hr ago" (`ItemGlyph.closedCaption`).
- **Meta line (FY-9), `toRow`.** The design chooses "#num", then the closed status if present ("Closed · <resolution>", or "Closed · Seen" for a closed notice), then the box chip, then the comment count. Then the mission name, 10 after the comment count, at every width and on iPhone. It ends in an ellipsis only where it reaches the 10 gap before the row button (or the row edge if there is none); no fixed max width. *Upstream web today:* #num is on the title line; the meta line has a number-only mission chip, status without a "Closed ·" prefix, then comment count, and no box chip. *Apple today:* `ItemRow` shows a "Needs you" tag, the origin conversation, the comment count, "#num" and a mission chip.
- **Search (FY-3), `matchesQuery`.** Case-insensitive substring match on title or opening message. *Apple today:* `DecisionsListView.matches` requires every word to match, across number, title, text and origin. That is broader than the spec. See open question 4.

## 4. Suggested PR order

1. Add the tokens (SPM or vendored) and the SwiftUI adapter. Nothing visible changes.
2. Add the look switch (section 5), defaulting to the old look.
3. Add `ForYouRules.swift` with unit tests driven by the design fixtures. No UI yet.
4. iPhone new row and list behind the switch: header, tabs with counts, row, row button, empty state. Shoot screenshots named `<state>--iphone--<theme>.png` for the contact sheet.
5. Mac new row cell and selection behind the switch, plus the 435 column.
6. Mac row menu (FY-15), including Mark done and Dismiss and the no-close rule for approvals.
7. Run fidelity measurements against `frames/metrics.json`, then fix gaps.

## 5. Keeping the old look as default

Our new-look web build keeps this as a per-device switch: "New For you look" in Settings > Appearance. It is stored locally and is not synced. Apple has a natural place for the same thing:

- Store a `@AppStorage` key next to `MatronAppearance` in `MatronShared/Sources/DesignSystem/MatronAppearance.swift`, for example `"MatronLook.forYou"` with values `current` or `new`, defaulting to `current`.
- Put the toggle in the existing Appearance sections, under `AppearancePicker()`. iPhone: `Matron/Features/Settings/DeviceSettingsView.swift`. Mac: `MatronMac/Features/Settings/MacGeneralSettingsPane.swift`. Use the web's copy: "New For you look" with the help text "Try the redesigned For you list on this device. The rest of the app stays as it is."
- Do not put it in `ForYouSettingsSection` or `MacForYouSettingsSection`. Those hold the server-synced notices setting.
- Branch on the key at the list roots: `DecisionsTabRoot` on iPhone and `MacDecisionsColumn` (in `MatronMac/Features/ChatList/MacWindowLiveViews.swift`) on Mac. That way the old views stay untouched.

## Open questions for the maintainer

1. SPM dependency or vendored file with `design.lock`? Does the CI drift check fit your workflow?
2. Done tab: Apple also lists open-but-answered questions, decisions and notices, and never lists tasks (`isDoneForUser`). The spec and web count every closed item. Which should both apps follow?
3. Spare tab: Apple includes tasks already labelled `dispatched`. The spec's protocol notes and web exclude them. Is that intended?
4. Search: keep Apple's broader word-by-word match, or narrow it to the spec's title-or-body substring? Either way the spec or the app should change so they agree.
5. Consent asks that need the approval key: web sends these to the detail view. Apple can sign on the device. Should the row's Approve sign in place?
6. iPhone row actions: the spec has no row menu on iPhone. Keep today's long-press menu and Seen swipe in the new look?
7. Dynamic Type: should the new look's fixed sizes scale with text size?
8. One dark palette: is it acceptable that the new look replaces the separate iPhone and Mac dark surfaces?
