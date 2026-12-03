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
