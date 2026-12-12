def run(choice):
    if choice not in ("reviewer", "approver"): raise ValueError("Unknown scenario")
    permissions = {"reviewer": {"view"}, "approver": {"view", "approve"}}
    allowed = "approve" in permissions[choice]
    trace = ["Transfer requested for a fictional account", "Policy checked for " + choice]
    trace.append("Human approval recorded" if allowed else "Approval denied: insufficient permission")
    return {"role": choice, "status": "approved for simulation" if allowed else "awaiting authorized approval", "trace": trace, "real_money_moved": False}
