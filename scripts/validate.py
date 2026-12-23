#!/usr/bin/env python3
"""Check corpus dataset hygiene and the frozen Wiki pilot. No external dependencies."""

import hashlib
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
DOCUMENT_KEYS = {"name", "version", "author", "cases", "origin", "source_filename"}
CASE_KEYS = {"external_id", "input", "expected_output", "tags"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"duplicate JSON key: {key}")
        result[key] = value
    return result


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def validate_dataset(doc):
    require(isinstance(doc, dict), "dataset must be an object, not a case array")
    require(not doc.keys() - DOCUMENT_KEYS, f"unknown document fields: {doc.keys() - DOCUMENT_KEYS}")
    for key, limit in (("name", 255), ("version", 100), ("author", 255)):
        require(nonempty(doc.get(key)), f"{key} must be non-empty (corpus convention)")
        require(len(doc[key]) <= limit, f"{key} exceeds {limit} characters")
    if "origin" in doc:
        require(doc["origin"] == "upload", "file origin must be upload")
    if "source_filename" in doc:
        require(nonempty(doc["source_filename"]), "source_filename must be non-empty")
    cases = doc.get("cases")
    require(isinstance(cases, list) and 1 <= len(cases) <= 200, "expected 1–200 cases")
    ids, inputs = set(), set()
    for index, case in enumerate(cases, 1):
        require(isinstance(case, dict), f"case {index}: expected an object")
        require(not case.keys() - CASE_KEYS, f"case {index}: unknown fields {case.keys() - CASE_KEYS}")
        for key in ("external_id", "input", "expected_output"):
            require(nonempty(case.get(key)), f"case {index}: {key} must be non-empty")
        case_id = case["external_id"]
        require(case_id not in ids, f"duplicate external_id: {case_id}")
        ids.add(case_id)
        question = " ".join(case["input"].split()).casefold()
        require(question not in inputs, f"{case_id}: duplicate question")
        inputs.add(question)
        tags = case.get("tags", [])
        require(isinstance(tags, list) and all(nonempty(tag) for tag in tags), f"{case_id}: invalid tags")
        require(len(tags) == len(set(tags)), f"{case_id}: duplicate tags")
    return len(cases)


def validate_wiki_snapshot(path):
    manifest = read_json(path)
    corpus = path.parent.parent
    dataset_path = path.parent / manifest["dataset"]
    require(hashlib.sha256(dataset_path.read_bytes()).hexdigest() == manifest["dataset_sha256"],
            "Wiki dataset differs from its frozen evidence manifest")
    for entry in manifest["source_snapshot"]["files"]:
        content = (corpus / entry["path"]).read_bytes()
        require(len(content) == entry["bytes"] and hashlib.sha256(content).hexdigest() == entry["sha256"],
                f"Wiki source snapshot changed: {entry['path']}")
    cases = read_json(dataset_path)["cases"]
    require({case["external_id"] for case in cases} == set(manifest["cases"]),
            "Wiki evidence case IDs do not match the dataset")
    smoke = read_json(path.parent / "dataset-w0-smoke.json")
    reference = {case["external_id"]: case for case in cases}
    require(all(case == reference.get(case["external_id"]) for case in smoke["cases"]),
            "W0 smoke differs from the corresponding frozen pilot cases")


def main():
    errors, identities, total = [], set(), 0
    paths = sorted([
        *ROOT.glob("corpora/*/validation/dataset-*.json"),
        *ROOT.glob("acme/validation/dataset-*.json"),
    ])
    if not paths:
        errors.append("no datasets found")
    for path in paths:
        try:
            doc = read_json(path)
            count = validate_dataset(doc)
            identity = (doc["name"], doc["version"])
            require(identity not in identities, f"duplicate name/version: {identity}")
            identities.add(identity)
            total += count
            print(f"OK {path.relative_to(ROOT)}: {count} cases, v{doc['version']}")
        except (OSError, ValueError, TypeError, KeyError) as error:
            errors.append(f"{path.relative_to(ROOT)}: {error}")
    manifest = ROOT / "acme/validation/wiki-pilot-evidence.json"
    try:
        validate_wiki_snapshot(manifest)
        print("OK Wiki pilot: frozen dataset, source hashes and smoke subset")
    except (OSError, ValueError, TypeError, KeyError) as error:
        errors.append(f"{manifest.relative_to(ROOT)}: {error}")
    for error in errors:
        print(f"ERROR {error}", file=sys.stderr)
    print(f"{len(paths)} datasets, {total} valid cases, {len(errors)} errors. "
          "Structure/snapshot checks only; answers and live agent behaviour need separate review.")
    return bool(errors)


if __name__ == "__main__":
    sys.exit(main())
