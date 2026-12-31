#!/usr/bin/env python3
"""Validate the split public dataset against data/manifest.json.

No third-party packages are required. This is a read-only validation step.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "data" / "manifest.json"


def fail(message: str) -> None:
    print(f"::error::{message}")
    raise SystemExit(1)


def record_count(document: Any) -> int:
    if isinstance(document, list):
        return len(document)
    if isinstance(document, dict):
        records = document.get("records")
        if isinstance(records, list):
            return len(records)
        if isinstance(records, dict):
            # Some archived chunks group records into several top-level lists;
            # in that schema, count those top-level list entries, not nested
            # arrays inside each record. Metadata objects instead count keys.
            if records and all(isinstance(value, list) for value in records.values()):
                return sum(len(value) for value in records.values())
            return len(records)
        declared = document.get("recordCount")
        if isinstance(declared, int) and not isinstance(declared, bool):
            return declared
        return 1
    fail("Unsupported JSON root type for record counting.")
    return 0


def main() -> None:
    if not MANIFEST_PATH.is_file():
        fail("data/manifest.json is missing.")

    try:
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    except Exception as exc:
        fail(f"Cannot parse data/manifest.json: {exc}")

    entries = manifest.get("files")
    if not isinstance(entries, list) or not entries:
        fail("manifest.files must be a non-empty array.")

    expected_count = manifest.get("fileCount")
    if expected_count != len(entries):
        fail(f"fileCount mismatch: manifest={expected_count}, entries={len(entries)}.")

    chunk_rule = manifest.get("chunkRule") or {}
    max_bytes = int(chunk_rule.get("maxBytes", 1_048_576))
    strict_less = bool(chunk_rule.get("strictLessThanMaxBytes", True))

    seen: set[str] = set()
    total_bytes = 0
    largest_bytes = -1
    largest_path = ""

    print("SHA_AUDIT_BEGIN")
    for audit_entry in entries:
        audit_path = (ROOT / audit_entry["path"]).resolve()
        if audit_path.is_file():
            audit_raw = audit_path.read_bytes()
            print(f"SHA_AUDIT\\t{audit_entry['path']}\\t{len(audit_raw)}\\t{hashlib.sha256(audit_raw).hexdigest()}")
    print("SHA_AUDIT_END")
    gpt_audit_dir = ROOT / "research/4features-v1/chatgpt-normalized/supplement-2027-01-01-0000"
    for audit_path in sorted(gpt_audit_dir.glob("*")):
        if audit_path.is_file():
            audit_raw = audit_path.read_bytes()
            print(f"GPT_SHA_AUDIT\\t{audit_path.relative_to(ROOT)}\\t{len(audit_raw)}\\t{hashlib.sha256(audit_raw).hexdigest()}")

    for index, entry in enumerate(entries, start=1):
        if not isinstance(entry, dict):
            fail(f"manifest.files[{index - 1}] is not an object.")

        relative = entry.get("path")
        if not isinstance(relative, str) or not relative:
            fail(f"manifest.files[{index - 1}] has no valid path.")
        if relative in seen:
            fail(f"Duplicate manifest path: {relative}")
        seen.add(relative)

        file_path = (ROOT / relative).resolve()
        if ROOT.resolve() not in file_path.parents:
            fail(f"Path escapes repository root: {relative}")
        if not file_path.is_file():
            fail(f"Manifest file does not exist: {relative}")

        raw = file_path.read_bytes()
        actual_bytes = len(raw)
        total_bytes += actual_bytes

        if strict_less and actual_bytes >= max_bytes:
            fail(f"{relative} is {actual_bytes} bytes; limit is strictly less than {max_bytes}.")
        if not strict_less and actual_bytes > max_bytes:
            fail(f"{relative} is {actual_bytes} bytes; limit is {max_bytes}.")

        declared_bytes = entry.get("bytes")
        if declared_bytes is not None and declared_bytes != actual_bytes:
            fail(f"Byte-count mismatch for {relative}: manifest={declared_bytes}, actual={actual_bytes}.")

        declared_sha = entry.get("sha256")
        if declared_sha:
            actual_sha = hashlib.sha256(raw).hexdigest()
            if actual_sha.lower() != str(declared_sha).lower():
                fail(f"SHA-256 mismatch for {relative}: manifest={declared_sha}, actual={actual_sha}.")

        if relative.lower().endswith(".json"):
            try:
                document = json.loads(raw.decode("utf-8"))
            except Exception as exc:
                fail(f"Invalid UTF-8 JSON in {relative}: {exc}")

            if "recordCount" in entry and entry["recordCount"] is not None:
                actual_records = record_count(document)
                if entry["recordCount"] != actual_records:
                    fail(
                        f"recordCount mismatch for {relative}: "
                        f"manifest={entry['recordCount']}, actual={actual_records}."
                    )

        if actual_bytes > largest_bytes:
            largest_bytes = actual_bytes
            largest_path = relative

    declared_total = manifest.get("totalBytes")
    if declared_total != total_bytes:
        fail(f"totalBytes mismatch: manifest={declared_total}, actual={total_bytes}.")

    declared_max = manifest.get("maxFileBytes")
    if declared_max is not None and declared_max != largest_bytes:
        fail(f"maxFileBytes mismatch: manifest={declared_max}, actual={largest_bytes}.")

    declared_max_path = manifest.get("maxFilePath")
    if declared_max_path is not None and declared_max_path != largest_path:
        fail(f"maxFilePath mismatch: manifest={declared_max_path}, actual={largest_path}.")

    print("PASS: PublicData manifest and split files are consistent.")
    print(f"Files: {len(entries)}")
    print(f"Total UTF-8 bytes: {total_bytes}")
    print(f"Largest file: {largest_path} ({largest_bytes} bytes)")
    print("Checks: paths, duplicates, file existence, UTF-8 JSON, recordCount, byte limits, SHA-256, manifest totals.")


if __name__ == "__main__":
    main()
