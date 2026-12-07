#!/usr/bin/env python3
"""Rebuild exact WP00 source inventory; no proof or theorem validity inference."""
import argparse
import hashlib
import json
import posixpath
import re
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
SOURCE = "1581d4cbdd69a0faf34b2089614fe2a814316a6a"
TREE = "45074722c918576d65b4c8be9686c76f508ba696"
OUT = BASE / "reviews/WP00_FINAL_COUNTING_DISCREPANCY.json"

def must(ok, msg):
    if not ok:
        raise ValueError(msg)

def blob(b):
    return hashlib.sha1(b"blob " + str(len(b)).encode() + bytes([0]) + b).hexdigest()

def encoded(d):
    return json.dumps(d,ensure_ascii=False,sort_keys=True,separators=(",",":"))+"\n"

def read(p):
    return json.loads(p.read_text())

def build(repo):
    import yaml
    def git(*args):
        return subprocess.check_output(["git","-C",str(repo),*args])
    must(git("rev-parse",SOURCE+"^{tree}").decode().strip()==TREE,"upstream tree drift")
    objs={}
    for b in git("ls-tree","-r","-z",SOURCE).split(bytes([0])):
        if b:
            meta,p=b.split(b"\t",1)
            _,kind,h=meta.decode().split()
            if kind=="blob":
                objs[p.decode()]=h
    def raw(path):
        b=git("show",SOURCE+":"+path)
        must(blob(b)==objs[path],"source blob mismatch "+path)
        return b
    cat=read(BASE/"MANUSCRIPT_INDEX.json")
    cross=read(BASE/"FORMALIZATION_CROSSWALK.json")
    active={m["pdf_path"]:f["family_id"] for f in cat["families"] for m in f["manuscripts"]}
    yy=raw("lean/formalization.yaml"); y=yaml.safe_load(yy)
    must(y["status"]["scope"]=="Partial progress.","catalogue scope drift")
    must({("lean/"+x["comparator_config"],x["declaration"],"lean/"+x["file"]) for x in y["status"]["main_results"]}=={(x["comparator_config"],x["declaration"],x["lean_source"]) for x in cross["main_results"]},"YAML triple drift")
    must({posixpath.normpath(posixpath.join("lean",x["id"])) for x in y["sources"]}=={x["pdf_path"] for x in cross["source_papers"]},"YAML paper drift")
    history=raw("history.md").decode()
    claim=next(l for l in history.splitlines() if "300 / 719" in l)
    docs=[]; links=defaultdict(list)
    for p in sorted(objs):
        if not re.fullmatch(r"lean/docs/\d{3}\.md",p):
            continue
        f=Path(p).stem;t=raw(p).decode()
        cfgs=sorted({"lean/ComparatorChallenges/"+n[:-5]+".json" for n in re.findall(r'\]\(\.\./ComparatorChallenges/([^()]+\.lean)\)',t)})
        pdfs=sorted({posixpath.normpath(posixpath.join("lean/docs",n)) for n in re.findall(r'\]\((\.\./\.\./preprints/.*?\.pdf)\)',t)})
        for c in cfgs:
            links[c].append(f)
        docs.append({"family_id":f,"path":p,"blob":objs[p],"config_paths":cfgs,
          "paper_paths":[{"path":x,"blob":objs[x],"active_catalogue_family":active.get(x)} for x in pdfs]})
    configs=[]
    for p in sorted(objs):
        if p.startswith("lean/ComparatorChallenges/") and p.endswith(".json"):
            b=raw(p); c=json.loads(b)
            mods=[c["challenge_module"],c["solution_module"]]+c.get("solution_imports",[])
            module_paths=["lean/"+n.replace(".","/")+".lean" for n in mods]
            configs.append({"path":p,"blob":objs[p],"sha256":hashlib.sha256(b).hexdigest(),"family_id":links[p][0],
              "config":c,"module_paths":[{"path":n,"blob":objs[n]} for n in module_paths]})
    source={"commit":SOURCE,"tree":TREE,"source_blobs":{p:objs[p] for p in ["README.md","CONTENTS.md","history.md","lean/formalization.yaml","lean/ComparatorChallenges/README.md"]},
      "publisher_statement":claim,"yaml_scope":y["status"]["scope"],"yaml_review_status":y["review"]["status"]}
    d={"record_type":"GCL_OAI26_WP00_FINAL_COUNTING_DISCREPANCY/1","disposition":"EXACT_COUNTING_DISCREPANCY","source":source,"configs":configs,"scope_documents":docs,
      "protected_inputs":{p:blob((BASE/p).read_bytes()) for p in ["MANUSCRIPT_INDEX.json","FORMALIZATION_CROSSWALK.json","SOURCE_CROSSWALK_LEDGER.json","SOURCE_CROSSWALK_MANUSCRIPTS.csv","SOURCE_CROSSWALK_DECLARATIONS.csv","reviews/WP05_FINAL_RECONCILED_372_FAMILY_VERDICTS.json","WP02_CANONICAL_3_14_13_RISK_REGISTER.json"]},
      "claim_boundary":"SOURCE_INVENTORY_ONLY__PUBLISHER_300_COUNTING_RULE_UNRECONCILED__NO_SEMANTIC_OR_PROOF_PROMOTION"}
    d["counts"],d["indexed_scope_edges"],d["historical_scope_paths"]=validate(d,expect_counts=False)
    return d

def validate(d,expect_counts=True):
    must(d["source"]["commit"]==SOURCE and d["source"]["tree"]==TREE,"source drift")
    must(d["source"]["yaml_scope"]=="Partial progress." and "300 / 719" in d["source"]["publisher_statement"],"publisher scope drift")
    for p,h in d["protected_inputs"].items():
        must(blob((BASE/p).read_bytes())==h,"protected input drift "+p)
    cat=read(BASE/"MANUSCRIPT_INDEX.json");cross=read(BASE/"FORMALIZATION_CROSSWALK.json")
    wp05=read(BASE/"reviews/WP05_FINAL_RECONCILED_372_FAMILY_VERDICTS.json")
    active={m["pdf_path"]:f["family_id"] for f in cat["families"] for m in f["manuscripts"]}
    ids={f["family_id"] for f in cat["families"]}
    cs={c["path"]:c for c in d["configs"]}; ds={x["family_id"]:x for x in d["scope_documents"]}
    must(len(cs)==len(d["configs"])==416 and len(ds)==len(d["scope_documents"])==242,"inventory uniqueness")
    must(set(ds)<=ids,"unknown scope family")
    seen=Counter(p for x in ds.values() for p in x["config_paths"])
    must(set(seen)==set(cs) and set(seen.values())=={1},"configuration scope link coverage")
    for f,x in ds.items():
        must(x["path"]=="lean/docs/"+f+".md" and all(cs[p]["family_id"]==f for p in x["config_paths"]),"scope identity")
        for a in x["paper_paths"]:
            must(a["active_catalogue_family"]==active.get(a["path"]) and active.get(a["path"],f)==f,"paper family mismatch")
    tp={(p,n) for p,c in cs.items() for n in c["config"]["theorem_names"]}
    dp={(p,n) for p,c in cs.items() for n in c["config"].get("definition_names",[])}
    index=sorted(cross["main_results"],key=lambda x:x["declaration"].encode("utf-8"))
    ip={(x["comparator_config"],x["declaration"]) for x in index}
    must(len(ip)==200 and ip<=tp,"indexed pair absent")
    prior=defaultdict(set)
    for x in wp05["families"]:
        for y in x["scoped_technical_receipt_refs"]+x["scope_doc_candidate_refs"]:
            prior[y["index"]].add(x["family_id"])
    edges=[]
    for i,x in enumerate(index):
        c=cs[x["comparator_config"]];f=c["family_id"]
        must(f in prior[i],"WP05 attribution conflict")
        edges.append({"index":i,"family_id":f,"declaration":x["declaration"],"config":c["path"],"config_blob":c["blob"],"scope_doc":ds[f]["path"],"scope_doc_blob":ds[f]["blob"],"qualification":"SOURCE_DOCUMENT_ATTRIBUTION_ONLY"})
    historical=[{"family_id":f,**a} for f,x in sorted(ds.items()) for a in x["paper_paths"] if a["path"] not in active]
    counts={"families":len(ids),"active_manuscripts":len(active),"publisher_reported_top_line":300,"yaml_source_papers":len(cross["source_papers"]),
      "indexed_declarations":len(ip),"indexed_configs":len({p for p,n in ip}),"all_configs":len(cs),"additional_configs":len(cs)-len({p for p,n in ip}),
      "theorem_target_config_pairs":len(tp),"unique_theorem_names":len({n for p,n in tp}),"definition_target_config_pairs":len(dp),
      "additional_theorem_pairs_outside_index":len(tp-ip),"additional_unique_theorem_names_outside_index":len({n for p,n in tp}-{n for p,n in ip}),
      "scope_documents":len(ds),"scope_document_pdf_links":sum(len(x["paper_paths"]) for x in ds.values()),"scope_document_historical_paths":len(historical),
      "indexed_scope_attributed_families":len({x["family_id"] for x in edges}),"publisher_count_reconciled":False}
    must(counts=={"families":372,"active_manuscripts":719,"publisher_reported_top_line":300,"yaml_source_papers":173,"indexed_declarations":200,"indexed_configs":189,"all_configs":416,"additional_configs":227,"theorem_target_config_pairs":537,"unique_theorem_names":536,"definition_target_config_pairs":65,"additional_theorem_pairs_outside_index":337,"additional_unique_theorem_names_outside_index":336,"scope_documents":242,"scope_document_pdf_links":341,"scope_document_historical_paths":2,"indexed_scope_attributed_families":136,"publisher_count_reconciled":False},"count drift")
    must([x["family_id"] for x in historical]==["342","376"],"historical scope drift")
    must(len(ds["337"]["paper_paths"])==1 and len(ds["337"]["config_paths"])==2,"337 scope witness")
    if expect_counts:
        must(d["counts"]==counts and d["indexed_scope_edges"]==edges and d["historical_scope_paths"]==historical,"stale derived inventory")
    return counts,edges,historical

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--upstream-repo",type=Path);p.add_argument("--check",action="store_true");a=p.parse_args()
    if a.upstream_repo:
        d=build(a.upstream_repo)
        if a.check:must(OUT.read_text()==encoded(d),"nonreproducible exact upstream inventory")
        else:OUT.write_text(encoded(d))
    else:
        d=read(OUT);validate(d)
    print(json.dumps(d["counts"],sort_keys=True))
