"""Fictional memory first decision helper. No retrieval, submission or authorization.
OpenAI assistant in Astra source role; exact served model unavailable.
"""
VALID_SOURCES = frozenset({"confirmed_statement", "verified_private_record", "authorized_original"})
STATES = frozenset({"verified", "pending", "stale", "conflicted", "superseded"})
LOOKUPS = frozenset({"not_checked", "complete", "unavailable"})
RECORD_KEYS = {"source", "state", "scope", "current", "value_ref", "evidence_ref"}
INPUT_KEYS = {"field_id", "scope", "required", "confirmation_required", "lookup", "records"}

def opaque(value):
    return type(value) is str and 0 < len(value) <= 128 and all(
        ch.isascii() and (ch.isalnum() or ch in "_.:") for ch in value)

def decide(case):
    """Return a decision label only; never return or expose a field value."""
    if (type(case) is not dict or set(case) != INPUT_KEYS
            or not opaque(case["field_id"]) or not opaque(case["scope"])
            or type(case["required"]) is not bool or type(case["confirmation_required"]) is not bool
            or type(case["lookup"]) is not str or case["lookup"] not in LOOKUPS
            or type(case["records"]) is not list or len(case["records"]) > 32):
        return "hold_invalid_input"
    for row in case["records"]:
        if (type(row) is not dict or set(row) != RECORD_KEYS
                or type(row["source"]) is not str or row["source"] not in VALID_SOURCES | {"memory_hint"}
                or type(row["state"]) is not str or row["state"] not in STATES
                or not opaque(row["scope"]) or type(row["current"]) is not bool
                or (row["value_ref"] is not None and not opaque(row["value_ref"]))
                or (row["evidence_ref"] is not None and not opaque(row["evidence_ref"]))):
            return "hold_invalid_input"
    if case["lookup"] == "not_checked":
        return "lookup_needed"
    relevant = [row for row in case["records"] if row["scope"] == case["scope"] and row["state"] != "superseded"]
    verified = [row for row in relevant if row["state"] == "verified" and row["current"]
                and row["source"] in VALID_SOURCES and row["value_ref"] is not None and row["evidence_ref"] is not None]
    conflict = (any(row["state"] == "conflicted" for row in relevant)
                or len({row["value_ref"] for row in verified}) > 1)
    if conflict:
        return "ask_conflict" if case["required"] else "omit_optional"
    if verified:
        if case["confirmation_required"]:
            return "confirm_action"
        return "use_verified"
    if not case["required"]:
        return "omit_optional"
    if case["lookup"] == "unavailable":
        return "ask_source_access"
    return "ask_missing"
