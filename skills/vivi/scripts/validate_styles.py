#!/usr/bin/env python3
"""Validate vivi's style registry and JSON profiles using Python 3's standard library."""
import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def string_list(value):
    return isinstance(value, list) and all(nonempty(item) for item in value)


def read_json(path):
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def key(value):
    return unicodedata.normalize("NFKC", value).strip().casefold()


def validate(root):
    styles = (root / "styles").resolve()
    index = read_json(styles / "index.json")
    require(isinstance(index, dict) and type(index.get("schema_version")) is int
            and index["schema_version"] == 1, "Unsupported index schema_version")
    entries = index.get("profiles")
    require(isinstance(entries, list), "profiles must be an array")
    ids, labels = set(), {}
    active = 0
    for entry in entries:
        require(isinstance(entry, dict), "Each registry entry must be an object")
        ident = entry.get("id")
        require(isinstance(ident, str) and re.fullmatch(r"[a-z][a-z0-9-]{0,63}", ident),
                "Invalid style id")
        require(ident not in ids, "Duplicate style id: " + ident)
        ids.add(ident)
        filename = entry.get("path")
        require(isinstance(filename, str) and re.fullmatch(r"[a-z][a-z0-9-]*\.json", filename)
                and filename != "profile-template.json", "Invalid profile path: " + str(filename))
        path = styles / filename
        require(path.resolve().parent == styles and path.is_file(), "Missing or unsafe profile: " + filename)
        profile = read_json(path)
        require(isinstance(profile, dict), "Profile must be an object: " + ident)
        for field in ("id", "name", "aliases", "version", "status"):
            require(field in entry and profile.get(field) == entry[field],
                    "Registry/profile mismatch: " + ident + "." + field)
        require(type(profile.get("schema_version")) is int and profile["schema_version"] == 1,
                "Unsupported profile schema: " + ident)
        require(nonempty(profile.get("name")) and string_list(profile.get("aliases")),
                "Invalid name/aliases: " + ident)
        require(profile.get("language") == "zh-CN", "language must be zh-CN: " + ident)
        require(profile.get("status") in ("draft", "active", "retired"), "Invalid status: " + ident)
        require(isinstance(profile.get("version"), str)
                and re.fullmatch(r"\d+\.\d+\.\d+", profile["version"]), "Invalid version: " + ident)
        require(string_list(profile.get("applicable_genres")) and profile["applicable_genres"],
                "Missing applicable_genres: " + ident)
        require(profile.get("default_intensity") in ("light", "moderate", "strong"),
                "Invalid default_intensity: " + ident)
        guidance = profile.get("intensity_guidance")
        require(isinstance(guidance, dict) and all(nonempty(guidance.get(level))
                for level in ("light", "moderate", "strong")), "Missing intensity guidance: " + ident)
        rules = profile.get("rules")
        require(isinstance(rules, list) and rules, "Missing rules: " + ident)
        for rule in rules:
            require(isinstance(rule, dict) and all(nonempty(rule.get(field))
                    for field in ("dimension", "instruction", "reason"))
                    and string_list(rule.get("exceptions")), "Invalid rule: " + ident)
        examples = profile.get("examples")
        require(isinstance(examples, list) and examples, "Missing examples: " + ident)
        for example in examples:
            require(isinstance(example, dict) and all(nonempty(example.get(field))
                    for field in ("before", "after", "why")), "Invalid example: " + ident)
        sources = profile.get("sources")
        require(isinstance(sources, list) and sources, "Missing sources: " + ident)
        for source in sources:
            require(isinstance(source, dict) and nonempty(source.get("type"))
                    and nonempty(source.get("reference"))
                    and source.get("evidence_status") in ("provisional", "inferred", "confirmed"),
                    "Invalid source/evidence status: " + ident)
        require(isinstance(profile.get("notes"), str), "notes must be text: " + ident)
        if profile["status"] == "active":
            active += 1
            for label in [ident, profile["name"], *profile["aliases"]]:
                normalized = key(label)
                require(normalized not in labels or labels[normalized] == ident,
                        "Ambiguous active name/alias: " + label)
                labels[normalized] = ident
    return len(entries), active


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill_root", nargs="?", type=Path,
                        default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    try:
        total, active = validate(args.skill_root)
    except (OSError, ValueError, TypeError, KeyError) as exc:
        print("Style validation failed: " + str(exc), file=sys.stderr)
        return 1
    print(f"Style validation passed: {total} profiles, {active} active")
    return 0


if __name__ == "__main__":
    sys.exit(main())
