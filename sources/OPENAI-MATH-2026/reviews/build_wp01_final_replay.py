#!/usr/bin/env python3
"""Join protected historical proof evidence and exact recovered identities without re-running Lean."""
import base64
import hashlib
import io
import json
import re
import sys
import zipfile
from collections import Counter
from build_wp00_final_counting import BASE, SOURCE, TREE, blob, encoded, must, read, validate as validate_wp00

REV = BASE/"reviews"
INPUT = REV/"WP01_FINAL_RECOVERY_INPUTS.json"
INPUT_DIGEST = "e1c82aa82ee0bd77f782176aef329f387ddb2c9feb58b80faf8b9b270a5744cf"
OUT = REV/"WP01_FINAL_CORPUS_REPLAY_REGISTER.json"
MANIFEST = "cf6105a25d9dca2f166b241d9191bd12c7e13305890dc9c4d0952351cccc0794"
ALLOWED = {"Classical.choice","propext","Quot.sound"}

def digest(x):
    return hashlib.sha256(x).hexdigest()

def uploaded(x):
    t="\n".join(x["artifact_lines"])
    ids=set(map(int,re.findall(r"Artifact ID (\d+)",t)))
    ds=set(re.findall(r"SHA256 digest of uploaded artifact is ([a-f0-9]{64})",t))
    must(len(ids)==len(ds)==1,"nonunique upload identity")
    return next(iter(ids)),next(iter(ds))

def verify_archive(a,r,config):
    b=base64.b64decode(a["archive_base64"],validate=True)
    must(digest(b)==a["archive_sha256"],"archive digest drift")
    with zipfile.ZipFile(io.BytesIO(b)) as z:
        q=z.read("REPLAY_RECEIPT.json"); v=json.loads(q)
        must(digest(q)==a["receipt_sha256"],"receipt digest drift")
        must(len(z.namelist())==len(set(z.namelist()))==12 and set(z.namelist())==set(v["files"])|{"REPLAY_RECEIPT.json"},"archive inventory")
        for n,f in v["files"].items():
            w=z.read(n)
            must(f=={"bytes":len(w),"sha256":digest(w)},"archive member drift "+n)
        must(v["upstream_revision"]==SOURCE and v["lean_toolchain"]=="leanprover/lean4:v4.34.1","archive source drift")
        must(v["gcl_head"]==r["comparator_run_identity"]["run_head"] and int(v["run_id"])==r["comparator_index_receipt"]["run_id"],"wrong archive run/head")
        must(v["corpus_index"]==r["index"] and v["target"]==r["declaration"] and a["artifact_id"]==r["comparator_index_receipt"]["artifact_id"],"wrong archive target")
        must(v["hardened_exit"]==0 and v["diagnostic_exit"] is None and v["comparator_hardened_accepted"] is True and z.read("hardened.exit").strip()==b"0","no direct acceptance")
        identity=json.loads(z.read("selected-identity.json"))
        must(identity["index"]==r["index"] and identity["config"]==config and config["enable_nanoda"] is True,"wrong config")
        must(identity["crosswalk_row"]["declaration"]==r["declaration"] and identity["crosswalk_row"]["lean_source"]==r["lean_source"] and identity["crosswalk_row"]["comparator_config"]==r["comparator_config"],"wrong selected identity")
        for n in ["lake-manifest-pre.sha256","lake-manifest-post.sha256"]:
            must(z.read(n).decode().split()[0]==MANIFEST,"manifest drift")
        statements={p.removeprefix("upstream/math/"):h for h,p in (l.split("  ",1) for l in z.read("statement-sha256.txt").decode().splitlines())}
        must(statements==a["pinned_source_sha256"] and set(statements)=={r["lean_source"],r["comparator_config"],"lean/"+config["challenge_module"].replace(".","/")+".lean"},"source hash witness drift")
        markers=["nanoda kernel accepts the solution","Lean default kernel accepts the solution","Your solution is okay!","Finished with result: success"]
        must(a["acceptance_markers"]==markers and all(m in z.read("hardened.stdout_stderr.log").decode() for m in markers),"missing acceptance markers")
    return {"archive_sha256":a["archive_sha256"],"receipt_sha256":a["receipt_sha256"],"artifact_id":a["artifact_id"],"verified_members":11,"source_sha256":statements,"acceptance_markers":markers}

def build():
    must(digest(INPUT.read_bytes())==INPUT_DIGEST,"recovery input drift")
    d=read(INPUT);must(d["source_commit"]==SOURCE,"recovery source drift")
    inv=read(REV/"WP00_FINAL_COUNTING_DISCREPANCY.json");validate_wp00(inv)
    p=REV/"WP05_FINAL_RECONCILED_372_FAMILY_VERDICTS.json"
    old=read(p);cs={x["path"]:x["config"] for x in inv["configs"]}
    recovery={x["index"]:x for x in d["comp_log_recovery"]}
    first={x["run_id"]:x for x in d["first25_log_recovery"]}
    lean={x["run_id"]:x for x in d["lean_job_recovery"]}
    availability={x["index"]:x for x in d["artifact_availability"]}
    archives={x["index"]:x for x in d["recovered_original_archives"]}
    must(len(recovery)==51 and len(first)==7 and len(lean)==58 and set(archives)=={176,177,178} and len(availability)==41,"recovery population")
    rows=[]
    for r in old["technical_declarations"]:
        i=r["index"]; cr=r["comparator_index_receipt"];m=r["comparator_run_identity"];x=recovery.get(i)
        must(cr["hardened_exit"]==0 and cr["declaration"]==r["declaration"],"index drift")
        job=m["job_id"];dg=m["archive_digest"];attempt=m.get("recorded_attempt") or m.get("job_readback_attempt") or m["latest_run_attempt"]
        if x:
            q=next(z for z in x["attempts"] if z.get("expected_artifact_match"))
            aid,h=uploaded(q)
            j=x["job_readback"]
            must(aid==cr["artifact_id"] and h==x["recovered_archive_digest"] and x["run_id"]==cr["run_id"] and x["head"]==m["run_head"],"recovered upload mismatch")
            must(j["id"]==q["job_id"]==x["recovered_job_id"] and j["run_id"]==cr["run_id"] and j["head_sha"]==m["run_head"] and j["conclusion"]=="success","recovered job mismatch")
            must(x["logged_dispatch_index"]==i and x["logged_source_pin"]==SOURCE and x["run_crosswalk_blob"]=="5fc50adc9430a91f22f1c3913bdfec62fe75acda" and x["exact_declaration_from_pinned_dispatch"]==r["declaration"],"recovered declaration mismatch")
            t="\n".join(x["logged_identity_lines"])
            must(set(map(int,re.findall(r"GCL_CORPUS_INDEX: (\d+)",t)))=={i} and set(re.findall(r"GCL_UPSTREAM_SHA: ([a-f0-9]{40})",t))=={SOURCE} and 'exit "$hard_rc"' in t,"logged dispatch/gate mismatch")
            must(any("Comparator isolated execution" in s["name"] and s["conclusion"]=="success" for s in j["steps"]),"isolated step not successful")
            must(job is None or job==j["id"],"job disagreement")
            must(dg is None or dg.removeprefix("sha256:")==h,"upload digest disagreement")
            job=j["id"];dg=h
            if i==153:
                must(job==126426298725,"wrong recovered attempt")
                attempt=2
        must(isinstance(job,int) and isinstance(attempt,int) and re.fullmatch(r"(sha256:)?[a-f0-9]{64}",dg or ""),"incomplete comparator identity")
        comp={"run_id":cr["run_id"],"job_id":job,"attempt":attempt,"head":m["run_head"],"artifact_id":cr["artifact_id"],"archive_sha256":dg.removeprefix("sha256:"),"historical_index_receipt":cr,"hardened_exit":0,"binding":"EXACT_HISTORICAL_DISPATCH_CROSSWALK" if cr["binding"]=="INDEX_ONLY" else "EXPLICIT_HISTORICAL_TARGET","recovery_log_sha256":q["log_sha256"] if x else None}
        if i in archives:
            v=verify_archive(archives[i],r,cs[r["comparator_config"]])
            must(v["archive_sha256"]==comp["archive_sha256"],"recovered archive upload mismatch")
            comp.update(explicit_acceptance=True,acceptance_basis="RECOVERED_ORIGINAL_ARCHIVE",archive_receipt=v)
        elif cr["explicit_accepted"]:
            comp.update(explicit_acceptance=True,acceptance_basis="PROTECTED_HISTORICAL_ACCEPTANCE_RECEIPT")
        else:
            a=availability[i]
            must(a["artifact_id"]==cr["artifact_id"] and a["status"]=="PROVIDER_METADATA_NOT_FOUND","unresolved availability")
            comp.update(explicit_acceptance=False,acceptance_basis="HISTORICAL_HARDENED_EXIT_ZERO__DIRECT_ACCEPTANCE_FIELD_UNAVAILABLE",noncoverage="ORIGINAL_ARTIFACT_PROVIDER_HTTP_404__NO_DIRECT_ACCEPTANCE_TEXT_RECOVERED")
        audits=[]
        for old_a in r["historical_lean_axiom_pass_receipts"]:
            a=dict(old_a);rid=a["run_id"]
            must(a["build_exit"]==a["axioms_exit"]==0 and set(a["observed_axioms"])<=ALLOWED,"invalid Lean pass")
            if rid in first:
                f=first[rid];aid,h=uploaded(f)
                must(f["run_head"]==a["run_head"] and f["job_id"]==a["job_id"],"first25 job drift")
                must(a["artifact_id"] in (None,aid) and (a["artifact_archive_digest"] is None or a["artifact_archive_digest"].removeprefix("sha256:")==h),"first25 artifact drift")
                a.update(artifact_id=aid,artifact_archive_digest=h,upload_log_sha256=f["log_sha256"],run_attempt=1)
            else:
                f=lean[rid]
                must(f["run_head"]==a["run_head"] and i in f["indices"] and a["artifact_id"] in f["artifact_ids"],"Lean job receipt mismatch")
                must(a["job_id"] in (None,f["job_id"]),"Lean job conflict")
                a.update(job_id=f["job_id"],run_attempt=f["run_attempt"],job_conclusion=f["job_conclusion"])
            must(isinstance(a["job_id"],int) and isinstance(a["artifact_id"],int) and re.fullmatch(r"(sha256:)?[a-f0-9]{64}",a["artifact_archive_digest"] or ""),"Lean metadata incomplete")
            audits.append(a)
        must(audits,"missing Lean pass")
        rows.append({"index":i,"declaration":r["declaration"],"lean_source":r["lean_source"],"lean_source_blob":r["lean_source_blob"],"comparator_config":r["comparator_config"],"comparator_config_blob":r["comparator_config_blob"],"source_scope":inv["indexed_scope_edges"][i],"lean_axiom_pass_receipts":audits,"comparator":comp,"technical_disposition":"PASS" if comp["explicit_acceptance"] else "EXACT_BLOCKER_DIRECT_ACCEPTANCE_ARCHIVE_UNAVAILABLE","certification":"NO_CERTIFICATION"})
    must([r["index"] for r in rows]==list(range(200)) and len({r["declaration"] for r in rows})==200,"row identity coverage")
    counts={"indexed_declarations":len(rows),"lean_axiom_pass_distinct":sum(bool(r["lean_axiom_pass_receipts"]) for r in rows),"hardened_exit_zero":sum(r["comparator"]["hardened_exit"]==0 for r in rows),"direct_acceptances":sum(r["comparator"]["explicit_acceptance"] for r in rows),"direct_acceptance_noncoverage":sum(not r["comparator"]["explicit_acceptance"] for r in rows),"recovered_original_archives":len(archives),"recovered_archive_members":sum(r["comparator"].get("archive_receipt",{}).get("verified_members",0) for r in rows),"exact_historical_dispatch_bindings":sum(r["comparator"]["binding"]=="EXACT_HISTORICAL_DISPATCH_CROSSWALK" for r in rows),"lean_receipt_rows":sum(len(r["lean_axiom_pass_receipts"]) for r in rows),"fresh_lean_runs":0}
    must(counts=={"indexed_declarations":200,"lean_axiom_pass_distinct":200,"hardened_exit_zero":200,"direct_acceptances":162,"direct_acceptance_noncoverage":38,"recovered_original_archives":3,"recovered_archive_members":33,"exact_historical_dispatch_bindings":17,"lean_receipt_rows":220,"fresh_lean_runs":0},"replay counts drift")
    return {"record_type":"GCL_OAI26_WP01_FINAL_CORPUS_REPLAY_REGISTER/1","disposition":"CORPUS_REPLAY_REGISTER_WITH_EXACT_NONCOVERAGE","source":{"commit":SOURCE,"tree":TREE,"lean_toolchain":"leanprover/lean4:v4.34.1","lake_manifest_sha256":MANIFEST},"protected_inputs":{"WP05_FINAL_RECONCILED_372_FAMILY_VERDICTS.json":blob(p.read_bytes()),"WP00_FINAL_COUNTING_DISCREPANCY.json":blob((REV/"WP00_FINAL_COUNTING_DISCREPANCY.json").read_bytes())},"recovery_inputs_sha256":INPUT_DIGEST,"counts":counts,"noncoverage_indices":[r["index"] for r in rows if not r["comparator"]["explicit_acceptance"]],"rows":rows,"claim_boundary":"HISTORICAL_FORMAL_REPLAY_AND_EXACT_NONCOVERAGE_ONLY__NO_FRESH_PROOF_RUN__NO_MANUSCRIPT_SEMANTIC_PROMOTION__NO_MATHCERT"}

if __name__=="__main__":
    d=build()
    if "--check" in sys.argv:
        must(OUT.read_text()==encoded(d),"stale replay register")
    else:
        OUT.write_text(encoded(d))
    print(json.dumps(d["counts"],sort_keys=True))
