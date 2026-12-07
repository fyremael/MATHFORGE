#!/usr/bin/env python3
"""Current closure overlay over the immutable prior per-family ledger."""
import sys
from collections import Counter
from build_wp00_final_counting import BASE,SOURCE,TREE,blob,encoded,must,read,validate
from build_wp01_final_replay import build as build_replay

REV=BASE/"reviews"
OUT=REV/"WP05_PROGRAMME_CLOSURE.json"

def build():
    files=["WP00_FINAL_COUNTING_DISCREPANCY.json","WP01_FINAL_CORPUS_REPLAY_REGISTER.json","WP05_FINAL_RECONCILED_372_FAMILY_VERDICTS.json","WP04_FINAL_RECONCILIATION_NOTES.json"]
    a,b,c,d=[read(REV/f) for f in files]
    validate(a)
    must(b==build_replay(),"stale replay register")
    must(c["source_lock"]["commit"]==SOURCE if isinstance(c["source_lock"],dict) and "commit" in c["source_lock"] else SOURCE in str(c["source_lock"]),"portfolio source drift")
    must(len(c["families"])==372 and len({f["family_id"] for f in c["families"]})==372,"family population drift")
    must(c["metrics"]["final_classes"]=={"UNRESOLVED":371,"VERIFIED_WITHIN_EXPLICIT_SCOPE":1} and c["metrics"]["new_certifications"]==0,"family scope drift")
    must(c["metrics"]["wp03"]=={"ASSUMPTION_GAP":87,"FULL_SEMANTIC_MATCH_PROVED":70,"PROPOSITION_LEVEL_ALIGNMENT":87,"UNFORMALIZED":128},"semantic count drift")
    must(c["metrics"]["comparator_explicit_acceptance_index"]==159 and b["counts"]["direct_acceptances"]==162,"receipt lineage")
    must(a["disposition"]=="EXACT_COUNTING_DISCREPANCY" and b["disposition"]=="CORPUS_REPLAY_REGISTER_WITH_EXACT_NONCOVERAGE","terminal dispositions")
    return {"record_type":"GCL_OAI26_WP05_PROGRAMME_CLOSURE/1","disposition":"BOUNDED_EVIDENCE_TRIAGE_COMPLETE_WITH_NAMED_GAPS","source":{"commit":SOURCE,"tree":TREE},"programme_issue":"grandchallenge/MATH-PROGRAMME#2850","input_blobs":{f:blob((REV/f).read_bytes()) for f in files},"family_register":files[2],"technical_register":files[1],"source_inventory":files[0],"adversarial_register":files[3],"semantic_classes":c["metrics"]["wp03"],"family_verdicts":c["metrics"]["final_classes"],"new_family_verdicts":0,"new_certifications":0,"historical_acceptances":159,"current_explicit_acceptances":162,"current_direct_acceptance_noncoverage":b["noncoverage_indices"],"counts":a["counts"],"replay_counts":b["counts"],"withdrawn_claim_quarantine":c["withdrawn_claim_quarantine"],"remaining_gaps":[{"scope":"WP00","reason":"Publisher 300 counting rule not supplied; populations not interchangeable","terminal":"EXACT_COUNTING_DISCREPANCY"},{"scope":"WP01","reason":"38 original comparator archives returned HTTP 404; direct acceptance text unavailable; historical hardened exit-zero retained","terminal":"EXACT_NONCOVERAGE","indices":b["noncoverage_indices"]},{"scope":"source extension","reason":"337 additional theorem-target/config pairs and 65 definition targets not in the authorized 200-indexed replay scope; no inference of 100 missing proofs"},{"scope":"mathematics","reason":"371 unresolved family verdicts and all named claim-specific proof obligations remain; no programme-wide mathematical proof or certification"}],"claim_boundary":"BOUNDED_PROGRAMME_DELIVERABLE_CLOSURE_ONLY__NO_MATHCERT_CERTIFICATION"}

if __name__=="__main__":
    d=build()
    if "--check" in sys.argv:must(OUT.read_text()==encoded(d),"stale programme closure overlay")
    else:OUT.write_text(encoded(d))
    print("PROGRAMME_CLOSURE_OVERLAY_PASS",d["family_verdicts"],d["replay_counts"])
