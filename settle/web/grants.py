"""Role grants for the production back office, as provisioned for R17.

A role holds its own permissions plus those of every role it inherits.
"""

ROLE_PERMISSIONS = {
    "accounting_ops": {"settlement.read", "holds.read"},
    "finance_lead": {"forecast.read"},
    "support_agent": {"orders.read", "notes.read"},
    "support_lead": {"notes.write"},
    "general_staff": {"directory.read"},
    "demo_facilitators": {"demo.read"},
}

INHERITS = {
    "finance_lead": ("accounting_ops",),
    "support_lead": ("support_agent",),
}

ALL_ROLES = tuple(sorted(ROLE_PERMISSIONS))
