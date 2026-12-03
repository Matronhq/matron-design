# Protocol needs

What a screen shows, whether the journal protocol carries it today, and the fallback when it does not. "Carried" is read from the item shape in the journal's protocol document; confirm against the build you target.

## For you

| field shown | where | carried today | fallback |
|---|---|---|---|
| item number | meta line, number with a leading hash | yes, `num` | none needed |
| kind | glyph | yes, `kind` (question, task, decision, notice); approvals are questions with `consent` set | treat `consent` as approval |
| title | row title | yes, `title` | none needed |
| needs-you membership | Needs you tab, header count | yes, open items with `awaiting` set to the user | none needed |
| done membership | Done tab | yes, the Done view of the items list | none needed |
| spare membership | Spare allowance tab | yes, open tasks with the `spare-allowance` label that are not `dispatched` | none needed |
| opening message | search (title and opening message) | yes, `body` | none needed |
| latest message text | line 2 | no: the item has `comment_count` and `last_comment_at` but not the text | first line of `body`; once the thread is loaded, the latest comment |
| time | top right | yes, `updated_at` and `last_comment_at`; the label ("N min") is computed on the client from the fixture clock | none needed |
| box name | meta line | yes, `device_name` | omit the chip |
| comment count | meta line | yes, `comment_count` | omit |
| mission name | meta line on wide lists | partly: `mission_id` and `mission_num` are carried, the name comes from the missions routes | show the mission number, or omit |
| row button label | row button | yes, `actions[]` (up to four labels); notices carry `Seen`; approvals carry `Approve` and `Decline` | no button |
| recommended action | which option is filled | no. The prototype assumes the first action is the recommendation, with an explicit index for exceptions and none allowed | convention: first action is recommended; else an outline on the first |
| resolution | closed rows, after "Closed" | yes, `resolution`; the fixtures carry it on every closed item | "Closed" only |

## Open small tweaks

- **Recommended action.** A field naming the recommended option (an index into `actions`, or none), or an agreed convention that the first action is the recommendation. Signed off when seen.
- **Alert edge.** How an item raised from an alerts channel is marked and reached from For you. Not yet specified; this line holds its place.
