"""Source-locked COGENTIC family metadata, with edition identities retained."""
import argparse
import hashlib
import json
from pathlib import Path
try:
    from .build_semantic_catalog import ROOT, canonical_line, normalized_text, sha256_file, write_json, write_shards, CatalogError, EXCLUDED_INFERENCES
except ImportError:
    from build_semantic_catalog import ROOT, canonical_line, normalized_text, sha256_file, write_json, write_shards, CatalogError, EXCLUDED_INFERENCES

PROVIDER="COGENTIC-26"
SNAPSHOT="COGENTIC-3F540F42"
REVISION="3f540f420bfae7e6ce48365a68d0ae003feb2f87"
ORIGINAL="4a7bc8ab0bc770e71a259b7966c500496b99010a"
LOCK=ROOT/"sources/COGENTIC-26/SOURCE_LOCK.json"
DELTA=LOCK.with_name("REVISION_DELTA.json")
CLAIM="Manuscript family metadata only; no theorem equivalence, proof replay, novelty, campaign activation or certification."
NEW={"bimatrix_nash_equilibrium","deterministic_factoring_l34","discrete_logarithm","edge_reconstruction","integer_factorization","logrank_conjecture"}

def entries():
    if sha256_file(LOCK)!="309084bbd09ed02ecb45f5491c9bd179ae7e44937a35ec0f3f45d7d9e19e2d08" or sha256_file(DELTA)!="9f4c09ff63c12e4108513b3b6d3f74562a624a98dc554f793bd234f26574d7e2":
        raise CatalogError("source lock drift")
    data=json.loads(LOCK.read_text());delta=json.loads(DELTA.read_text())
    by={(x["revision"],x["path"]):x for x in data["files"]}
    if len(by)!=len(data["files"]) or data["revisions"]!=[ORIGINAL,REVISION]:
        raise CatalogError("edition identity drift")
    old={p:x for (r,p),x in by.items() if r==ORIGINAL}
    new={p:x for (r,p),x in by.items() if r==REVISION}
    changes={p:{"before":old[p]["git_blob_sha1"],"after":new[p]["git_blob_sha1"]} for p in old.keys()&new.keys() if old[p]["git_blob_sha1"]!=new[p]["git_blob_sha1"]}
    if set(old)!=set(new) or len(by)!=42 or changes!=delta["changed"] or delta["added"] or delta["removed"]:
        raise CatalogError("edition population/delta drift")
    pdfs=sorted(p for p in new if p.endswith(".pdf"))
    families=[p.split("/")[1] for p in pdfs]
    if len(families)!=10 or len(set(families))!=10 or not NEW<=set(families):
        raise CatalogError("family population drift")
    for path,family in zip(pdfs,families):
        ed=[{"revision":r,"pdf":by[r,path],"description":by[r,str(Path(path).parent/"README.md")]} for r in (ORIGINAL,REVISION)]
        ident=hashlib.sha256(canonical_line({"family":family,"editions":ed}).rstrip(b"\n")).hexdigest()
        label=family.replace("_"," ")
        loc="sources/COGENTIC-26/SOURCE_LOCK.json#"+path
        yield {"schema_version":"2.0.0","catalog_id":"GCL-CAT-COG-"+ident.upper(),"provider_id":PROVIDER,"snapshot_id":SNAPSHOT,
          "source":{"locator":loc,"url":"https://github.com/google-research/google-research/blob/"+REVISION+"/"+path,"raw_sha256":ident},
          "statement_kind":"other","representations":{"original":label,"normalized":normalized_text(label),"normalization_method":"source directory label metadata; not theorem text or manuscript title"},
          "classification":{"msc2020_primary":None,"mapping_method":"source family only","facets":["family:"+family,"collection:"+("recent" if family in NEW else "earlier")]+["edition:"+e["revision"]+":"+e["pdf"]["sha256"] for e in ed]+["description:"+e["revision"]+":"+e["description"]["sha256"] for e in ed]},
          "status_assertions":[],"proof_annotations":[],
          "licensing":{"license":"CC BY 4.0 per intake description; metadata only" if family in NEW else "Earlier-paper rights not adjudicated; metadata only","redistribution_class":"metadata_only"},
          "assurance":{"tier":"SOURCE_LOCKED","evidence":["sources/COGENTIC-26/SOURCE_LOCK.json","sources/COGENTIC-26/REVISION_DELTA.json","source:google-research/google-research@"+REVISION]},
          "relation_ids":[],"unresolved_ambiguities":["Family label is not a theorem statement.","Formalization unavailable in pinned release; mathematical concordance and prior art remain open."],"excluded_inferences":EXCLUDED_INFERENCES,"claim_boundary":CLAIM}

def build():
    rows=list(entries());shards,n=write_shards("cogentic",rows)
    m={"schema_version":"2.0.0","snapshot_id":SNAPSHOT,"provider_id":PROVIDER,"revision":REVISION,"admitted_at":"2026-12-08T12:00:00Z",
      "admission_basis":{"revision_kind":"exact_commit","benchmark_tag":None,"tag_exception_reason":"Immutable source collection, not benchmark release."},
      "source_objects":[{"locator":p.relative_to(ROOT).as_posix(),"sha256":sha256_file(p)} for p in (LOCK,DELTA)],
      "inventory_count":n,"catalog_shards":shards,"replay":{"adapter":"catalog/build_cogentic_provider.py","adapter_version":"1.0.0","command":"python catalog/build_cogentic_provider.py build","environment":["Python >=3.11; protected source lock and delta"],"deterministic":True},"claim_boundary":CLAIM}
    write_json(ROOT/"catalog/providers"/(SNAPSHOT+".json"),m)
    write_json(ROOT/"catalog/providers"/(SNAPSHOT+"-composition.json"),{"schema_version":"2.0.0","provider_id":PROVIDER,"snapshot_id":SNAPSHOT,"inventory_count":n,"unit":"manuscript family","recent":6,"earlier":4,"editions":2,"assurance":{"SOURCE_LOCKED":n},"claim_boundary":CLAIM})
    return m

def check():
    rows=list(entries());m=json.loads((ROOT/"catalog/providers"/(SNAPSHOT+".json")).read_text())
    c=json.loads((ROOT/"catalog/providers"/(SNAPSHOT+"-composition.json")).read_text())
    if m["inventory_count"]!=10 or m["revision"]!=REVISION or len(m["catalog_shards"])!=1 or (ROOT/m["catalog_shards"][0]["path"]).read_bytes()!=b"".join(canonical_line(x) for x in rows):
        raise CatalogError("COGENTIC replay mismatch")
    if (c["inventory_count"],c["recent"],c["earlier"],c["editions"],c["assurance"])!=(10,6,4,2,{"SOURCE_LOCKED":10}):
        raise CatalogError("COGENTIC composition drift")

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("command",choices=["build"]);p.parse_args();print(build()["inventory_count"])
