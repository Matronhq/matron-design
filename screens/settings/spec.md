---
screen: settings
rev: 2
prototype_build: b125d5c31db5fc454548799771ea2e735e6d6d00098b0d388b0eb8ff8eadd2fc
platforms: iphone, mac, web
uses: settings-group, switch, browser-passkey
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
| coordinator | state-coordinator.json | iphone, mac, web | light, dark | Coordinator with independent transfer switches |
| people | state-people.json | iphone, mac, web | light, dark | People |
| notifications | state-notifications.json | iphone, mac, web | light, dark | Notifications |
| users | state-users.json | iphone, mac, web | light, dark | Users |
| account-passkey-entry | state-account-passkey-entry.json | web | light, dark | Add Passkey entry in Account |
| account-passkey | state-account-passkey.json | web | light, dark | Browser passkey setup form |
| account-passkey-awaiting | state-account-passkey-awaiting.json | web | light, dark | Browser passkey awaiting device approval |

## Rules

### ST-1 Settings groups
- rule: Settings groups are Account, New chats, Appearance, Devices, Boxes, For you, Archive, Coordinator, People, Notifications and Users. Account and New chats also expose Security and Developer settings on phone. On phone push the detail view for secondary groups; desktop retains the group navigation. Use descriptive helpers and native controls. In Coordinator, place “Let the Coordinator approve file transfers between my own boxes” immediately below the broader file-transfer switch. Keep it off by default and independent. Show it where the capability is available. The switch covers transfers between the user’s own boxes and sessions, including Coordinator-initiated transfers. Flagged files, user-only boxes and transfers involving anyone else still require the user. New chats includes the switch “Offer to move pins to a new session”, off by default, with help “Show a suggestion when a pinned chat has a new session.”
- states: account, new-chats, appearance, devices, boxes, for-you, archive, coordinator, people, notifications, users
- tokens: surface.card, radius.card, type.body, type.label
- measures: yes

### ST-2 Browser passkey
- rule: On web, offer Add Passkey in Account settings. Ask for a name, then show that the key awaits approval on iPhone or Mac, with the fingerprint to compare on the device. Once enrolled, say the browser is ready and show the name and fingerprint. iPhone and Mac use their device approval keys.
- states: account-passkey-entry, account-passkey, account-passkey-awaiting
- tokens: type.body, type.label, surface.card, radius.card
- measures: yes

## Rev log

| rev | date | change |
|---|---|---|
| 1 | 2026-12-09 | New-look design default |
| 2 | 2026-12-24 | Add the independent own-box transfer switch and the browser passkey setup and device approval steps. |
