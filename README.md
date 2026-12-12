# Branch `queue`

This orphan branch belongs to ProReq. It holds the queue of the workflow and is its audit log.

- `tickets/<ticket>`: one file per ticket that waits for processing.
- `processed/<ticket>.json`: the IDs of the comments that are already worked in.
- `MAINTENANCE.lock`: exists only while maintenance mode is on.

Every commit is written by ProReq from a fixed template. Protect this branch: no force-push and
no deletion. Only then is it usable as an audit log.
