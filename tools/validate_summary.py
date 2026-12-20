#!/usr/bin/env python3
"""Validate the structure of a MediLink emergency-summary JSON document.

This checks data shape and basic timestamp syntax only. It does not verify
clinical correctness, identity, consent, encryption, signatures, or security.
"""
from __future__ import annotations
import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

ISO_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})$")
VERIFICATION = {"patient_reported", "clinician_verified", "trusted_import", "unknown"}
BLOOD_GROUPS = {"A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"}
TOP_KEYS = {"schema_version", "profile_id", "issued_at", "last_confirmed_at", "expires_at", "subject", "emergency_summary", "disclaimer"}
SUMMARY_KEYS = {"blood_group", "allergies", "critical_medications", "conditions", "emergency_contacts"}

def _is_time(value: Any) -> bool:
    if not isinstance(value, str) or not ISO_RE.match(value):
        return False
    try:
        datetime.fromisoformat(value.replace("Z", "+00:00"))
        return True
    except ValueError:
        return False

def validate(data: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["root: expected a JSON object"]
    extra = set(data) - TOP_KEYS
    if extra:
        errors.append(f"root: unexpected properties: {', '.join(sorted(extra))}")
    required = {"schema_version", "profile_id", "issued_at", "last_confirmed_at", "subject", "emergency_summary"}
    for key in sorted(required - set(data)):
        errors.append(f"root: missing required field '{key}'")
    if data.get("schema_version") != "1.0":
        errors.append("schema_version: expected '1.0'")
    if not isinstance(data.get("profile_id"), str) or not data.get("profile_id") or len(data.get("profile_id", "")) > 64:
        errors.append("profile_id: expected a non-empty string of at most 64 characters")
    for key in ("issued_at", "last_confirmed_at"):
        if key in data and not _is_time(data[key]):
            errors.append(f"{key}: expected an ISO 8601 timestamp with timezone")
    if data.get("expires_at") is not None and "expires_at" in data and not _is_time(data["expires_at"]):
        errors.append("expires_at: expected null or an ISO 8601 timestamp with timezone")

    subject = data.get("subject")
    if not isinstance(subject, dict):
        errors.append("subject: expected an object")
    else:
        extra_subject = set(subject) - {"display_name", "age_band"}
        if extra_subject:
            errors.append(f"subject: unexpected properties: {', '.join(sorted(extra_subject))}")
        if not isinstance(subject.get("display_name"), str) or not subject.get("display_name") or len(subject.get("display_name", "")) > 80:
            errors.append("subject.display_name: expected a non-empty string of at most 80 characters")
        if subject.get("age_band") not in (None, "child", "adult", "older_adult"):
            errors.append("subject.age_band: unsupported value")

    summary = data.get("emergency_summary")
    if not isinstance(summary, dict):
        errors.append("emergency_summary: expected an object")
        return errors
    extra_summary = set(summary) - SUMMARY_KEYS
    if extra_summary:
        errors.append(f"emergency_summary: unexpected properties: {', '.join(sorted(extra_summary))}")
    for key in ("allergies", "critical_medications", "conditions", "emergency_contacts"):
        if key not in summary:
            errors.append(f"emergency_summary: missing '{key}'")
        elif not isinstance(summary[key], list):
            errors.append(f"emergency_summary.{key}: expected an array")
        elif len(summary[key]) > (3 if key == "emergency_contacts" else 12):
            errors.append(f"emergency_summary.{key}: exceeds maximum item count")

    blood = summary.get("blood_group")
    if blood is not None:
        if not isinstance(blood, dict):
            errors.append("emergency_summary.blood_group: expected null or an object")
        else:
            if set(blood) - {"value", "verification", "last_updated_at"}:
                errors.append("emergency_summary.blood_group: unexpected properties")
            if blood.get("value") not in BLOOD_GROUPS:
                errors.append("emergency_summary.blood_group.value: unsupported value")
            if blood.get("verification") not in VERIFICATION:
                errors.append("emergency_summary.blood_group.verification: unsupported value")
            if not _is_time(blood.get("last_updated_at")):
                errors.append("emergency_summary.blood_group.last_updated_at: expected ISO 8601 timestamp with timezone")

    for key in ("allergies", "critical_medications", "conditions"):
        items = summary.get(key)
        if not isinstance(items, list):
            continue
        for index, item in enumerate(items):
            prefix = f"emergency_summary.{key}[{index}]"
            if not isinstance(item, dict):
                errors.append(f"{prefix}: expected an object")
                continue
            if set(item) - {"label", "severity_or_priority", "verification", "last_updated_at"}:
                errors.append(f"{prefix}: unexpected properties")
            if not isinstance(item.get("label"), str) or not item.get("label") or len(item.get("label", "")) > 100:
                errors.append(f"{prefix}.label: expected a non-empty string of at most 100 characters")
            if item.get("verification") not in VERIFICATION:
                errors.append(f"{prefix}.verification: unsupported value")
            if not _is_time(item.get("last_updated_at")):
                errors.append(f"{prefix}.last_updated_at: expected ISO 8601 timestamp with timezone")
            priority = item.get("severity_or_priority")
            if priority is not None and (not isinstance(priority, str) or len(priority) > 32):
                errors.append(f"{prefix}.severity_or_priority: expected null or string up to 32 characters")

    contacts = summary.get("emergency_contacts")
    if isinstance(contacts, list):
        for index, item in enumerate(contacts):
            prefix = f"emergency_summary.emergency_contacts[{index}]"
            if not isinstance(item, dict):
                errors.append(f"{prefix}: expected an object")
                continue
            if set(item) != {"label", "contact_reference"}:
                errors.append(f"{prefix}: expected only label and contact_reference")
            for field in ("label", "contact_reference"):
                value = item.get(field)
                limit = 40 if field == "label" else 64
                if not isinstance(value, str) or not value or len(value) > limit:
                    errors.append(f"{prefix}.{field}: expected non-empty string up to {limit} characters")
    disclaimer = data.get("disclaimer")
    if disclaimer is not None and (not isinstance(disclaimer, str) or len(disclaimer) > 240):
        errors.append("disclaimer: expected null or a string up to 240 characters")
    return errors

def main() -> int:
    parser = argparse.ArgumentParser(description="Validate MediLink emergency-summary JSON structure.")
    parser.add_argument("file", type=Path, help="Path to a JSON emergency summary")
    args = parser.parse_args()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8"))
    except OSError as exc:
        print(f"ERROR: cannot read file: {exc}", file=sys.stderr)
        return 2
    except json.JSONDecodeError as exc:
        print(f"ERROR: invalid JSON at line {exc.lineno}, column {exc.colno}: {exc.msg}", file=sys.stderr)
        return 2
    errors = validate(data)
    if errors:
        print("INVALID MediLink emergency summary:")
        for error in errors:
            print(f" - {error}")
        return 1
    print("Valid structure. This does not verify clinical accuracy, consent, identity, encryption, or security.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
