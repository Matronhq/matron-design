# Components

One row per shared component the screens use. `primitive` components are built once per platform and reused; `screen-local` ones belong to the screen that owns them. Every component named in a screen spec's `uses` list must have a row here (the spec-stamp check enforces it).

Native API names the system control to prefer where one exists. Glass uses the system glass APIs behind availability checks on iOS 26 and macOS 26; older systems and web use the fallback.

| id | name | kind | states | tokens | native API | fallback |
|---|---|---|---|---|---|---|
| item-row | Item row (three-line) | screen-local | default, selected, closed, spare, urgent | space.1, space.3, space.6, type.row-title, type.meta, type.label | List row with custom content | Plain list item |
| kind-glyph | Item kind glyph | primitive | question, task, decision, notice, approval | text.tertiary | SF Symbols | Inline SVG |
| count-badge | Count badge | primitive | zero (hidden or 0), 1 to 99, 100 and over | badge.needs-you, surface.page, badge.pad-x | Badge on a tab or label | Pill with the same fill |
| list-tabs | List tabs | primitive | selected, other, with count | type.body, text.primary, text.tertiary, accent.fill | Segmented or tab strip | Row of buttons |
| search-field | Search field | primitive | empty, filled, focused | surface.sunken, height.glass, type.body | Searchable field; iOS 26 glass capsule | Flat rounded field |
| row-button | Row button | primitive | filled, outline | height.pill, type.meta, accent.fill, accent.on | Bordered or prominent button | Plain button |
| box-chip | Box chip | primitive | default | type.label, text.tertiary | Label with a coloured dot | Text only |
| empty-state | Empty state | primitive | default | type.body, text.primary, text.tertiary | Content unavailable view | Centred text |
| row-menu | Row menu | primitive | open, focused item, destructive item | radius.sheet, glass.blur, shadow.popover, status.failed | Context menu; iOS 26 glass | Flat popover with the same shadow |
| chat-bubble | Chat bubble | screen-local | agent, user | surface.card, surface.own-bubble, radius.card, shadow.glass | Custom native view | Semantic HTML |
| author-run | Author run | screen-local | first, continuation | type.label, text.tertiary | Custom native view | Semantic HTML |
| steps-card | Steps card | screen-local | collapsed, running, done, failed | height.control, status.working, status.done, status.failed | Custom native view | Semantic HTML |
| reply-card | Reply card | screen-local | pending, answered | surface.card, accent.fill | Custom native view | Semantic HTML |
| chat-list-row | Chat list row | screen-local | running helpers, idle helpers, unread | status.working, text.tertiary | Custom native view | Semantic HTML |
| item-viewer | Item viewer | screen-local | side panel, sheet | surface.card, radius.sheet | Custom native view | Semantic HTML |
| usage-overview | Usage overview | screen-local | week, day, month, custom | usage.ok, usage.track | Custom native view | Semantic HTML |
| project-tile | Project tile | screen-local | art, placeholder | surface.card, surface.sunken | Custom native view | Semantic HTML |
| view-toggle | View toggle | screen-local | tiles, list | surface.selected, text.primary | Custom native view | Semantic HTML |
| media-card | Chat media | screen-local | single, grid, poster, size | surface.card, radius.card | Native media view | Lazy media |
| file-card | File attachment | screen-local | excerpt, badge, preview tap | surface.card, radius.card | Native file view | Semantic HTML |
| box-status | Box status | screen-local | Now, Usage | surface.card, radius.card | Native list | Semantic HTML |
| settings-group | Settings group | screen-local | list, detail | surface.card, type.body | Native controls | Semantic HTML |
