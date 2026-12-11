---
screen: settings
rev: 1
prototype_build: 53de995df110d6b5dc4e0ca700ba063b5ab0386d13039557265e1e66f94a8623
platforms: iphone, mac, web
uses: settings-group
---

# Settings

## States

| id | fixture | platforms | themes | shows |
|---|---|---|---|---|
| account | state-account.json | iphone, mac, web | light, dark | Account |
| new-chats | state-new-chats.json | iphone, mac, web | light, dark | New chats |
| appearance | state-appearance.json | iphone, mac, web | light, dark | Appearance |
| devices | state-devices.json | iphone, mac, web | light, dark | Devices |
| boxes | state-boxes.json | iphone, mac, web | light, dark | Boxes |
| for-you | state-for-you.json | iphone, mac, web | light, dark | For you |
| archive | state-archive.json | iphone, mac, web | light, dark | Archive |
| coordinator | state-coordinator.json | iphone, mac, web | light, dark | Coordinator |
| people | state-people.json | iphone, mac, web | light, dark | People |
| notifications | state-notifications.json | iphone, mac, web | light, dark | Notifications |
| users | state-users.json | iphone, mac, web | light, dark | Users |

## Rules

### ST-1 Settings groups
- rule: Settings groups are Account, New chats, Appearance, Devices, Boxes, For you, Archive, Coordinator, People, Notifications and Users. Account and New chats also expose Security and Developer settings on phone. On phone push the detail view for secondary groups; desktop retains the group navigation. Use descriptive helpers and native controls. New chats includes the switch “Offer to move pins to a new session”, off by default, with help “Show a suggestion when a pinned chat has a new session.”
- states: account, new-chats, appearance, devices, boxes, for-you, archive, coordinator, people, notifications, users
- tokens: surface.card, radius.card, type.body, type.label
- measures: yes

## Rev log

| rev | date | change |
|---|---|---|
| 1 | 2026-12-09 | New-look design default |
