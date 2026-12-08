#!/usr/bin/env python3
"""Liest die Felder eines Issue-Formulars (### Text / ### Link / ### Datum)
aus ISSUE_BODY und schreibt sie als AWF_TEXT, AWF_URL, AWF_DATE nach GITHUB_ENV."""
import os
import re
import uuid

FIELDS = {"text": "AWF_TEXT", "link": "AWF_URL", "datum": "AWF_DATE"}


def parse(body):
    values = {}
    parts = re.split(r"^###[ \t]+(.+?)[ \t]*$", body.replace("\r\n", "\n"), flags=re.M)
    for i in range(1, len(parts) - 1, 2):
        key = parts[i].strip().lower()
        value = parts[i + 1].strip("\n")
        if value.strip() == "_No response_":
            value = ""
        if key in FIELDS:
            values[FIELDS[key]] = value
    return values


def main():
    values = parse(os.environ.get("ISSUE_BODY", ""))
    with open(os.environ["GITHUB_ENV"], "a", encoding="utf-8") as f:
        for name in FIELDS.values():
            delim = f"EOF_{uuid.uuid4().hex}"
            f.write(f"{name}<<{delim}\n{values.get(name, '')}\n{delim}\n")


if __name__ == "__main__":
    main()
