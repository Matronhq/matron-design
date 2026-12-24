# Components

One row per shared component the screens use. `primitive` components are built once per platform and reused; `screen-local` ones belong to the screen that owns them. Every component named in a screen spec's `uses` list must have a row here (the spec-stamp check enforces it).

Native API names the system control to prefer where one exists. Glass uses the system glass APIs behind availability checks on iOS 26 and macOS 26; older systems and web use the fallback.

| id | name | kind | states | tokens | native API | fallback |
|---|---|---|---|---|---|---|
| item-row | Text-only item row for For you, Tasks and missions | primitive | default, selected, closed, spare, urgent, reorderable task | space.1, space.3, space.6, type.row-title, type.meta, type.label, weight.semibold, line.row-title, height.meta, tracking.row-title | List row with custom content | Plain list item |
| kind-glyph | Item kind glyph | primitive | question, task, decision, notice, approval | text.tertiary, size.glyph | SF Symbols | Inline SVG |
| count-badge | Count badge | primitive | zero (hidden or 0), 1 to 99, 100 and over, 9+ with exact accessible count for Quiet unread | badge.needs-you, surface.page, badge.pad-x, badge.header-width, badge.header-height, height.badge, height.count-chip, width.count-badge-min | Badge on a tab or label | Pill with the same fill |
| list-tabs | List tabs | primitive | selected, other, with count, overflow in More | type.body, weight.medium, weight.semibold, text.primary, text.tertiary, accent.fill, height.list-tab, height.list-tab-phone, border.tab-underline | Segmented or tab strip | Row of buttons |
| search-field | Search field | primitive | empty, filled, focused | surface.sunken, height.glass, height.field, type.body, radius.field, border.focus, size.glyph-search | Searchable field; iOS 26 glass capsule | Flat rounded field |
| row-button | Row button | primitive | filled, outline | height.pill, height.compact-button, height.phone-button, type.meta, weight.medium, radius.button, accent.fill, accent.on, tint.button-ring, tint.button-hover, opacity.disabled | Bordered or prominent button | Plain button |
| box-chip | Box chip | primitive | default | type.label, text.tertiary, size.dot, space.small-gap, line.compact-meta, box.1, box.2, box.3, box.4, box.5, box.6, box.7 | Label with a coloured dot | Text only |
| empty-state | Empty state | primitive | default | type.body, text.primary, text.tertiary | Content unavailable view | Centred text |
| row-menu | Row menu | primitive | open, focused item, destructive item | radius.sheet, glass.blur, shadow.popover, status.failed, width.menu, layer.menu, tint.menu-hover, tint.menu-glass-hover | Context menu; iOS 26 glass | Flat popover with the same shadow |
| status-pill | Status pill | primitive | needs you, working, done, failed | height.pill, radius.chip, size.status-glyph, tint.status, status.needs-you, status.working, status.done, status.failed | Label | Rounded label with a tinted fill |
| compact-control | Compact control | primitive | default, hover, pressed, disabled | height.compact-button, height.phone-button, radius.compact-control, size.glyph-medium, border.control-ring, tint.control-hover, scale.button-pressed, duration.quick, duration.press | Button | Rounded icon or text button |
| switch | Switch | primitive | on, off, disabled | width.switch, height.switch, height.switch-tall, size.switch-thumb, size.switch-thumb-tall, opacity.disabled | Toggle | Rounded track and thumb |
| sheet | Sheet | primitive | open, closed | width.sheet, width.dialog, height.sheet-viewport, width.grabber, height.grabber, radius.progress, radius.sheet, surface.dialog-scrim, layer.sheet | Sheet or presentation | Modal with scrim and drag handle |
| rail | Navigation rail | primitive | labelled, icons only, selected, pinned, running | width.rail, width.rail-tile, height.rail-tile, height.rail-avatar-tile, width.rail-shape, height.rail-shape, width.rail-label, line.rail, tracking.rail-label, tint.rail-hover, tint.rail-press | Sidebar | Vertical navigation tiles |
| phone-tabs | Floating phone tabs | primitive | selected, other, with count | height.tab-bar, width.tab-cell, height.tab-icon, line.tab-label, space.page-end, glass.blur | Tab bar | Floating row of tab buttons |
| running-ring | Running avatar ring | primitive | running, reduced motion, concentric Stop track and arcs | space.running-ring-gap, border.running-ring, duration.running-ring, status.working | Progress indicator | Ring around avatar |
| message-composer | Message composer | primitive | empty, typing, staged image, sending, stopped, working label with descenders | radius.composer, height.send, height.compact-button, height.phone-button, line.composer, line.composer-phone, line.composer-installed, count.composer-lines, height.composer-viewport, height.composer-fade | Multiline text field and buttons | Floating text area with actions |
| message-bubble | Message bubble | screen-local | own, agent, corner actions | surface.own-bubble, radius.bubble, space.small-gap, space.5, line.message, width.chat-bubble, width.bubble-share, width.bubble-share-phone | Message row | Rounded message and prose |
| usage-meter | Usage meter | primitive | ok, warn, critical, stale | height.usage-bar, radius.progress, usage.ok, usage.warn, usage.critical, usage.track, tint.usage-stale | Progress view | Coloured bar |
| file-preview | File preview | primitive | side panel, full-screen, staged image with Remove | width.preview-list-min, width.preview-chat-min, height.compact-button, radius.button, tint.chip, layer.preview, surface.media-scrim | File or media viewer | In-app preview |
| author-run | Author run | screen-local | first, continuation | type.label, text.tertiary | Custom native view | Semantic HTML |
| steps-card | Steps card | screen-local | collapsed, running, done, failed | height.control, status.working, status.done, status.failed | Custom native view | Semantic HTML |
| reply-card | Reply card | screen-local | pending, answered | surface.card, accent.fill | Custom native view | Semantic HTML |
| chat-list-row | Chat list row | screen-local | one-line title, status metadata, running helpers, idle helpers, unread | status.working, text.tertiary, space.4, space.chat-row-line-gap | Custom native view | Semantic HTML |
| item-viewer | Item viewer | screen-local | side panel, sheet, one-line number and kind, per-item reply draft | surface.card, radius.sheet | Custom native view | Semantic HTML |
| usage-overview | Usage overview | screen-local | week, day, month, custom | usage.ok, usage.track | Custom native view | Semantic HTML |
| project-tile | Project tile | screen-local | art, placeholder | surface.card, surface.sunken | Custom native view | Semantic HTML |
| view-toggle | View toggle | screen-local | tiles, list | surface.selected, text.primary | Custom native view | Semantic HTML |
| media-card | Chat media | screen-local | single, grid, poster, size, inline audio with seek | surface.card, radius.card | Native media view | Lazy media |
| file-card | File attachment | screen-local | excerpt, badge, preview tap | surface.card, radius.card | Native file view | Semantic HTML |
| box-status | Box status | screen-local | Now, Usage | surface.card, radius.card | Native list | Semantic HTML |
| settings-group | Settings group | screen-local | list, detail | surface.card, type.body | Native controls | Semantic HTML |
| chat-actions | Chat header and ⋯ | screen-local | regular, Coordinator with Routines, grouped menu, folded Tasks count | height.control, space.3, line.default | Menu with sections | Grouped popover |
| message-actions | Bubble message actions | primitive | hover Reply and Copy, touch Copy and Select text | radius.full, text.primary | Button | Labelled round buttons |
| jump-control | Jump to latest | primitive | round, send confirmation | height.send, line.meta, type.meta | Button | Round button with expanding label |
| reading-sheet | Reading sheet | primitive | item preview, helper transcript, tasks | space.7, width.reading-sheet-breakpoint, radius.sheet, surface.reading-scrim, surface.page | Native sheet options in [IP-1](../screens/item-panel/spec.md#ip-1-presentation) | Dialog with scrim, bottom-edge surface, scrolling body and in-flow reply footer above safe area or keyboard |
| permission-card | Quiet permission request | screen-local | pending connector or built-in tool with Details, pending command with wrapped command text, answered in folded activity | surface.card, text.primary, text.secondary | Disclosure and buttons | Details and buttons |
| quiet-activity | Quiet activity | screen-local | active wake and compaction, folded outcomes, helper with Open, pending reminder with actions | type.meta, type.label, space.2, status.failed | Disclosure and buttons | Details and buttons |
| staged-attachment | Staged image attachment | primitive | chip with Preview and Remove, viewer with Remove | space.2, radius.button, type.label | Buttons and native media view | Buttons and media dialog |
| session-usage | Session status footer | screen-local | desktop footer with model, effort and working folder | type.meta, text.tertiary | Popover | Dialog |
| browser-passkey | Browser passkey | primitive | setup, awaiting device approval, ready, confirming, retry, answered | type.body, type.meta, text.secondary, status.failed | Device approval key on iPhone and Mac | Account settings and browser passkey prompt |
