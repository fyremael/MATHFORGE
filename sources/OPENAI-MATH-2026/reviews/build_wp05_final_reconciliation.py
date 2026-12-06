#!/usr/bin/env python3
"""Deterministic successor to WP05's historical two-wave ledger, not a proof replay."""
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BASE = ROOT / "sources/OPENAI-MATH-2026"
REV = BASE / "reviews"
SOURCE = "1581d4cbdd69a0faf34b2089614fe2a814316a6a"
TREE = "45074722c918576d65b4c8be9686c76f508ba696"
MANIFEST = "cf6105a25d9dca2f166b241d9191bd12c7e13305890dc9c4d0952351cccc0794"
INPUT_SHA256 = "0ccf5bb6a591c5d817c3dbc62943486224d87aa31c93ee1608ecec86931eb642"
OUT = REV / "WP05_FINAL_RECONCILED_372_FAMILY_VERDICTS.json"
CLASSES = "FULL_SEMANTIC_MATCH_PROVED|PROPOSITION_LEVEL_ALIGNMENT|ASSUMPTION_GAP|UNFORMALIZED"
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}

def must(v, msg):
    if not v:
        raise ValueError(msg)

def read(p):
    return json.loads(p.read_text())

def blob(p):
    b = p.read_bytes()
    return hashlib.sha1(b"blob " + str(len(b)).encode() + bytes([0]) + b).hexdigest()

def path(p):
    return p.relative_to(ROOT).as_posix()

def get(d, *ks):
    return next((d[k] for k in ks if d.get(k) is not None), None)

def lock_inputs():
    p = REV / "WP05_FINAL_RECONCILIATION_INPUTS.json"
    must(hashlib.sha256(p.read_bytes()).hexdigest() == INPUT_SHA256, "input lock drift")
    x = read(p)
    must(x["source_commit"] == SOURCE, "source revision drift")
    for f, h in x["input_git_blobs"].items():
        must(blob(ROOT / f) == h, "stale input " + f)
    return x

def lean_evidence(index, locks):
    names = {x["declaration"]: x["index"] for x in index}
    result = defaultdict(list)
    first = {r["run_id"]: r for r in locks["first25_run_readback"]}
    for file in sorted(BASE.glob("*LEAN_RECEIPT_LEDGER.json")):
        if path(file) not in locks["input_git_blobs"]:
            continue
        a = read(file)
        must(SOURCE in file.read_text(), "wrong Lean source " + file.name)
        runmeta = {}
        for m in a.get("runs", []) + a.get("shards", []):
            runmeta[get(m, "run_id", "workflow_run_id")] = m
        for m in (a.get("evidence", {}), a.get("workflow", {}), a.get("retry_evidence", {})):
            if get(m, "run_id", "workflow_run_id"):
                runmeta[get(m, "run_id", "workflow_run_id")] = m
        rr = a.get("rows", []) + a.get("results", []) + a.get("extended_replays", []) + a.get("staged_replays", [])
        if "result" in a:
            rr += [a["result"]]
        for row in rr:
            n = row["declaration"]
            i = names[n]
            explicit = get(row, "index_zero_based", "global_index_zero_based", "zero_based_index")
            must(explicit is None or i == explicit, "Lean declaration/index mismatch")
            if "corpus_range" in row:
                must(row["corpus_range"] == [i, i+1], "wrong single index range")
            if row.get("verdict") != "LEAN_REPLAY_AND_AXS_PASS":
                continue
            must(row["build_exit"] == row["axioms_exit"] == 0, "failed build/axiom promoted")
            ax = row["observed_axioms"]
            must(isinstance(ax, list) and set(ax) <= ALLOWED and not row.get("extra_axioms"), "bad axioms")
            run = get(row, "run_id", "workflow_run_id") or get(a.get("evidence", {}), "run_id")
            must(isinstance(run, int), "run missing")
            m = runmeta.get(run, {})
            if file.name == "FIRST25_LEAN_RECEIPT_LEDGER.json":
                actual = first[run]
                must(not actual["errors"] and actual["head_sha"] and len(actual["jobs"]) == 1, "first25 run readback")
                m = dict(m, **actual)
            head = (get(row, "run_head", "workflow_head", "source_head", "runner_head")
                    or get(m, "head_sha", "run_head", "workflow_head", "source_head", "runner_head", "gcl_head")
                    or a.get("source_identity", {}).get("gcl_workflow_head"))
            if head is None:
                match = re.search(r"source_commit=([a-f0-9]{40})", m.get("run_identity", ""))
                head = match.group(1) if match else None
            must(head is not None and re.fullmatch(r"[a-f0-9]{40}", head), "run head missing " + file.name)
            art = get(row, "artifact_id") or get(m, "artifact_id")
            dig = get(row, "artifact_zip_sha256", "artifact_sha256") or get(m, "artifact_zip_sha256", "artifact_sha256", "github_provider_zip_sha256", "github_archive_digest")
            job = get(row, "job_id") or get(m, "job_id")
            if file.name == "FIRST25_LEAN_RECEIPT_LEDGER.json":
                job = m["jobs"][0]["id"]
            record = {"path":path(file), "blob":locks["input_git_blobs"][path(file)], "run_id":run,
                      "run_head":head, "job_id":job, "artifact_id":art, "artifact_archive_digest":dig,
                      "receipt_digest":get(row, "receipt_sha256", "receipt_json_sha256") or get(m, "receipt_sha256", "receipt_json_sha256"),
                      "build_exit":0,"axioms_exit":0,"observed_axioms":ax,
                      "archive_available_now":False if file.name=="FIRST25_LEAN_RECEIPT_LEDGER.json" else None}
            if record not in result[i]:
                result[i].append(record)
    must(set(result) == set(range(200)), "Lean corpus gaps " + str(set(range(200))-set(result)))
    return result

def wp03_sections(locks, comp):
    p = BASE / "WP03_FINAL_SEMANTIC_RECONCILIATION.md"
    t = p.read_text()
    # Link rows in final register supply exact admitted report identity.
    refs = re.findall(r"^\| (\d{3}) \| ("+CLASSES+r") \| (.*?) \| (\d+) \|$", t, re.M)
    must(len(refs)==372 and len({a[0] for a in refs})==372, "WP03 catalogue mismatch")
    out = {}
    for fid, cls, link, count in refs:
        if fid == "342":
            f, merge, section = p, "dda844f59ca1f82afa7cd573cd274a561d58f5bd", t.split("## Campaign reconciliation")[0]
        else:
            hit = re.search(r"/blob/([a-f0-9]{40})/([^\s)]+)\)", link)
            must(hit, "unbound cohort link " + fid)
            merge, rel = hit.groups()
            f = ROOT / rel
            src = f.read_text()
            if f.name == "WP03_PILOT_ADJUDICATION.md":
                line = re.search(r"^\| "+fid+r" \| ("+CLASSES+r") \|.*$", src, re.M)
                must(line and line.group(1)==cls, "pilot class drift")
                section = line.group()
            else:
                section = re.search(r"^## F?"+fid+r"\s+[^\n]*\n(.*?)(?=^## |\Z)", src,re.M|re.S).group(1)
                must(re.search(CLASSES, section).group()==cls, "cohort class drift")
        targets = []
        for m in re.finditer(r"^- Selected `([^`]+)`: config `([^`]+)` blob `([a-f0-9]{40})`; configured solution `([^`]+)` blob `([a-f0-9]{40})`; actual declaration `([^`]+)` blob `([a-f0-9]{40})`",section,re.M):
            n,c,cb,s,sb,a,ab=m.groups()
            targets.append({"declaration":n,"config":c,"config_blob":cb,"solution":s,"solution_blob":sb,"actual_source":a,"actual_blob":ab})
        # Early reports use local index references or exact names plus a cohort receipt table.
        local = set(map(int,re.findall(r"WP01 (?:protected receipt )?index\s*(\d+)",section)))
        if fid not in ("342",) and f.name!="WP03_PILOT_ADJUDICATION.md":
            for i,row in comp.items():
                name=row["declaration"]
                if re.search(r"(?<![\w.])"+re.escape(name)+r"(?![\w.])",section) and (
                    re.search(r"^\| "+str(i)+r" \| `"+re.escape(name)+r"` \|",src,re.M)
                    or re.search(r"^- Index "+str(i)+r": "+re.escape(name)+r";",src,re.M)):
                    local.add(i)
        out[fid]={"class":cls,"review_path":path(f),"review_blob":locks["input_git_blobs"][path(f)],
                  "protected_merge":merge,"manuscript_count":int(count),"selected_targets":targets,
                  "reported_index_refs":sorted(local)}
    return out

def build():
    locks = lock_inputs()
    catalog = read(BASE / "MANUSCRIPT_INDEX.json")
    cross = read(BASE / "FORMALIZATION_CROSSWALK.json")
    prev = read(REV / "WP05_CANONICAL_372_FAMILY_VERDICTS.json")
    index = read(BASE / "WP01_COMPARATOR_200_PROTECTED_RECEIPT_INDEX.json")
    risk = read(BASE / "WP02_CANONICAL_3_14_13_RISK_REGISTER.json")
    wave = read(REV / "WP04_ADVERSARIAL_WAVE16_LEDGER.json")
    prior_wave = read(BASE / "WP04_FIRST_WAVE_12_ADVERSARIAL_SCOPE_REVIEW.json")
    guards = read(BASE / "WP04_FIRST_WAVE_12_CASE_CRITICAL_GUARDS.json")
    notes = read(REV / "WP04_FINAL_RECONCILIATION_NOTES.json")
    must(catalog["upstream"]["commit"] == cross["origin"]["commit"] == index["source_commit"] == wave["source_commit"] == SOURCE, "source lock")
    families = {x["family_id"]:x for x in catalog["families"]}
    old = {x["family_id"]:x for x in prev["families"]}
    comp = {x["index"]:x for x in index["rows"]}
    names = {x["declaration"]:x for x in cross["main_results"]}
    must(len(families)==len(old)==372 and set(old)==set(families), "family identity")
    must(len(names)==len(comp)==200 and set(comp)==set(range(200)), "declaration denominator")
    must(len(cross["source_papers"])==173, "metadata denominator")
    must(set(names)=={r["declaration"] for r in comp.values()}, "crosswalk/index mismatch")
    must(all(r["hardened_exit"]==0 for r in comp.values()) and sum(r["explicit_accepted"] for r in comp.values())==159, "comparator index semantics")
    must(all(locks["input_git_blobs"][r["evidence_path"]]==r["evidence_blob"] for r in comp.values()), "receipt identity")
    must(Counter(r["category"] for r in risk["rows"])=={"withdrawn_3":3,"repaired_14":14,"additional_citation_13":13}, "revision inventory")
    lean = lean_evidence(list(comp.values()), locks)
    metadata = {x["index"]:x for x in locks["comparator_run_readback"]}
    objs = locks["pinned_upstream_git_objects"]
    technical = []
    for i,r in sorted(comp.items()):
        c = names[r["declaration"]]
        m = metadata[i]
        must(m["run_id"]==r["run_id"] and m["artifact_id"]==r["artifact_id"],"comparator identity")
        must(m["recorded_head"] in (None,m["run_head"]), "run head disagreement")
        technical.append({"index":i,"declaration":r["declaration"],"lean_source":c["lean_source"],"lean_source_blob":objs[c["lean_source"]],
          "comparator_config":c["comparator_config"],"comparator_config_blob":objs[c["comparator_config"]],
          "historical_lean_axiom_pass_receipts":lean[i],"comparator_index_receipt":r,
          "comparator_run_identity":m,
          "comparator_disposition":"EXPLICIT_ACCEPTANCE" if r["explicit_accepted"] else "EXIT_ZERO_WITHOUT_EXPLICIT_ACCEPTANCE"})
    scope = wp03_sections(locks,comp)
    must(set(scope)==set(families), "semantic IDs")
    must(Counter(x["class"] for x in scope.values())=={"FULL_SEMANTIC_MATCH_PROVED":70,"PROPOSITION_LEVEL_ALIGNMENT":87,"ASSUMPTION_GAP":87,"UNFORMALIZED":128},"WP03 class totals")
    adv = {x["family_id"]:x for x in wave["cases"]}
    first = {x["family_id"]:x for x in prior_wave["rows"]}
    guard = {x["family_id"]:x for x in guards["rows"]}
    must(len(adv)==19 and set(adv)==set(notes) and set(first)<=set(adv) and set(guard)<=set(adv),"adversarial coverage")
    fixed = set(adv)-set(wave["selection"]["random_baseline"])
    ranks = sorted((hashlib.sha256(("GCL-OAI26-WP04-ADVERSARY-v1|"+SOURCE+"|"+n).encode()).hexdigest(),n) for n in set(families)-fixed)
    must([n for _,n in ranks[:3]]==wave["selection"]["random_baseline"],"actual catalogue baseline rank")
    must([h for h,_ in ranks[:3]]==wave["selection"]["random_baseline_ordered_sha256"],"baseline hash mismatch")
    must(all(sum(k in a["categories"] for a in adv.values())>=3 for k in ("revision","formal","unfamiliar","random_baseline")),"stratum undercoverage")
    byname = {r["declaration"]:i for i,r in comp.items()}
    candidates = defaultdict(list)
    candidate_ids = set()
    for row in locks["scope_doc_only_bindings"]:
        i = row["index"]
        fid = row["family_id"]
        must(i not in candidate_ids and fid in families, "duplicate/unknown scope candidate")
        must(row["declaration"]==comp[i]["declaration"] and row["comparator_config"]==names[row["declaration"]]["comparator_config"],"scope candidate target")
        must(row["comparator_config_git_blob"]==objs[row["comparator_config"]], "scope candidate config blob")
        must(row["scope_doc"]==f"lean/docs/{fid}.md" and row["current_wp03_class"]==scope[fid]["class"],"scope candidate family")
        must(row["qualification"]=="PINNED_NUMBERED_SCOPE_DOC_AND_EXACT_CONFIG_TARGET__NOT_INFERRED_PRINCIPAL_SEMANTIC_MATCH","candidate qualification")
        candidate_ids.add(i)
        candidates[fid].append(row)
    records = []
    for fid,f in sorted(families.items()):
        p=old[fid];s=scope[fid];a=adv.get(fid)
        must(s["manuscript_count"]==len(f["manuscripts"]),"PDF count per family")
        src = [{"title":m["title"],"path":m["pdf_path"],"git_blob":objs[m["pdf_path"]]} for m in f["manuscripts"]]
        must([x["path"] for x in src]==[x["path"] for x in p["source_provenance"]["manuscripts"]],"historical manuscript list drift")
        joins={}
        for target in s["selected_targets"]:
            n=target["declaration"]
            if n in byname:
                i=byname[n]
                must(target["config"]==names[n]["comparator_config"],"selected comparator changed "+n)
                joins[i]="EXACT_QUALIFIED_SELECTED_DECLARATION_AND_CONFIG"
        for i in s["reported_index_refs"]:
            must(i in comp,"unknown index mention")
            joins.setdefault(i,"HISTORICAL_REVIEW_SCOPED_INDEX_REFERENCE")
        for i in {"003":[145,199],"008":[38],"342":[168]}.get(fid,[]):
            joins.setdefault(i,"PRIOR_CLAIM_SPECIFIC_BINDING")
        tech=[{"index":i,"declaration":comp[i]["declaration"],"join_basis":basis,
               "binding":comp[i]["binding"],"explicit_accepted":comp[i]["explicit_accepted"]} for i,basis in sorted(joins.items())]
        criticism={"wave19":a,"first_wave":first.get(fid),"pilot_guard":guard.get(fid),
                   "reconciliation":notes[fid] if a else None,
                   "role":"NON_AUTHORING_READ_ONLY_LOGICAL_CRITIC" if a else "WP03_INTERNAL_CRITIC_ONLY",
                   "independently_authenticated":False}
        rec=dict(p)
        rec["source_provenance"]=dict(p["source_provenance"],manuscripts=src,identity_boundary="PINNED_GIT_TREE_OBJECTS_NOT_FRESH_PDF_PROOF_REVIEW")
        rec["historical_final_class"]=p["final_class"]
        rec["historical_semantic_concordance"]=p["semantic_concordance"]
        rec["semantic_concordance"]=s["class"]
        rec["wp03_review"]=s
        rec["wp04_reconciliation"]=criticism
        rec["scoped_technical_receipt_refs"]=tech
        rec["scope_doc_candidate_refs"]=sorted(candidates[fid],key=lambda x:x["index"])
        rec["evidence_paths"]=sorted(set(p["evidence_paths"]+[s["review_path"],path(BASE/"WP03_FINAL_SEMANTIC_RECONCILIATION.md")]+([path(REV/"WP04_ADVERSARIAL_WAVE16_LEDGER.json"),path(REV/"WP04_FINAL_RECONCILIATION_NOTES.json")] if a else [])))
        if fid=="008":
            must(p["final_class"]=="VERIFIED_WITHIN_EXPLICIT_SCOPE" and a["disposition"].startswith("VERIFIED_WITHIN_EXPLICIT_SCOPE"),"F008 scope")
            rec["verdict_reason"]="Preserved historical exact statement-level F008 acceptance only; not extended by full-catalogue review."
        else:
            rec["final_class"]="UNRESOLVED"
            rec["verdict_reason"]={"FULL_SEMANTIC_MATCH_PROVED":"Ordinary model/statement bridge, not full proof adjudication.",
              "PROPOSITION_LEVEL_ALIGNMENT":"Qualified proposition alignment; residual model/claim/proof obligations.",
              "ASSUMPTION_GAP":"Material hypothesis, conclusion or claim-coverage gap remains.",
              "UNFORMALIZED":"Bounded mapping search found no corresponding selected formalization; not a failed proof or proof of absence."}[s["class"]]
            rec["formal_replay"]="SCOPED_HISTORICAL_DECLARATION_RECEIPTS" if tech else p["formal_replay"]
            rec["axiom_audit"]="SCOPED_HISTORICAL_DECLARATION_AXIOM_RECEIPTS" if tech else p["axiom_audit"]
            rec["comparator_replay"]="SCOPED_INDEX_RECEIPTS_SEE_EXPLICIT_ACCEPTANCE_FIELD" if tech else p["comparator_replay"]
            rec["mathematical_criticism"]="WP04_RECONCILED_BOUNDED_CRITIC" if a else "WP03_INTERNAL_CRITIC_ONLY"
        if fid=="342":
            rec["claim_level_exceptions"][0]=dict(p["claim_level_exceptions"][0],qualification="Superseded unconditional equality refuted by torus witness; revised duality and main existence not refuted.")
            rec["claim_level_technical_results"]=p["claim_level_technical_results"]+[{"claim":"Unchanged existence statement only","declaration":"OAI.TamingCompatibility.taming_implies_compatibility","historical_explicit_acceptance_receipt":read(BASE/"FAMILY342_COMPARATOR_ADJUDICATION.json"),"qualification":"SEPARATE_HISTORICAL_RECEIPT_NOT_INDEX168_UPGRADE"}]
        rec["certification"]="NO_CERTIFICATION"
        records.append(rec)
    must(sum(len(r["source_provenance"]["manuscripts"]) for r in records)==719,"PDF denominator")
    used={j["index"] for r in records for j in r["scoped_technical_receipt_refs"]}
    must(candidate_ids==set(comp)-used and len(candidate_ids)==27,"scope candidate partition")
    return {"schema":"GCL-OAI26-WP05-FINAL-RECONCILIATION/2","source_lock":{"commit":SOURCE,"tree":TREE,"toolchain":"leanprover/lean4:v4.34.1","lake_manifest_sha256":MANIFEST},
      "input_lock_sha256":INPUT_SHA256,"imported_protected_evidence_head":locks["protected_input_head"],
      "supersedes_historical_snapshot":{"path":path(REV/"WP05_CANONICAL_372_FAMILY_VERDICTS.json"),"blob":locks["input_git_blobs"][path(REV/"WP05_CANONICAL_372_FAMILY_VERDICTS.json")]},
      "catalogue":prev["catalogue"],"withdrawn_claim_quarantine":prev["withdrawn_claim_quarantine"],
      "wp04_selection":{"actual_catalogue_size":372,"distinct_cases":19,"fixed_cases":16,"seeded_baseline":[n for _,n in ranks[:3]],"seeded_hashes":[h for h,_ in ranks[:3]],"no_new_independent_identity":True},
      "metrics":{"wp03":dict(Counter(x["class"] for x in scope.values())),"final_classes":dict(Counter(x["final_class"] for x in records)),
         "new_positive_family_verdicts":0,"new_certifications":0,"newly_source_reviewed_previously_insufficient":sum(x["historical_final_class"]=="INSUFFICIENT_EVIDENCE" for x in records),
         "lean_axiom_pass_distinct":len(lean),"comparator_hardened_exit_zero":200,"comparator_explicit_acceptance_index":159,"exit_zero_without_explicit_acceptance":41,
         "index_only_bindings":sum(x["binding"]=="INDEX_ONLY" for x in comp.values()),"scoped_join_distinct_indices":len(used),
         "indices_without_review_scoped_ref":sorted(set(comp)-used),"scope_doc_only_candidate_indices":len(candidate_ids),"source_attributed_candidate_indices":len(used|candidate_ids),"families_with_any_source_attributed_ref":sum(bool(x["scoped_technical_receipt_refs"] or x["scope_doc_candidate_refs"]) for x in records),"families_with_scoped_technical_refs":sum(bool(x["scoped_technical_receipt_refs"]) for x in records),
         "comparator_missing_archive_digest_indices":[x["index"] for x in metadata.values() if not x["archive_digest"]],
         "comparator_unbound_job_indices":[x["index"] for x in metadata.values() if not x["job_id"]]},
      "classification_rule":"All WP03 reviewed but not otherwise positively adjudicated families are UNRESOLVED; UNFORMALIZED is bounded no-map, not falsehood. Preserve only existing positive F008 scope; no automatic upgrades from join, kernel or comparator.",
      "technical_declarations":technical,"families":records,
      "claim_boundary":"SOURCE_SCOPED_RECONCILIATION__NO_MATHCERT_CERTIFICATION__NO_FRESH_LEAN_REPLAY"}

def encoded(d):
    return json.dumps(d,sort_keys=True,ensure_ascii=False,separators=(",",":"))+"\n"

if __name__=="__main__":
    d=build()
    if "--check" in sys.argv:
        must(OUT.read_text()==encoded(d),"stale generated ledger")
    else:
        OUT.write_text(encoded(d))
    print(json.dumps(d["metrics"],sort_keys=True))
