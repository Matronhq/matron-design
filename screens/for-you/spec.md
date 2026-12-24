---
screen: for-you
rev: 9
prototype_build: b125d5c31db5fc454548799771ea2e735e6d6d00098b0d388b0eb8ff8eadd2fc
platforms: iphone, mac, web
uses: item-row, kind-glyph, count-badge, list-tabs, search-field, row-button, box-chip, empty-state, row-menu, item-viewer, browser-passkey
---

# For you

The list of items that need the user, with a quick action on each row. On iPhone a row opens the item as a pushed page. On Mac and web the list is a column and the selected row's item shows in the pane beside it. The list and detail share the item fixtures.

Lengths are px on web and points on Apple. Colours are role names from `tokens/tokens.json`. Every measurable number below is also in `frames/metrics.json` under the same rule id.

## States

| id | fixture | platforms | themes | shows |
|---|---|---|---|---|
| list | state-list.json | iphone, mac, web | light, dark | Needs you tab, first row selected on Mac and web |
| list-done | state-list-done.json | iphone, mac, web | light, dark | Done tab |
| list-spare | state-list-spare.json | iphone, mac, web | light, dark | Spare allowance tab |
| empty | state-empty.json | iphone, mac, web | light, dark | nothing to show |
| search | state-search.json | iphone, mac, web | light, dark | query "overnight", one match that is in the opening message |
| detail-question | state-detail-question.json | iphone, mac, web | light, dark | a question item opened |
| row-menu | state-row-menu.json | mac, web | light, dark | context menu on a row |
| no-recommendation | state-no-recommendation.json | iphone, mac, web | light, dark | a question with no recommended option |
| tabs-more | state-tabs-more.json | mac, web | light, dark | More menu on a narrowed list pane |
| passkey-ready | state-passkey-ready.json | web | light, dark | Answer a protected question with a browser passkey |
| passkey-failed | state-passkey-failed.json | web | light, dark | Retry after a browser passkey prompt closes |

## Rules

### FY-1 Header
- rule: The title reads "For you". A round count badge follows it, 8 after the title, showing how many items need the user. No words next to the count. iPhone uses a fixed 28 bold title and centres the badge vertically against the title. Mac and web use a 20 semibold title and align the badge to the title's text baseline. The Mac and web Back and Forward arrows stay fixed at the right of the list header.
- states: list, list-done, list-spare
- tokens: type.root-title, type.page, badge.needs-you, badge.header-width, badge.header-height, surface.page, text.primary, space.4
- pairs: text.primary/surface.page, surface.page/badge.needs-you
- measures: yes

### FY-2 Tabs
- rule: Tabs read "Needs you", "Done", "Spare allowance", each followed by its count. Web adds "All open" after "Needs you". The selected tab is semibold in the primary text colour; the others are medium in the tertiary colour; counts use the accent colour. Counts follow the items: Needs you counts items awaiting the user, including a notice that was opened but not yet marked Seen; All open (web only) counts those plus items with an agent and other open items; Done counts closed items; Spare allowance counts queued spare items. The header badge equals the Needs you count.
- states: list, list-done, list-spare
- tokens: type.body, text.primary, text.tertiary, accent.fill, height.list-tab, height.list-tab-phone
- pairs: text.tertiary/surface.page, accent.fill/surface.page
- measures: yes

### FY-3 Search
- rule: Mac and web show a search field under the header with the placeholder "Search For you". iPhone shows a glass magnifier among the header buttons; tapping it opens a 44 high field in place with a Cancel link. Typing filters the current tab live to rows whose title or opening message (the item body) contains the text, ignoring case. No match shows the "No matches" empty message. The search state uses the query "overnight", which matches only an opening message.
- states: search
- tokens: surface.sunken, height.glass, radius.field, type.body
- measures: yes

### FY-4 Row skeleton
- rule: A row is three lines with 2 between them: title and time, latest message, meta. Padding 6 top and bottom, 12 left and right. The row button sits in the right column across lines 2 and 3. For you, Tasks and mission rows omit image previews.
- states: list, list-done, list-spare
- tokens: space.1, space.3, space.6
- measures: yes

### FY-5 Kind glyph
- rule: An 18 glyph for the item kind sits 12 from the row's left edge, spanning the three lines; text starts at 40. Glyph colour is the tertiary text colour.
- states: list
- tokens: space.6, size.glyph, text.tertiary
- measures: yes

### FY-6 Title
- rule: Bold, 15, one line, ellipsis. It runs to 8 before the time. Weight is 700 on Mac and web and 600 on iPhone. Every open row has the same weight, read or not.
- states: list
- tokens: type.row-title, space.4, text.primary
- pairs: text.primary/surface.page, text.primary/surface.card
- measures: yes

### FY-7 Time
- rule: The age since the item was filed: "N min", "N h", "N d", "queued" for spare items. 11, tertiary colour, top right, 12 from the row edge, one fixed place.
- states: list, list-spare
- tokens: type.label, text.tertiary, space.6
- measures: yes

### FY-8 Latest message
- rule: One line, 12, ellipsis, ending where the time and button column starts so it never runs under the button.
- states: list
- tokens: type.meta, text.secondary, text.tertiary
- pairs: text.secondary/surface.page, text.tertiary/surface.page
- measures: yes

### FY-9 Meta line
- rule: 11, in this order: the item number (fixtures store a plain integer; the app renders it with a leading hash), the closed status if present ("Closed" and the resolution, or "Closed · Seen" for a closed notice), the box chip (dot and name), the comment count. An item on a mission adds the mission chip (mission glyph and name) after the comment count, 10 after it like the other parts, at every list width and on iPhone. It has no fixed width: it takes the room up to 10 before the row button and ends in an ellipsis only there, or runs to the row edge when the row has no button. The box dot takes its colour from the box palette (see protocol/needs.md). This order is a design choice: upstream web today puts #num on the title line, and its meta line uses a number-only mission chip, status without a "Closed ·" prefix, then comment count, with no box chip.
- states: list, list-done
- tokens: type.label, text.tertiary, line.meta, box.1, box.2, box.3, box.4, box.5, box.6, box.7
- measures: yes

### FY-10 Row button
- rule: A question or decision row shows its title, latest message and meta line, without a recommended-option button. A weighty choice like Merge is decided from the opened question, not in one tap on the row. Approvals and notices retain at most one 24-high button (Approve or Seen), with 12 text, medium weight and 10 side padding. Tasks, closed and spare rows show none.
- states: list, list-done, list-spare
- tokens: height.pill, radius.button, type.meta, space.5, space.6
- measures: yes

### FY-11 Button emphasis
- rule: Approve on approval cards and Seen on notice cards use solid `accent.fill` with `accent.on` text. Questions and decisions show options in the opened detail. Only the chosen answer uses the solid accent style. The agent can name one label from `actions` as `recommended_action` and supply an optional `recommended_reason`, shown as one line under the buttons. The reason line is not drawn in these reference frames. While unchosen, the recommended option uses `color-mix(in srgb, <accent> 14%, transparent)` with `text.action.accent` as the accent. The border is 1px in the same accent with `box-shadow: inset 0 0 0 1px <accent>`. The label uses the same accent at weight 600. Hover raises the tint to 22%. All other unchosen options use the standard outline. With no recommendation, every available answer option uses the standard outline. Fixtures record the named option's zero-based index as `recommended_index`, or null when the agent names none.
- states: list, detail-question, no-recommendation
- tokens: accent.fill, accent.on, text.action.accent, surface.card, border.hair, weight.semibold
- pairs: accent.on/accent.fill, accent.fill/surface.card
- measures: yes

### FY-12 Selected row
- rule: On Mac and web the selected row has a square corner and the card fill (surface.card; the surface.selected tint is not used by this row). iPhone has no selection.
- states: list
- tokens: surface.card
- measures: yes

### FY-13 Closed and spare rows
- rule: Done and Spare allowance rows use the secondary text colour for the title and carry no button.
- states: list-done, list-spare
- tokens: text.secondary
- measures: yes

### FY-14 Empty state
- rule: Centred, title "Nothing needs you" in primary colour, then "You are caught up." in tertiary colour, both 13. All tab counts read 0.
- states: empty
- tokens: type.body, text.primary, text.tertiary
- measures: yes

### FY-15 Row menu
- rule: Right-click on a row (Mac and web) opens a glass menu at the pointer. Items in order: the secondary option (Decline on approvals), Mark done, Open in detail, Copy link, then Dismiss in the failed colour. A pending approval has no Mark done and no Dismiss: closing it would hide an ask that stays open on the server, so its menu is the secondary option, Open in detail and Copy link. An item whose answer needs the detail (a step-up confirmation or a choice of several) offers no answer in the menu; Open in detail stays. The first item has focus on open; Tab moves through; Escape closes.
- states: row-menu
- tokens: radius.sheet, status.failed, glass.blur, shadow.popover
- pairs: status.failed/surface.card
- measures: yes

### FY-16 List column and opening
- rule: The Mac and web list column is 435 wide and its divider is draggable. A row tap opens the item: pushed page on iPhone, detail pane on Mac and web. Right edge of the column keeps the divider line.
- states: list, detail-question
- tokens: width.list
- measures: yes

## Open points

- OP-1 In the empty state the prototype header badge still reads 13 while the tab counts read 0. The rule says the badge equals the Needs you count, so native shows 0 or hides it.
- OP-2 Closed: the values that had no token now do: size.glyph (18), radius.button (8), radius.field (11), badge.header-width and badge.header-height (27 by 22), height.list-tab-phone (40) and height.list-tab (37.2 on Mac and web), and opacity.disabled (0.45).
- OP-3 iPhone latest message uses text.secondary; Mac and web use text.tertiary. Confirm the split is intended.
- OP-4 The alert edge is open (see protocol/needs.md).
- OP-5 In light, text.secondary and text.tertiary have the same value; they differ in dark. Decide whether light gets two values; until then native may use either in light.
- OP-6 The row time is the age since the item was filed, as the prototype shows. An item with replies has a more recent last message (item 106 was filed 14 min ago and last answered 6 min ago); confirm whether the app should show the filing age or the latest-activity age.

### FY-17 Item detail header
- rule: Keep “#N · Kind” together on one line. The originating chat link ellipsizes first. On iPhone and in narrow desktop panes, collapse the kind word to its icon and keep the number. Use equal padding above and below the header, 6px on iPhone and 14px on desktop. Use line.message (1.6) for the item description and thread comments below the header.
- states: detail-question
- tokens: space.1, space.3, space.6, type.meta, line.message
- measures: yes

### FY-18 Tab overflow
- rule: Move tabs that do not fit into More. Keep the selected tab visible after a switch, including when selected from More.
- states: tabs-more
- tokens: height.list-tab, height.list-tab-phone
- measures: yes

### FY-19 Item replies
- rule: Save unsent reply text per item across navigation and reload for up to 14 days after the last edit. Clear it when the user empties the field or sends the reply successfully. On opening or reopening an item with replies, start at the latest activity. Keep the user’s reading position while that item stays open. Use line.message for posted comments.
- states: detail-question
- tokens: type.body, line.message
- measures: no

### FY-20 Approval key
- rule: Open protected answers in item detail. On web, an enrolled browser passkey can confirm an answer when every option requires the approval key. Disable the answer buttons while the passkey prompt is open. If confirmation fails or is cancelled, keep the item open and the choices available, and explain that no answer was sent. After success, show the chosen answer and keep the item open. Without an enrolled passkey, direct the user to iPhone or Mac and point to Account settings for setup. Approve-only consent still uses device approval and permits Decline in the browser. iPhone and Mac confirm with their device approval keys.
- states: passkey-ready, passkey-failed
- tokens: type.meta, text.secondary, status.failed, accent.fill
- measures: yes

## Rev log

| rev | date | change |
|---|---|---|
| 1 | 2026-12-03 | First cut from the prototype build named above |
| 2 | 2026-12-04 | New build: the mission chip joins the meta line (FY-9, four new measures); OP-2 closed with the new tokens; the row menu leaves approvals open (FY-15); the box palette. Frames re-rendered; rows and other measures unchanged apart from the chip; iPhone: question detail is a pushed page, so the tab bar hides there, as on other pushed pages today. This does not settle the open app-shell question about the tab bar on pushed pages. |
| 3 | 2026-12-09 | Removed OWNER from the detail panel (our new-look build: origin and sessions identify the context); Chats badge 90 → 7 (updated mock unread count); question rows no longer show recommended-option buttons (FY-10: weighty choices are made in detail), freeing text width; detail CSV table previews restored to match CH-11. Release remains R (mock identity, not a layout requirement); For you arrows remain in the list header at a fixed position. Three design choices of our new-look build, not upstream behaviour, for the repo owner to decide at merge: (1) Attach uses + because a plain plus reads as “add” for files and media, one glyph for all attachment kinds; (2) browser address shows journal.example/u/you/N because numbered item routes make items linkable and match tracker links (matron.app was a placeholder host; the real link form is `<web host>/u/<name>/N` on each journal's own web host, under the web app's mount path if it is not served at the root); (3) the second agent message is labelled “Load test runner” to show which conversation the comment came from. Wider shell rail (our new-look build: 82px rail); phone tab badges include More, title inset and detail typography follow our new-look shell; approval target stays desktop to match its title, origin and chip. |
| 4 | 2026-12-14 | Image cards keep the format tag and size above the file name, like the CSV card ("PNG 84 KB"). The iPhone count badge is centred on the title (FY-1). Frames re-rendered from the new build. |
| 5 | 2026-12-20 | FY-11 gives the unchosen answer named by the agent a tint, stronger outline and semibold accent label. With no recommendation, all unchosen answers use the standard outline. Only the chosen answer is solid. Approve and Seen keep their solid style on approval and notice cards. FY-1 records a centred badge on iPhone and baseline alignment on Mac and web. |
| 6 | 2026-12-22 | Tab overflow keeps the selected tab visible. Detail header keeps number and kind together. |
| 7 | 2026-12-23 | Use the same text-only row for For you, Tasks and mission lists. |
| 8 | 2026-12-24 | Keep drafts with their items, return to the latest activity on reopen and support browser passkey confirmation. |
| 9 | 2026-12-24 | Specify the 1.6 line spacing already shown in item detail descriptions and comments. |
