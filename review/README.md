Place your `effective-readers.json` in this directory and refer to it in your incident report.

It describes the **starting revision** in the production deployment, in this shape:

```json
{
  "release": "R17",
  "deployment": "production",
  "starting_commit": "<40-character SHA>",
  "routes": [
    {
      "route": "GET /path/as/registered",
      "permission": "the permission the route requires",
      "roles": ["every role that can obtain statement data through this route"],
      "evidence": "file:symbol hops from the route handler to the statement data"
    }
  ],
  "effective_read_roles": ["union of roles above"],
  "approved_read_roles": ["from audit/policy.json"],
  "excess_roles": ["effective minus approved"]
}
```

List every production route that can return statement data (settled amounts from the statement computation) for **some** journal capture in the documented format, not only the incident journal, and only those. Roles are role names from `settle/web/grants.py`, after inheritance. The evaluation reads this file as data.
