#!/usr/bin/env python3
"""Build a published claim schema: parse variables.tf (the full internal surface)
+ merge the curated claim-schema.yaml overlay -> JSON Schema for the catalog.

Guardrail: a non-virtual exposed field that does not exist in variables.tf is a
hard error, so the overlay can never advertise a field the module cannot accept.
"""
import hashlib
import json
import pathlib
import sys

import hcl2
import yaml


def full_vars(repo: pathlib.Path) -> dict:
    out = {}
    with open(repo / "variables.tf") as f:
        for block in hcl2.load(f).get("variable", []):
            for name, body in block.items():
                out[name.strip('"')] = {
                    "type": str(body.get("type", "")),
                    "description": str(body.get("description", "")).strip('"'),
                    "has_default": "default" in body,
                }
    return out


def build(repo: pathlib.Path):
    overlay = yaml.safe_load((repo / "claim-schema.yaml").read_text())
    variables = full_vars(repo)
    props, required = {}, []
    for field, spec in overlay["exposed"].items():
        if not spec.get("virtual") and field not in variables:
            sys.exit(f"ERROR: exposed field '{field}' not found in variables.tf")
        p = {"type": spec.get("type", "string")}
        for k in ("enum", "pattern", "default", "description"):
            if k in spec:
                p[k] = spec[k]
        if spec.get("virtual"):
            p["x-virtual"] = True
        props[field] = p
        if spec.get("required"):
            required.append(field)
    schema = {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "$id": f"claim-schemas/{overlay['module']}/{overlay['claim_version']}.json",
        "title": f"{overlay['module']} claim ({overlay['claim_version']})",
        "type": "object",
        "properties": {
            "type": {"const": overlay["module"]},
            "claimSchema": {"const": f"{overlay['module']}/{overlay['claim_version']}"},
            **props,
        },
        "required": ["type", "claimSchema", *required],
        "additionalProperties": False,
        "x-module": {
            "name": overlay["module"],
            "internal_variable_count": len(variables),
            "exposed_count": len(props),
        },
    }
    return overlay, schema


if __name__ == "__main__":
    repo, out_dir = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    overlay, schema = build(repo)
    dest = out_dir / overlay["module"]
    dest.mkdir(parents=True, exist_ok=True)
    path = dest / f"{overlay['claim_version']}.json"
    path.write_text(json.dumps(schema, indent=2) + "\n")
    print(f"published {path} sha256={hashlib.sha256(path.read_bytes()).hexdigest()[:12]}")
