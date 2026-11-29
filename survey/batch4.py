"""Batch 4: re-adjudicate the absent set by atom hit, then audit the folded band."""
import json, os, random, sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,"/home/dsh/genspace/qubitick_db"); sys.path.insert(0,HERE)
from atoms import AtomMatcher, norm_tokens
from build_survey import parse_old, body_of
from full_scan import old_parts
SEED=20261128
def main():
    blocks=json.load(open(os.path.join(HERE,"new_blocks.json")))
    def text(b): return " ".join([str(b["symbol"])]+[str(v) for k,v in b["fields"].items() if k in ("Stmt","Type","Sema")])
    A=AtomMatcher(blocks,text)
    old={r["tag"]:r for r in parse_old()}
    parts=old_parts()
    vj={v["tag"]:v for v in json.load(open(os.path.join(HERE,"verdicts.json")))}
    absent=[t for t,v in vj.items() if v["verdict"] in ("absent","unmatched")]
    res={}
    for tag in sorted(absent):
        body=body_of(old[tag]["statement"]) if old[tag]["statement"].strip() else parts[tag][1]
        toks=norm_tokens(body)
        verdict,loci,score,hits=A.adjudicate(toks)
        dist=A.distinctive(hits)
        atoms=[(a.replace("\x00"," "), ids) for a,ids in sorted(dist.items(),key=lambda kv:(-score.get(kv[1][0],0),len(kv[1]),kv[0]))[:6]]
        res[tag]={"verdict":verdict,"loci":loci,"score":{k:round(v,3) for k,v in score.items() if k in loci},
                  "atoms":atoms,"n_atoms":len(dist)}
    # 4b: audit the folded band
    rnd=random.Random(SEED)
    folded=sorted(t for t,v in vj.items() if v["verdict"]=="folded")
    sample=rnd.sample(folded,25)
    audit={}
    for tag in sample:
        toks=norm_tokens(body_of(old[tag]["statement"]))
        verdict,loci,score,hits=A.adjudicate(toks)
        first=[L["id"] for L in vj[tag]["loci"][:3]]
        survived = bool(loci) and (loci[0] in first)
        audit[tag]={"verdict":verdict,"loci":loci,"first":first,"survived":survived,
                    "n_atoms":len(A.distinctive(hits))}
    # write back
    for tag,r in res.items(): vj[tag]["rescan"]=r
    for tag,r in audit.items(): vj[tag]["rescan_audit"]=r
    json.dump(list(vj.values()),open(os.path.join(HERE,"verdicts.json"),"w"),ensure_ascii=False,indent=1)
    from collections import Counter
    c=Counter(r["verdict"] for r in res.values())
    print("ABSENT re-run:",dict(c),"of",len(res))
    print("ABSENT-HARD:",[t for t,r in sorted(res.items()) if r["verdict"]=="absent-hard"])
    print("MOVED:",[(t,r["loci"][0]) for t,r in sorted(res.items()) if r["verdict"]=="moved-to-import"])
    print("FOLDED-WEAK:",[(t,r["loci"]) for t,r in sorted(res.items()) if r["verdict"]=="folded-weak"])
    print("FOLDED:",[(t,r["loci"][:2]) for t,r in sorted(res.items()) if r["verdict"]=="folded"][:40])
    sv=sum(1 for r in audit.values() if r["survived"])
    print(f"AUDIT seed {SEED}: survived {sv} demoted {25-sv} -> FP {100*(25-sv)/25:.0f}%")
    print("demoted:",[t for t,r in audit.items() if not r["survived"]])
    json.dump(res,open(os.path.join(HERE,"_batch4_rescan.json"),"w"),ensure_ascii=False,indent=1)
    json.dump(audit,open(os.path.join(HERE,"_batch4_audit.json"),"w"),ensure_ascii=False,indent=1)
main()
