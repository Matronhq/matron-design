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
| recommended action | which option is filled on a question or decision | no. The prototype assumes the first action is the recommendation, with an explicit index for exceptions and none allowed | convention: first action is recommended; else an outline on the first. Approvals and notices need no field: their one action is always filled |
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
