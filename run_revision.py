"""Eksperimen terkontrol; baseline tetap dijalankan dengan run_experiments.py."""
import csv, json, random, statistics
from pathlib import Path
from cache_sim import Cache, load_trace
ROOT = Path(__file__).resolve().parent
OUT = ROOT / "results" / "revision"
OUT.mkdir(parents=True, exist_ok=True)
cfg = json.loads((ROOT/"revisi_config.json").read_text())
def simulate(trace, name, ht=None):
    c = Cache(cfg["num_blocks"],cfg["block_size"],**cfg["designs"][name],
              hit_time=cfg["hit_time"] if ht is None else ht,miss_penalty=cfg["miss_penalty"])
    c.run(trace)
    s=c.stats
    return dict(accesses=s.accesses,hits=s.hits,misses=s.misses,compulsory=s.compulsory,
                non_compulsory=s.non_compulsory,evictions=s.evictions,
                hit_rate=round(100*s.hit_rate,6),amat=round(s.amat,6),comparators=c.tag_comparators)
def write(name,rows):
    with (OUT/name).open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
def main():
    traces={w:load_trace(ROOT/"workloads"/(w+".txt")) for w in cfg["workloads"]}
    # Uji batas tambahan: 3 blok bertabrakan dalam pemetaan XOR (blok 0,5,10).
    traces["xor_collision"]=[0,20,40]*200
    names=list(cfg["designs"])
    rows=[dict(workload=w,design=n,**simulate(t,n)) for w,t in traces.items() for n in names]
    write("results.csv",rows)
    counterexample=[0,16,32]*100
    write("a1_counterexample.csv",[dict(workload="0_16_32",design=n,**simulate(counterexample,n)) for n in names])
    detail=[]
    for seed in cfg["random_seeds"]:
        rng=random.Random(seed); trace=[rng.randrange(256) for _ in range(1000)]
        (OUT/f"random_seed_{seed}.txt").write_text("\n".join(map(str,trace))+"\n")
        for n in names: detail.append(dict(seed=seed,design=n,**simulate(trace,n)))
    write("random_multiseed.csv",detail)
    summary=[]
    for n in names:
        subset=[r for r in detail if r["design"]==n]
        row=dict(design=n,n=len(subset))
        for m in ("hit_rate","amat"):
            vals=[r[m] for r in subset]
            row.update({m+"_mean":round(statistics.mean(vals),6),m+"_sd_sample":round(statistics.stdev(vals),6)})
        summary.append(row)
    write("random_summary.csv",summary)
    sens=[]
    for w,t in traces.items():
        baseline=simulate(t,"2WAY_LRU")["amat"]
        for n in ("4WAY_LRU","2WAY_XOR"):
            for ht in cfg["sensitivity_hit_times"]:
                s=simulate(t,n,ht)
                sens.append(dict(workload=w,design=n,hit_time=ht,amat_before=baseline,amat_after=s["amat"],delta=round(s["amat"]-baseline,6)))
    write("sensitivity.csv",sens)
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    for metric,label in (("hit_rate","Hit rate (%)"),("amat","AMAT (siklus model)")):
        fig,ax=plt.subplots(figsize=(10,4.5)); x=np.arange(len(traces)); width=.16
        for i,n in enumerate(names):
            vals=[r[metric] for r in rows if r["design"]==n]
            ax.bar(x+(i-(len(names)-1)/2)*width,vals,width,label=n)
        ax.set_xticks(x,list(traces)); ax.set_ylabel(label); ax.legend(ncol=3,fontsize=8)
        ax.set_ylim(0,105 if metric=="hit_rate" else max(1,max(r["amat"] for r in rows)*1.12)); ax.spines[["top","right"]].set_visible(False)
        fig.tight_layout(); fig.savefig(OUT/(metric+".png"),dpi=180); plt.close(fig)
    print(f"{len(rows)} kombinasi; {len(detail)} pengujian random; {len(sens)} skenario sensitivitas")
if __name__=="__main__": main()
