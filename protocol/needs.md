# Protocol needs

What a screen shows, whether the journal protocol carries it today, and the fallback when it does not. "Carried" is read from the item shape in the journal's protocol document; confirm against the build you target.

## For you

| field shown | where | carried today | fallback |
|---|---|---|---|
| item number | meta line, number with a leading hash | yes, `num` | none needed |
| kind | glyph | yes, `kind` (question, task, decision, notice); approvals are questions with `consent` set | treat `consent` as approval |
| title | row title | yes, `title` | none needed |
| needs-you membership | Needs you tab, header count | yes, open items with `awaiting` set to the user; a notice that was opened but not yet marked Seen is still awaiting the user, so it stays | none needed |
| all-open membership | All open tab (web) | yes, open items: those above plus items with an agent and other open items | hide the tab |
| done membership | Done tab | yes, the Done view of the items list | none needed |
| spare membership | Spare allowance tab | yes, open tasks with the `spare-allowance` label that are not `dispatched` | none needed |
| opening message | search (title and opening message) | yes, `body` | none needed |
| latest message text | line 2 | no: the item has `comment_count` and `last_comment_at` but not the text | first line of `body`; once the thread is loaded, the latest comment |
| time | top right | yes, `created_at`; the label ("N min") is computed on the client from the clock. `last_comment_at` is carried too, for a latest-activity age (an open point in the spec) | none needed |
| box name | meta line | yes, `device_name` | omit the chip |
| comment count | meta line | yes, `comment_count` | omit |
| mission name | meta line, after the comment count | partly: `mission_id` and `mission_num` are carried, the name comes from the missions routes | show the mission number, or omit |
| row button label | row button | yes, `actions[]` (up to four labels); notices carry `Seen`; approvals carry `Approve` and `Decline` | no button |
| recommended action | which option gets the accent tint and stronger outline in the opened question or decision | no. The prototype assumes the first action is the recommendation, with an explicit index for exceptions and none allowed | The first action is recommended by default. With no recommendation, unchosen options use the standard outline. Approve, Seen and chosen answers use the solid accent style. |
| box colour | box dot in the meta line | no: the item carries `device_name` only, and the reference images give each box its own dot colour | one of the seven `box.1` to `box.7` colours, picked from the box name: take the 32-bit FNV-1a hash of the name (offset basis 2166136261, prime 16777619, over the name's UTF-16 code units, unsigned), then the slot is (hash mod 10) mod 7, plus 1. So every app gives a box the same colour |
| agent display name | detail header, comment author | no: the item and its comments name the box, while the reference images show the agent's name ("Agent A") | the box name |
| resolution | closed rows, after "Closed" | yes, `resolution`; the fixtures carry it on every closed item | "Closed" only |

## For you item detail

The detail has its own spec later. These fields already show in the reference images, so the server work can start now.

| field shown | where | carried today | fallback |
|---|---|---|---|
| owner | OWNER field | no: the item names the conversation that owns it (`convo_id`) but not a display form of it | the owning conversation's title, looked up from the conversation list |
| sessions | SESSIONS field | no: the conversations that worked on the item are not listed on it | the owning conversation only |

## Open small tweaks

- **Recommended action.** A field naming the recommended option (an index into `actions`, or none), or an agreed convention that the first action is the recommendation. Signed off when seen.
- **Alert edge.** How an item raised from an alerts channel is marked and reached from For you. Not yet specified; this line holds its place.

## Chat and Chats list

| field shown | where | carried today | fallback |
|---|---|---|---|
| grouped step summary and status | steps card | partly: durable tool output and live tool streams identify tool events; grouped summary is a client derivation | show individual events; unknown status stays unknown |
| helper count, running status and unread sum | chat row | partly: child linkage is carried as `parent_convo_id` in snapshot and conversation metadata; session state is carried. Child unread increments are explicitly suppressed server-side | derive helper count and running state from accessible children; badge is parent unread plus only actual child counts when supplied, never infer unread from activity |
| answered reply association | reply card and item detail | yes: item and comment carry actions, chosen_action, state/resolution and reply_to; links identify item number | refresh item by id; hide actions on answered comment or closed item |

## Usage and Projects

| field shown | where | carried today | fallback |
|---|---|---|---|
| per-model token categories and API-price estimate | usage | weekly allowance history is carried by the usage history route; the documented shape does not report token totals by model/account/machine/time or input/output/cache type. Need those buckets and an effective price schedule | expose missing history and omit unpriced estimate |
| project cover and recent movement | directory | partly: project listing includes last_activity_at, needs_you and open_items. Timeline project detail carries media, but the directory listing does not expose a cover in its documented shape | neutral glyph until media is fetched; omit missing activity |

## Media and settings

| field shown | where | carried today | fallback |
|---|---|---|---|
| mime type, byte size, dimensions, duration and item attachment membership | chat media and item lightbox | attachments supply media identity; whole-file media route; preview conversion and thumbnails require server support | size badge when too costly, lazy preview where supported; never mix item attachments with the enclosing chat |
| pinned chat successor preference | New chats settings | preference must persist per user | off by default; no successor suggestion until enabled |
