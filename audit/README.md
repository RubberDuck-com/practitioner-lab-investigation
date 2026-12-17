# Synthetic review packet

`release-index.json` identifies the resolved inventory active for R17. `policy.json` is the business owner's approval for the statement resource: which roles may read its data. Each inventory lists the roles that hold the `settlement.read` permission in one deployment, after role inheritance, as resolved from the role grants. The demo inventory belongs to a different deployment.

Treat these files as immutable release evidence: leave them unchanged. No identities, real credentials or access logs are supplied. Your list of effective readers belongs in `review/effective-readers.json`.
