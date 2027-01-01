"""Orion: fictional local decision fixture. No network, account or submission API."""
from datetime import datetime, timezone

def decide(scope, job, prior, count, now):
    """Return a decision only. An approved provider operation is separate."""
    if type(scope) is not dict or type(job) is not dict:
        return "hold_invalid"
    if (scope.get("schema") != 1 or type(scope.get("schema")) is not int or
        scope.get("mode") != "fictional_local_test" or
        type(count) is not int or count < 0 or
        type(scope.get("max_submissions")) is not int or scope["max_submissions"] < 1 or
        type(scope.get("minimum_salary")) is not int or
        type(scope.get("allow_routine_submission")) is not bool or
        type(scope.get("allow_candidate_registration")) is not bool):
        return "hold_invalid"
    for key in ("roles", "approved_site_ids"):
        values = scope.get(key)
        if type(values) is not list or not values or any(type(v) is not str or not v for v in values):
            return "hold_invalid"
    if type(prior) is not str or prior not in ("new", "prepared", "submitted", "confirmed", "in_flight", "unknown"):
        return "hold_invalid"
    if not isinstance(now, datetime) or now.tzinfo is None:
        return "hold_invalid"
    try:
        end = datetime.fromisoformat(scope["expiration_utc"].replace("Z", "+00:00"))
        if end.tzinfo is None:
            return "hold_invalid"
    except (KeyError, TypeError, ValueError, AttributeError):
        return "hold_invalid"
    if now.astimezone(timezone.utc) >= end or count >= scope["max_submissions"]:
        return "stop_limit"
    if type(job.get("requisition_id")) is not str or not job["requisition_id"] or job.get("site_id") not in scope["approved_site_ids"]:
        return "hold_scope"
    if prior in ("submitted", "confirmed"):
        return "skip_duplicate"
    if prior in ("in_flight", "unknown"):
        return "check_original_attempt"
    if job.get("role") not in scope["roles"] or type(job.get("salary")) is not int or job["salary"] < scope["minimum_salary"]:
        return "hold_fit"
    if job.get("profile_fields_verified") is not True or job.get("provider_rules_checked") is not True:
        return "hold_missing_evidence"
    if type(job.get("needs_registration", False)) is not bool:
        return "hold_invalid"
    if job.get("needs_registration") is True and scope["allow_candidate_registration"] is not True:
        return "hold_registration"
    if job.get("requires_user_confirmation") is not False:
        return "hold_confirmation"
    if scope["allow_routine_submission"] is not True:
        return "prepare_only"
    return "eligible_for_supported_operation_review"
