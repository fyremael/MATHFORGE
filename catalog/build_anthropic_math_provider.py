#!/usr/bin/env python3
"""Deterministic source-metadata adapter; neither elaboration nor proof replay."""
from __future__ import annotations
import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path
try:
    from .build_semantic_catalog import ROOT, canonical_line, normalized_text, sha256_file, write_json, write_shards, CatalogError, EXCLUDED_INFERENCES
except ImportError:
    from build_semantic_catalog import ROOT, canonical_line, normalized_text, sha256_file, write_json, write_shards, CatalogError, EXCLUDED_INFERENCES

PROVIDER = "ANT-MATH-2026"
SNAPSHOT = "ANT-MATH-6BB031D7"
REVISION = "6bb031d7ecd6f25331359cd20e5d4333f389da9b"
TREE = "2855a2c756dd3a374c3056cd2355fe550c1045d7"
LOCK = ROOT / "sources/ANT26/SOURCE_LOCK.json"
OBJECTS = LOCK.with_name("SOURCE_OBJECTS.jsonl")
LOCK_SHA = "57f8630cf6cccea4780ab4a4f2561955f7484f5fa0f4e2badfaea34d23dcec4a"
CLAIM = "Source-locked comparator-target metadata, not an elaborated theorem type or proof. No semantic equivalence, novelty, Programme authority, result, Claim Ledger mutation or certification is established."

def entries(data):
    if data["commit"] != REVISION or data["tree"] != TREE:
        raise CatalogError("Anthropic source revision drift")
    seen=set()
    for project in sorted(data["projects"],key=lambda p:p["project"]):
        for c in sorted(project["comparators"],key=lambda c:c["path"]):
            cfg=c["config"]
            for name in sorted(cfg["theorem_names"]):
                identity = {"project":project["project"],"configuration":c["path"],"configuration_sha256":c["sha256"],"declaration":name}
                raw=canonical_line(identity).rstrip(b"\n")
                key=hashlib.sha256(raw).hexdigest()
                if key in seen:
                    raise CatalogError("duplicate comparator-target identity")
                seen.add(key)
                loc="sources/ANT26/SOURCE_LOCK.json#"+c["path"]+":"+name
                yield {"schema_version":"2.0.0","catalog_id":"GCL-CAT-ANT-"+key.upper(),"provider_id":PROVIDER,"snapshot_id":SNAPSHOT,
                    "source":{"locator":loc,"url":"https://github.com/anthropics/formal-math/blob/"+REVISION+"/"+c["path"],"raw_sha256":key},
                    "statement_kind":"other","representations":{"original":name,"normalized":normalized_text(name),"normalization_method":"verbatim configured declaration-name metadata; not Lean elaboration"},
                    "formal_language":{"language":"Lean 4","toolchain":project["toolchain"],"declaration_name":name,"source_path":project["project"]+"/"+cfg["challenge_module"].replace(".","/")+".lean"},
                    "classification":{"msc2020_primary":None,"mapping_method":"source project and comparator only; no inferred MSC","facets":["project:"+project["project"],"configuration:"+c["path"]]},
                    "status_assertions":[],"proof_annotations":[{"issuer":"anthropics/formal-math","value":project["provider_status"],"source_locator":loc,"authority":"source_attributed"}],
                    "licensing":{"license":"Apache-2.0 root; project NOTICE retained; metadata only","redistribution_class":"metadata_only"},
                    "assurance":{"tier":"SOURCE_LOCKED","evidence":["source:anthropics/formal-math@"+REVISION,"sources/ANT26/SOURCE_LOCK.json","sources/ANT26/SOURCE_OBJECTS.jsonl"]},
                    "relation_ids":[],"unresolved_ambiguities":["Configured target name is not its elaborated statement.","Manuscript correspondence and independent replay remain unestablished."],
                    "excluded_inferences":EXCLUDED_INFERENCES,"claim_boundary":CLAIM}

def build():
    if sha256_file(LOCK)!=LOCK_SHA:
        raise CatalogError("protected source-lock digest drift")
    data=json.loads(LOCK.read_text())
    if sha256_file(OBJECTS)!=data["inventory_sha256"]:
        raise CatalogError("source inventory digest drift")
    rows=list(entries(data))
    if len(rows)!=555 or len(data["projects"])!=6:
        raise CatalogError("pinned target population drift")
    shards,n=write_shards("anthropic-math",rows)
    manifest={"schema_version":"2.0.0","snapshot_id":SNAPSHOT,"provider_id":PROVIDER,"revision":REVISION,"admitted_at":"2026-12-07T12:37:01Z",
        "admission_basis":{"revision_kind":"exact_commit","benchmark_tag":None,"tag_exception_reason":"Immutable public Git revision, not a benchmark release."},
        "source_objects":[{"locator":p.relative_to(ROOT).as_posix(),"sha256":sha256_file(p)} for p in [LOCK,OBJECTS]],
        "inventory_count":n,"catalog_shards":shards,"replay":{"adapter":"catalog/build_anthropic_math_provider.py","adapter_version":"1.0.0","command":"python catalog/build_anthropic_math_provider.py build","environment":["Python >=3.11; protected ANT26 source lock and inventory"],"deterministic":True},"claim_boundary":CLAIM}
    write_json(ROOT/"catalog/providers"/(SNAPSHOT+".json"),manifest)
    write_json(ROOT/"catalog/providers"/(SNAPSHOT+"-composition.json"),{"schema_version":"2.0.0","provider_id":PROVIDER,"snapshot_id":SNAPSHOT,"inventory_count":n,"unit":"comparator theorem/configuration pair","projects":dict(Counter(x["classification"]["facets"][0].split(":",1)[1] for x in rows)),"assurance":{"SOURCE_LOCKED":n},"claim_boundary":CLAIM})
    return manifest

def check():
    if sha256_file(LOCK)!=LOCK_SHA:
        raise CatalogError("protected source-lock digest drift")
    data=json.loads(LOCK.read_text())
    if sha256_file(OBJECTS)!=data["inventory_sha256"]:
        raise CatalogError("source inventory digest drift")
    rows=list(entries(data))
    manifest=json.loads((ROOT/"catalog/providers"/(SNAPSHOT+".json")).read_text())
    composition=json.loads((ROOT/"catalog/providers"/(SNAPSHOT+"-composition.json")).read_text())
    if len(rows)!=555 or manifest["revision"]!=REVISION or manifest["inventory_count"]!=555:
        raise CatalogError("metadata population or revision drift")
    payload=b"".join(canonical_line(row) for row in rows)
    if len(manifest["catalog_shards"])!=1 or (ROOT/manifest["catalog_shards"][0]["path"]).read_bytes()!=payload:
        raise CatalogError("Anthropic metadata bytes differ from pinned configuration targets")
    expected=dict(Counter(x["classification"]["facets"][0].split(":",1)[1] for x in rows))
    if composition["projects"]!=expected or composition["inventory_count"]!=555 or composition["assurance"]!={"SOURCE_LOCKED":555}:
        raise CatalogError("composition summary drift")


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("command",choices=["build"]);p.parse_args()
    print(json.dumps({"snapshot_id":build()["snapshot_id"],"entries":555}))
