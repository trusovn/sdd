#!/usr/bin/env python3
"""Validate the CLI envelope and, for a judge, its existing judgment contract."""
import json
from pathlib import Path
import re
import sys


def validate_response(path, rubric=None):
    envelope = json.loads(Path(path).read_text())
    if isinstance(envelope, list):
        if not envelope:
            raise ValueError("empty CLI message array")
        envelope = envelope[-1]
    if not isinstance(envelope, dict):
        raise ValueError("CLI result must be an object or the last array message")
    if envelope.get("is_error", False) is not False:
        raise ValueError("CLI reports is_error")
    result = envelope.get("result")
    if not isinstance(result, str) or not result.strip():
        raise ValueError("CLI result must be a nonempty string")
    if rubric is None:
        return result

    judgment = json.loads(result)
    if not isinstance(judgment, dict) or judgment.get("verdict") not in ("PASS", "FAIL"):
        raise ValueError("judgment verdict must be PASS or FAIL")
    checks = judgment.get("checks")
    items = re.findall(r"^\d+\.\s", Path(rubric).read_text(), re.MULTILINE)
    if not items:
        raise ValueError("rubric has no numbered items")
    if not isinstance(checks, list) or len(checks) != len(items):
        raise ValueError("judgment must have one check per numbered rubric item")
    for check in checks:
        if not isinstance(check, dict) or type(check.get("pass")) is not bool:
            raise ValueError("each check must have a boolean pass")
        for field in ("name", "note"):
            if not isinstance(check.get(field), str) or not check[field].strip():
                raise ValueError("each check must have a nonempty " + field)
    expected = "PASS" if all(check["pass"] for check in checks) else "FAIL"
    if judgment["verdict"] != expected:
        raise ValueError("verdict contradicts check dispositions")
    return judgment["verdict"]


if __name__ == "__main__":
    try:
        print(validate_response(*sys.argv[1:]))
    except (ValueError, OSError) as error:
        print("response validation failed: " + str(error), file=sys.stderr)
        sys.exit(1)
