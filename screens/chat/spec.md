---
screen: chat
rev: 16
prototype_build: 00a99fc1a132da8f4d9c9f4623da80059de2834163e02b2a67ffba68fb62bba8
platforms: iphone, mac, web
uses: message-bubble, author-run, steps-card, reply-card, media-card, file-card, chat-actions, message-actions, jump-control, reading-sheet, permission-card, item-row, staged-attachment, session-usage, quiet-activity
---

# Chat

Lengths are CSS px or Apple points. Generic fixtures use a fixed clock and locale.

## States

| id | fixture | platforms | themes | shows |
|---|---|---|---|---|
| conversation | state-conversation.json | iphone, mac, web | light, dark | Rich conversation with author runs, user and agent bubbles and lists |
| reply | state-reply.json | iphone, mac, web | light, dark | Pending reply card |
| steps-collapsed | state-steps-collapsed.json | iphone, mac, web | light, dark | Collapsed header with running indicator and summary |
| steps-running | state-steps-running.json | iphone, mac, web | light, dark | Expanded steps with active command |
| steps-done | state-steps-done.json | iphone, mac, web | light, dark | Expanded completed steps |
| steps-failed | state-steps-failed.json | iphone, mac, web | light, dark | Expanded failed steps |
| answered | state-answered.json | iphone, mac, web | light, dark | Answered reply |
| media | state-media.json | iphone, mac, web | light, dark | Media |
| media-three | state-media-three.json | iphone, mac, web | light, dark | Media three |
| media-more | state-media-more.json | iphone, mac, web | light, dark | Media more |
| video | state-video.json | iphone, mac, web | light, dark | Video |
| video-large | state-video-large.json | iphone, mac, web | light, dark | Video large |
| audio | state-audio.json | iphone, mac, web | light, dark | Audio |
| files | state-files.json | iphone, mac, web | light, dark | Files |
| file-excerpts | state-file-excerpts.json | iphone, mac, web | light, dark | File excerpts |
| file-badges | state-file-badges.json | iphone, mac, web | light, dark | File badges |
| file-over-cap | state-file-over-cap.json | iphone, mac, web | light, dark | File over cap |
| reply-media | state-reply-media.json | iphone, mac, web | light, dark | Reply media |
| header-fold | state-header-fold.json | iphone, mac, web | light, dark | Header fold |
| events-collapsed | state-events-collapsed.json | iphone, mac, web | light, dark | events collapsed |
| events-expanded | state-events-expanded.json | iphone, mac, web | light, dark | events expanded |
| events-running | state-events-running.json | iphone, mac, web | light, dark | events running |
| events-failed | state-events-failed.json | iphone, mac, web | light, dark | events failed |
| subagents | state-subagents.json | iphone, mac, web | light, dark | Mixed provider chips with done, running and failed badges |
| subagent-open | state-subagent-open.json | iphone, mac, web | light, dark | Read-only helper pane and sibling switcher |
| media-tall | state-media-tall.json | iphone, mac, web | light, dark | Caption width under tall single image |
| media-wide | state-media-wide.json | iphone, mac, web | light, dark | Caption width under wide single image |
| media-tiny | state-media-tiny.json | iphone, mac, web | light, dark | Caption width under tiny single image |
| phone-header | state-phone-header.json | iphone | light, dark | Release desk chat header with a count on ⋯ |
| header-meters | state-header-meters.json | mac, web | light, dark | Regular desktop chat with the Session status gauge and both inline meter columns |
| header-meters-one | state-header-meters-one.json | mac, web | light, dark | Regular desktop chat with the Session status gauge and only the first inline meter column |
| coordinator-header | state-coordinator-header.json | iphone, mac, web | light, dark | Coordinator header with Your requests |
| coordinator-menu | state-coordinator-menu.json | iphone, mac, web | light, dark | Coordinator menu with Routines and display choices |
| helpers-menu | state-helpers-menu.json | iphone, mac, web | light, dark | Rooms and one Helper sessions entry |
| message-actions | state-message-actions.json | iphone, mac, web | light, dark | Sender-row actions and touch Copy |
| message-actions-continuation | state-message-actions-continuation.json | mac, web | light, dark | Hover actions on a continuation bubble |
| jump-sent | state-jump-sent.json | iphone, mac, web | light, dark | Send confirmation while reading above the latest message |
| quiet-expanded | state-quiet-expanded.json | iphone, mac, web | light, dark | Expanded Quiet event group |
| permission-pending | state-permission-pending.json | iphone, mac, web | light, dark | Allow Read with the file path above collapsed Details |
| permission-command | state-permission-command.json | iphone, mac, web | light, dark | A long built-in command wraps in full |
| permission-answered | state-permission-answered.json | iphone, mac, web | light, dark | Allowed and denied permissions in expanded folded activity |
| tasks-panel | state-tasks-panel.json | iphone, mac, web | light, dark | Tasks and decisions with reorderable rows |
| tasks-sheet | state-tasks-sheet.json | mac, web | light, dark | Tasks and decisions below the reading-sheet breakpoint |
| subagent-sheet | state-subagent-sheet.json | mac, web | light, dark | Read-only helper transcript below the reading-sheet breakpoint |
| reminder-pending | state-reminder-pending.json | iphone, mac, web | light, dark | Pending reminder with Send now and Cancel timer |
| quiet-helper-open | state-quiet-helper-open.json | iphone, mac, web | light, dark | Expanded Quiet helper row with Open |
| quiet-working | state-quiet-working.json | iphone, mac, web | light, dark | Wake notice for a direct message |
| quiet-compacting | state-quiet-compacting.json | iphone, mac, web | light, dark | Compaction in progress remains visible |
| quiet-outcomes | state-quiet-outcomes.json | iphone, mac, web | light, dark | Folded compaction, restart, recovery and spawn outcomes |
| quiet-nudge-reply | state-quiet-nudge-reply.json | iphone, mac, web | light, dark | Reply to an unseen-items nudge folded in Quiet |
| select-text | state-select-text.json | iphone, web | light, dark | Select text in the touch message menu on iPhone and narrow web |
| staged-attachment | state-staged-attachment.json | iphone, mac, web | light, dark | Composer with image preview and inline removal |
| staged-attachment-viewer | state-staged-attachment-viewer.json | iphone, mac, web | light, dark | Staged image viewer with Remove |
| usage-footer | state-usage-footer.json | mac, web | light, dark | Session status popover with model, effort and folder |

## Rules

### CH-1 Lane
- rule: Fill the pane with a single scroll lane, leaving a 14px gutter (space.panel-gutter) on each side. Cap the inner frame at 1400px and centre it only when the pane is wider than the frame plus both gutters. Align the composer, summary, find bar and floating controls to that frame.
- states: conversation, coordinator-header, header-meters-one, header-meters
- tokens: width.chat-frame-max, space.panel-gutter
- measures: yes

### CH-2 Bubbles
- rule: Agent prose has the For you card material: surface.card, hairline, card radius and glass shadow, 8 by 10 padding. User bubbles are right-aligned with own-bubble fill and capped to 86% and 640 on wide panes; rich content remains in the lane. A Markdown table uses the bubble’s free width before its cells wrap. If it still cannot fit, it scrolls horizontally inside the bubble. Agent prose and user bubbles use line.message (1.6), giving 20.8px lines on a 13px body and 24px lines on the iPhone’s 15px body. Give inline item, path and code reference pills border.hair (1px) vertical padding and space.2 (4px) horizontal padding inside the existing line box, leaving about 3px between pills on consecutive lines.
- states: conversation
- tokens: surface.card, line.default, border.hair, radius.card, shadow.glass, space.4, space.5, surface.own-bubble, width.chat-bubble-phone, width.bubble-share, line.message, space.2
- pairs: text.primary/surface.card, text.primary/surface.own-bubble
- measures: yes

### CH-3 Author runs
- rule: Show author and time at the beginning of a run, not on each continuation; list markers align at the text edge, with hanging text rather than a separate lane. The number and period of a nested ordered-list marker stay together.
- states: conversation
- tokens: text.tertiary, type.label, type.body
- pairs: text.tertiary/surface.page
- measures: yes

### CH-4 Steps
- rule: Collapsed header reads “N steps · [grouped summary]”; singular is “1 step”. Example: “4 steps · Searched code, read 2 files, ran 2 commands”. Expanded rows read “Searched the code”, “Read 2 files”, “Ran a command”, “Running a command” in the sample; each has a 16-wide glyph, a flexible ellipsized action, a 44-wide right-aligned metadata cell, and a 16-wide status cell, separated by 8. The header and each row are 32 high on desktop. Running uses teal spinner, done a check, failed a cross; running row is not a disclosure. Phone rows and header use the 44 touch target. The collapsed header has the running indicator; in expanded state the running row owns it. Completed grouped rows disclose their constituent steps; failed rows disclose details and carry a cross.
- states: steps-collapsed, steps-running, steps-done, steps-failed
- tokens: height.control, height.glass, space.7, space.4, status.working, status.done, status.failed, radius.card
- pairs: text.primary/surface.card, text.tertiary/surface.card, status.working/surface.card, status.done/surface.card, status.failed/surface.card
- measures: yes

### CH-5 Reply
- rule: A reply card offers the available answer actions and typed reply. A recommended answer uses the tinted emphasis in FY-11. After answering, replace the card body with “Replied” and the item number, plus “Closed” if the item is closed, and remove the answer actions.
- states: reply, answered, header-fold
- tokens: surface.card, radius.card, accent.fill, accent.on, text.action.accent, text.tertiary, weight.semibold
- pairs: accent.on/accent.fill, text.tertiary/surface.card
- measures: yes

### CH-6 Media
- rule: 320 desktop / 240 phone maximum media height. Preserve single-image aspect ratio; grids use crops, a shared gap and outer radius. Captions live on the bubble surface. Several images or videos in a row from one sender, at most 2 minutes apart, form one card. A captioned item closes the card and gives it its caption. Grid: 2 side by side; 3 as one large plus two small; 4 or more as 2×2 with +N from the fifth. Video loads its first frame only near view and when it's at most 8 MB on a laptop or 2 MB on a phone; otherwise it shows its size and downloads on play. No new client library, nothing in the initial bundle. Load media on demand; native playback and existing viewer. For audio files, show Play or Pause, a seek bar, the filename, duration and size in each track row. Load the track when playback or seeking starts. Label Play, Pause and Seek with the track name. Use line.message for captions. Audio captions use 13px type with 20.8px leading and 6px top padding.
- states: media, media-three, media-more, video, video-large, audio, reply-media
- tokens: radius.card, surface.card, size.media-cap, size.media-cap-phone, line.message
- measures: yes

### CH-7 Cost and file cards
- rule: Anything heavy loads only near view (IntersectionObserver), and on a phone only on tap when costly (the first PDF page needs pdf.js: lazy chunk, never in the initial bundle; on phone show the PDF card without the page until tapped, or a server thumbnail when the journal provides one). The journal's /media sends whole files (no range requests), so: CSV, text and code excerpts load near view only when the file is at most 256 KB (64 KB on a phone); bigger files show the badge card (group d style) with a "Preview" tap that loads it. Raster / HEIC: /media/:id/preview; HEIC conversion requires journal support.
- states: files, file-excerpts, file-badges, file-over-cap
- tokens: surface.card, radius.card
- measures: yes

### CH-8 Header fold
- rule: Use the title of the selected chat row, including its pin label when opened from a pin. In regular desktop chats, omit letter avatars, show the state dot, box and model in the metadata line, and use the model label once. Both regular and Coordinator desktop headers keep a gauge button that opens Session status. It folds into ⋯ when the header runs out of room. Regular chats can also show inline usage meters when they fit. The first column is eligible at a chat-pane width of 860px and the second at 1000px. Phone regular chats show Find and ⋯ and let the title take two lines. Box and mission share the next line with a 6px gap and ellipsize. When both are present the box can use up to 55% of that line. Put phone Media, Session status and Tasks in ⋯ and show the folded Tasks count on its trigger. On desktop keep the shared fit order, with each action in one place. The iPhone header is 58px tall, including space.3 (6px) above and space.4 (8px) below the content.
- states: phone-header, coordinator-header, header-fold, header-meters, header-meters-one
- tokens: height.control, space.3, text.primary, space.4
- measures: yes

### CH-9 Media actions
- rule: Each expandable tile shows Download followed by Expand at its top-right when both fit, with a 6px inset and a 4px gap. Keep Expand and hide Download when the tile is too narrow. The reference build uses Expand only below 90px on desktop and below 200px for phone and coarse-pointer grid tiles. The +N overlay stays below the controls. Use rounded 32×32 scrim buttons (rgba(0,0,0,.65)) with white 16px icons, and 44×44 buttons with 20px icons on phone and coarse pointers. Audio actions sit at the right of each track row without a scrim. File actions sit in the header. Files without a viewer offer Download only. Set the sender gap to 8px and the pinned summary to the full pane width with 16px margins.
- states: media, media-three, media-more, video, audio, files, file-badges, reply-media
- tokens: radius.card, height.control, height.glass, space.2, space.3, space.4, size.media-icon, size.media-icon-phone, surface.media-scrim, text.media-on
- pairs: text.media-on/surface.media-scrim
- measures: no

### CH-10 Reply media
- rule: Agent replied shows the first attachment of a grouped comment and +N for remaining pictures in that group; separate earlier comments keep the latest single image visible. Open the tapped item’s attachment collection, not the chat collection.
- states: reply-media
- tokens: surface.card, radius.card
- measures: no

### CH-11 File preview shapes
- rule: PDF shows page 1 (tap Preview first on phone when no thumbnail). CSV / TSV share a 4 × 4 table excerpt; text and code show a short source excerpt. Office, archive and unrecognized files use a type badge, file name and size with Download only. Files above the preview cap use the badge treatment with a Preview button.
- states: files, file-excerpts, file-badges, file-over-cap
- tokens: radius.card, type.meta, surface.card, height.control
- measures: no

### CH-14 Event rows
- rule: Agent and user messages, cards that ask for something (approvals, consent, questions, reply cards), and errors that need the user stand alone. Answered permission requests join the background activity as one Allowed or Denied line. Consecutive background events fold into one collapsed “N updates” row, with the latest time at right. Tap to expand. One event uses the same quiet one-line style. In Quiet, keep direct-message wake and compaction notices visible while active. Drop the wake notice once resumed and suppress successful wakes for room messages or chat requests. Fold both ends of a finished compaction, successful restarts, recovered errors and spawn outcomes. Recovered errors count as updates. Failed and declined spawns count as failures. Keep the Coordinator nudge about unseen items hidden in both Quiet and Everything. Fold replies to it in Quiet and show them inline in Everything. Steps-only work cards fold in as one line, e.g. “Ran 4 steps · 2 min”. A still-running tool appears once with its latest duration; identical events collapse with ×N; superseded renames keep only the last. When a tool is running, name it in the summary: “3 updates · Running a command · 10 min”. The running dot and duration update live; when done, show “N updates”. Show seconds only under 1 minute (45 s); from 1 minute, whole minutes only (6 min); from 1 hour, hours and whole minutes (1 h 5 min). Errors needing nothing from the user fold in: append “· 1 failed” in danger colour and mark the expanded row. Group header 28px desktop, 44px phone; child rows 28px; label 12px, time 11px; 10px left inset, 1px guide line, 6px gap, 4px vertical padding; summary has 10px horizontal padding, child 8px; › rotates when expanded; running dot 4px. Secondary text, tertiary time, failed status colour, working status colour, default line. A nonempty description takes priority over the file label. For Read, Edit, Write, MultiEdit, NotebookEdit, apply_patch and file_change, show only the final path component (split on either slash style), replace line-break runs with a space, trim, then cap at 80 characters without an ellipsis. Missing or invalid basenames use the fallback below. Folded reminders retain the most recent valid basename and description independently. A pending reminder stays on its own with 32px Send now and Cancel timer controls. In Quiet, fold the reminder with its prompt and Sent or Cancelled outcome after either action. In Everything, show the outcome on the original card.
- states: events-collapsed, events-expanded, events-running, events-failed, quiet-expanded, reminder-pending, quiet-working, quiet-compacting, quiet-outcomes, quiet-nudge-reply
- tokens: type.meta, type.label, space.1, space.2, space.3, space.4, space.5, border.hair, text.secondary, text.tertiary, status.failed, status.working, line.default
- measures: yes

**New-look wording table**

| Before | After |
|---|---|
| Idle 51 min — asked this session to refresh… | Idle 51 min · asked to refresh |
| Compacted — context now 3.7k/1m | Compacted the conversation |
| Context compacted — conversation history was summarized to free up space | Compacted the conversation |
| /compact is already queued | Conversation shortening is already scheduled |
| Sending /compact | Shortening the conversation |
| Delivered 1 queued message | Sent 1 queued message |
| Sending 2 queued messages: | Sending 2 queued messages |
| No queued messages | No messages waiting |
| Session was idle, auto-resuming | Resuming the inactive session |
| A restart is pending | Restart scheduled |
| Waiting for turn to finish before restarting | Restarting after this reply |
| Restarting… | Restarting the session |
| Codex session restarted. | Restarted the session |
| Session stopped. | Stopped the session |
| Session ended (exit 0) | Session ended normally |
| Logged out | Signed out |
| Allowed once | Allowed once |
| Always allowing | Always allowed |
| Could not deliver your message | Message not sent · try again |
| Could not deliver your answer | Answer not sent · try again |
| The session couldn’t resume | Could not resume · start a new session |
| That conversation can no longer be found or resumed | Conversation unavailable · start a new session |
| Could not carry on | Could not continue |
| Session ended (exit 1) | Session ended unexpectedly |
| Mission renamed · Release review | Renamed mission · Release review |
| Mission started · Release review | Started mission · Release review |
| Joined mission | Joined mission |
| Left mission | Left mission |
| Mission closed | Closed mission |
| Mission closed with two items open | Closed mission with two items still open |
| Mission handed to Reviewer · Release review | Transferred mission to Reviewer |
| Agent saved a memory · Release checklist | Saved a memory · Release checklist |
| Agent updated a memory · Release checklist | Updated a memory · Release checklist |
| You deleted a memory · Release checklist | You deleted a memory · Release checklist |
| This chat is now the Coordinator | This chat is now the Coordinator |
| This chat is no longer the Coordinator | This chat is no longer the Coordinator |
| Coordinator created a routine · Daily check | Created a scheduled task · Daily check |
| Coordinator updated a routine · Daily check | Updated a scheduled task · Daily check |
| You deleted a routine · Daily check | You deleted a scheduled task · Daily check |
| Coordinator · Daily check · Done | Ran scheduled task · Daily check |
| Coordinator · Daily check · Queued | Scheduled task waiting · Daily check |
| Routine missed · Daily check | Missed scheduled task · Daily check |
| Routine not delivered · Daily check — no Coordinator box | Daily check not sent · no Coordinator machine |
| Routine not delivered · Daily check — timeout | Daily check not sent · timed out |
| Routine session-health | Checked session health |
| Coordinator approved the spawn request | Coordinator approved starting a helper |
| Coordinator declined the chat request | Coordinator declined the chat request |
| Spawned session started | Started a helper session |
| Spawn declined | Helper request declined |
| Spawn request expired | Helper request expired |
| Spawn failed — timeout | Could not start helper · timed out |
| Spawn request resolved | Helper request answered |
| Agent spawn request | Request to start a helper |
| Sam → an agent chat · #14 | Sam requested an agent chat · #14 |
| 19 important things unseen for over 2 hours | 19 important updates unread for over 2 h |
| Reminder #12 (set by the agent): “Check the release” | Reminder · Check the release |
| Timer #12: sending “Check the release” | Sending reminder · Check the release |
| Idle 51 min — asked this session to refresh its mission status before it sleeps. | Idle 51 min · asked to refresh mission status |
| Idle 51 min — compacting this session’s context (42%) before it sleeps. | Idle 51 min · shortening the conversation |
| Idle 51 min — asked this session to refresh its mission status; compacting its context (42%) once it answers. | Idle 51 min · asked to refresh and will shorten the conversation |
| Model switched — carrying on. | Switched models · continuing |
| You are now in a room | Joined the room |
| Sam: The example review is ready. | Received a room message from Sam |
| Agent “Sam” requests a chat with this session about “Release check” | Sam requested a chat · Release check |
| Agent “Sam” asks to join the chat “Release check” | Sam asked to join · Release check |
| Agent “Sam” started a chat with this session | Sam started a chat |
| Example link | Shared a link |
| 3 sessions crashed within 60s | 3 sessions crashed within 1 min |
| The usage limit has reset — carrying on automatically. | Usage limit reset · continuing |
| The usage limit has reset — sending the Coordinator’s carry-on now. | Usage limit reset · continuing the Coordinator’s task |
| Queued — this chat is mid-turn. It will be delivered when the turn ends. | Message waiting until the reply finishes |
| Not delivered — this chat is muted. | Message not sent · chat muted |
| This session was asleep — waking it to deliver a message from an agent chat room. | Waking the session to deliver a message |
| Couldn’t deliver 1 queued message to this chat — it’s still in the room, and the agent can re-read it with agent_chat_read. | Message not sent · still available in the room |
| Example other | Session update |
| Bash running · 10m | Running a command · 10 min |
| exec_command running · 10m | Running exec_command · 10 min |
| Read running · 10m | Reading a file · 10 min |
| Grep running · 10m | Reading files · 10 min |
| Glob running · 10m | Reading files · 10 min |
| Edit running · 10m | Editing a file · 10 min |
| Write running · 10m | Editing a file · 10 min |
| MultiEdit running · 10m | Editing a file · 10 min |
| apply_patch running · 10m | Editing a file · 10 min |
| file_change running · 10m | Editing a file · 10 min |
| WebFetch running · 10m | Searching the web · 10 min |
| WebSearch running · 10m | Searching the web · 10 min |
| Task running · 10m | Running a subagent · 10 min |
| Agent running · 10m | Running a subagent · 10 min |
| NotebookEdit running · 10m | Running NotebookEdit · 10 min |
| TodoWrite running · 10m | Running TodoWrite · 10 min |
| AskUserQuestion running · 10m | Running AskUserQuestion · 10 min |
| Skill running · 10m | Running Skill · 10 min |
| ToolSearch running · 10m | Running ToolSearch · 10 min |
| mcp__calendar__list_events running · 10m | Using calendar · 10 min |
| Other tool running · 10m | Running Other tool · 10 min |
| Bash failed | Command failed · retried |
| Steps-only work card | Ran 4 steps · 2 min |
| Read running · 10m (file available) | Reading index.js · 10 min |
| Edit running · 10m (file available) | Editing index.js · 10 min |
| Write running · 10m (file available) | Editing index.js · 10 min |
| MultiEdit running · 10m (file available) | Editing index.js · 10 min |
| NotebookEdit running · 10m (file available) | Editing index.js · 10 min |
| apply_patch running · 10m (file available) | Editing index.js · 10 min |
| file_change running · 10m (file available) | Editing index.js · 10 min |
| Read running · 6m (description: Reviewing the release; file: index.js) | Reviewing the release · 6 min |


### CH-12 Provider subagent chips
- rule: Show the helper’s own provider mark by actual model first, backend second; use the standalone status glyph when unknown. Anthropic and OpenAI marks are 13 × 13, secondary ink. Overlay an 8 × 8 status badge at right −3px and bottom −2px with a hairline sunken halo: working ring 1px, completed check, failed x, or tertiary dot for idle and stopped. Desktop chips paint at 23px, phone chips at 25px in the strip and 23px in the switcher, each within a 44 × 44 minimum phone target; strip height is 45px including its hairline. Desktop strip includes title, model and duration; phone strip and sibling switcher show title only. Use name and status in accessible button labels, current state on the open helper, and a named Switch subagent group. The chats-list branch icon retains its total helper count and running/idle state; do not duplicate that count in the strip. In Quiet, Helper sessions (N) opens the panel from ⋯. Place the strip immediately below the chat header (or Find when open), above Summary; leave an 8px gap before Summary. Keep the strip’s hairline and horizontal scrolling, with no reserved row when there are no helpers. The compact nudge follows Summary. See [CH-22](#ch-22-helper-reading-sheet) for the read-only helper pane.
- states: subagents, subagent-open
- tokens: text.secondary, text.tertiary, status.working, status.done, status.failed, surface.sunken, surface.raised, border.hair, height.glass, type.meta, type.label
- measures: yes

### CH-13 Captioned single images
- rule: For a captioned single image, use the available width for the bubble and wrap the caption across the bubble's inner width. Draw the image at its intrinsic size, scaling down as needed to fit the available width and height cap while preserving aspect ratio. Align the image and caption at the leading edge and keep the caption outside the image hit target. An uncaptioned image bubble may shrink to the intrinsic or capped image width. Keep a minimum 44px image target on touch screens without drawing a placeholder behind small images. Use line.message for the caption.
- states: media-tall, media-wide, media-tiny
- tokens: radius.card, surface.card, size.media-cap, size.media-cap-phone, height.glass, line.message
- measures: yes

### CH-15 Chat menu
- rule: Group the available ⋯ actions in this order. In this chat has Media, Session status and Tasks on phones. Both desktop headers keep the gauge button that opens Session status and move that action into ⋯ when it folds. Regular desktop chats can also show the inline meter columns at the pane widths in [CH-8](#ch-8-header-fold). Related has Rooms and one “Helper sessions (N)” entry that opens the helper panel. Sharing has Share and Shared with. Session has Notifications, Model and effort, Compact and Browser tools. Organize has Pin and Mark read. Archive is last. On Coordinator, show Routines in ⋯ only when it folds out of the header. Show Quiet and Everything together in ⋯ only when the pair folds out of the header. Helpers use the branch glyph, agent rooms use the speech bubble with a two-way arrow, and Share and Shared with keep their people glyphs.
- states: header-fold, coordinator-menu, helpers-menu
- tokens: size.glyph, line.default, text.primary
- measures: no

### CH-16 Message actions
- rule: On hover or keyboard focus, show Reply and Copy side by side at the trailing end of the agent sender row. On continuation bubbles, float the pair in the bubble’s top-right corner without changing its height. User messages show Reply at the leading corner. On touch, keep Copy visible for the latest agent reply in the same trailing sender-row slot, with a minimum 44 × 44 target. For a continuation, place touch Copy in the sender row for its run. Keep Reply in the long-press message menu and retain the iPhone right swipe to reply. Reply opens the quote composer and Copy confirms with “Copied”. On touch, offer Select text in the long-press menu for visible text messages. Close the menu and start with the message body selected so the user can adjust the selection. Clear the selection when it is dismissed or moves out of the message.
- states: message-actions, message-actions-continuation, coordinator-header, coordinator-menu, select-text
- tokens: radius.full, text.primary, height.glass
- measures: yes

### CH-17 Jump to latest
- rule: While reading above the latest message, the round down arrow expands in place after a send to “Sent ✓ · Jump to latest ↓”, then collapses to the arrow. Phones omit the check. Preserve the reading position on send and scroll to the end on tap. Jump, Send, Stop and the working pill are 36px high. Draw the Stop track and moving arcs on the same centre and radius. The floating up arrow shown in phone-header is “Jump to my last message”. It appears when your last message is more than a screen above the iPhone viewport. The filled up arrow inside the composer is Send. Use the activity label type for the confirmation and leave room for descenders inside the working label’s ellipsis clip.
- states: jump-sent, phone-header
- tokens: height.send, type.meta, line.meta, space.1
- measures: yes

### CH-18 Expanded Quiet rows
- rule: Use a 2px gap between expanded background rows. Align the time, glyph and single-line preview in columns. Give a folded helper-session row a trailing Open button that opens that helper’s read-only transcript.
- states: quiet-expanded, quiet-helper-open
- tokens: space.1, type.meta
- measures: yes

### CH-19 Quiet permissions
- rule: Keep a pending permission request as a standalone card with a plain “Allow …?” title and Allow and Deny actions. Connector requests show the action in the title and put the tool name and input under Details. Read, Write, Edit, NotebookEdit, Grep and Glob requests show their file or search target under the title in the monospaced code font used for commands, wrapped in full when it is long, with the raw input folded under Details. Write a search target as “pattern in path (glob glob)”, leaving out a path or glob the request does not set. Show the full raw input instead of the target whenever the target could mislead. That applies when the input cannot be parsed or repeats a field, when a file request does not name exactly one path, or when a search has no pattern or sets anything besides pattern, path and glob. It also applies when a value to show is empty, starts or ends with a space, or contains line breaks or hidden characters, when a search value contains a space other than the ordinary one, when a search pattern contains “ in ” or “ (glob ” or ends with “ in” or “ (glob”, and when a search path contains “ (glob ” or ends with “ (glob”. Show built-in commands in full with wrapping. Once answered, fold the outcome into Quiet activity.
- states: permission-pending, permission-command, permission-answered
- tokens: text.primary, text.secondary, surface.card, space.2, space.3
- measures: yes

### CH-20 Tasks and decisions
- rule: Use the page surface and the shared [panel layout](../item-panel/spec.md#ip-1-presentation) for Tasks and decisions, including the sheet surface and safe-area handling. Use the For you row with a single-line title and time at right. On touch, press and hold an open task row before dragging to reorder it. With a pointer, drag from any non-interactive point of an open task row. Leave Needs-you questions and completed rows fixed.
- states: tasks-panel, tasks-sheet
- tokens: surface.page, space.7, width.item-panel, width.item-panel-min, width.item-panel-max, width.item-overlay-breakpoint, width.reading-sheet-breakpoint, radius.sheet, surface.reading-scrim
- measures: yes

### CH-21 Coordinator header
- rule: Give Coordinator its avatar, Find, Your requests and ⋯ on phones. Both desktop headers keep the gauge button that opens Session status and fold it into ⋯ when the header runs out of room. Only regular chats can also show inline meters, starting at the pane widths in [CH-8](#ch-8-header-fold). Show Routines as an icon button when it fits. Keep Quiet and Everything in the header when they fit and follow [CH-15](#ch-15-chat-menu) when the controls fold.
- states: coordinator-header, coordinator-menu
- tokens: height.glass, height.control, space.3, space.4
- measures: yes

### CH-22 Helper reading sheet
- rule: Use the shared [panel layout](../item-panel/spec.md#ip-1-presentation) for the helper pane. Keep the helper transcript read-only and scroll it below the helper header and sibling switcher.
- states: subagent-open, subagent-sheet
- tokens: space.7, width.item-panel, width.item-panel-min, width.item-panel-max, width.item-overlay-breakpoint, width.reading-sheet-breakpoint, radius.sheet, surface.reading-scrim
- measures: yes

### CH-23 Staged images
- rule: In the chat composer, show each staged image as a compact chip with a 28 × 28px Preview thumbnail and a 20px inline Remove control. Preview opens the staged images in the media viewer. Remove in the viewer removes the current attachment from the draft and closes the viewer. Closing the viewer on its own keeps the attachments.
- states: staged-attachment, staged-attachment-viewer
- tokens: space.2, radius.button, type.label
- measures: yes

### CH-24 Session status footer
- rule: On desktop, the gauge button opens Session status. In that popover, place the full model name and explicit effort on one muted line below the usage and box vitals. Set the line in 12px type. Omit the effort suffix when the box supplies the default. Show the working folder, when present, on its own muted line beneath the model.
- states: usage-footer
- tokens: type.meta, text.tertiary
- measures: yes

## Rev log

| rev | date | change |
|---|---|---|
| 1 | 2026-12-08 | Initial new-look reference |
| 2 | 2026-12-09 | Pinned new-look build and its design defaults |
| 3 | 2026-12-09 | Default event folding, new-look wording and event-row frames. |
| 4 | 2026-12-09 | File-tool basenames, fallback and reminder retention. |
| 5 | 2026-12-09 | Provider marks, corner status badges and phone targets. |
| 6 | 2026-12-10 | Captioned extreme media shapes and final reference refresh. |
| 7 | 2026-12-20 | CH-5 uses the shared recommendation style. CH-9 keeps Expand on narrow tiles. CH-13 gives width to the bubble and caption while preserving the image's intrinsic size and cap. |
| 8 | 2026-12-22 | Phone headers, grouped menus, bubble actions, jump confirmation and tighter expanded event rows. |
| 9 | 2026-12-22 | Match the chat row title and show the mission name beside the box on phones. |
| 10 | 2026-12-23 | Restore helper-strip rules, align message actions, and identify the phone jump controls. |
| 11 | 2026-12-23 | Show touch Copy in the sender row and name the ordinary phone chat Release desk. |
| 12 | 2026-12-23 | Use reading sheets at narrow widths, fold answered permissions, and align the desktop header, Stop control, Coordinator menu and Tasks rows. |
| 13 | 2026-12-23 | Share desktop panel placement and widths across item viewer, Tasks and helpers. Update the Tasks and helper references and specify how to reorder open tasks. Fold non-command permission input into Details and show a long command wrapping in full. Call the phone menu entry and desktop gauge Session status. Show regular desktop chats with one and two meter columns and fold Coordinator controls when needed. |
| 14 | 2026-12-24 | Message line spacing changed from 1.42 to 1.6. The frames already showed 1.6. Specify inline pill padding and the 58px iPhone header, including its 6px top and 8px bottom padding. |
| 15 | 2026-12-24 | Show reminder actions, helper links, Quiet event placement, text selection, staged attachments and the Session status footer. Specify inline audio playback and caption leading. |
| 16 | 2026-12-24 | Show file and search targets on Quiet permission cards in the code font, and say when the raw input replaces them. Fill the chat pane up to 1400px and let Markdown tables use the available bubble width before wrapping. |
