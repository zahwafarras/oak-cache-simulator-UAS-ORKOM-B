"""Menjalankan semua desain pada semua workload; menulis results/*.csv dan grafik."""
import csv, json
from pathlib import Path
Path("results").mkdir(exist_ok=True)
from cache_sim import Cache, load_trace

cfg = json.load(open("config.json"))
rows = []
for w in cfg["workloads"]:
    trace = load_trace(f"workloads/{w}.txt")
    for name, d in cfg["designs"].items():
        ht = cfg["hit_time"]["DM" if d["ways"] == 1 else "2WAY"]
        c = Cache(cfg["num_blocks"], cfg["block_size"], d["ways"], d["policy"],
                  ht, cfg["miss_penalty"])
        c.run(trace); s = c.stats
        rows.append(dict(workload=w, design=name, accesses=s.accesses, hits=s.hits,
            misses=s.misses, compulsory=s.compulsory, non_compulsory=s.non_compulsory,
            evictions=s.evictions, hit_rate=round(100*s.hit_rate, 2),
            amat=round(s.amat, 3), comparators=c.tag_comparators))
with open("results/results.csv", "w", newline="") as f:
    wr = csv.DictWriter(f, fieldnames=rows[0].keys()); wr.writeheader(); wr.writerows(rows)

# Sensitivitas: berapa hit time 2-way yang masih menguntungkan terhadap DM (hit time DM = 1.0)?
sens = []
for w in cfg["workloads"]:
    trace = load_trace(f"workloads/{w}.txt")
    base = Cache(cfg["num_blocks"], cfg["block_size"], 1, "LRU", cfg["hit_time"]["DM"], cfg["miss_penalty"])
    base.run(trace)
    for ht in cfg["hit_time_2way_sensitivity"]:
        c = Cache(cfg["num_blocks"], cfg["block_size"], 2, "LRU", ht, cfg["miss_penalty"])
        c.run(trace)
        sens.append(dict(workload=w, hit_time_2way=ht, amat_dm=round(base.stats.amat,3),
                         amat_2way=round(c.stats.amat,3),
                         lebih_baik="2-way" if c.stats.amat < base.stats.amat else
                                    ("sama" if abs(c.stats.amat-base.stats.amat)<1e-9 else "DM")))
with open("results/sensitivity.csv", "w", newline="") as f:
    wr = csv.DictWriter(f, fieldnames=sens[0].keys()); wr.writeheader(); wr.writerows(sens)

import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
ws = cfg["workloads"]; ds = list(cfg["designs"])
col = {"DM": "#7A8CA3", "2WAY_LRU": "#1F6F5C", "2WAY_FIFO": "#D98E04"}
for metric, ylabel, fn in [("hit_rate", "Hit rate (%)", "hit_rate.png"),
                           ("amat", "AMAT (siklus model)", "amat.png")]:
    fig, ax = plt.subplots(figsize=(8, 4.2)); x = np.arange(len(ws)); wd = 0.26
    for i, d in enumerate(ds):
        v = [next(r[metric] for r in rows if r["workload"]==w and r["design"]==d) for w in ws]
        b = ax.bar(x + (i-1)*wd, v, wd, label=d, color=col[d])
        ax.bar_label(b, fmt="%.1f", fontsize=7, padding=2)
    ax.set_xticks(x); ax.set_xticklabels(ws); ax.set_ylabel(ylabel); ax.legend(frameon=False)
    ax.spines[["top","right"]].set_visible(False); fig.tight_layout()
    fig.savefig(f"results/{fn}", dpi=180); plt.close(fig)

# Diagram blok
from matplotlib.patches import FancyBboxPatch
fig, ax = plt.subplots(figsize=(9, 3.6)); ax.axis("off"); ax.set_xlim(0, 18); ax.set_ylim(0, 7)
def box(x, y, w, h, t, c):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.1", fc=c, ec="#333", lw=1.2))
    ax.text(x+w/2, y+h/2, t, ha="center", va="center", fontsize=8)
box(0.2, 2.5, 3, 2, "CPU /\nTrace Generator\n(alamat byte)", "#E8EEF4")
box(4.6, 2.5, 3.4, 2, "Cache Controller\nsplit: Tag | Index | Offset\ncari tag di set", "#DDEFE9")
box(9.6, 4.3, 4.2, 2, "Direct-Mapped\n8 set x 1 way\n1 pembanding tag", "#E8EEF4")
box(9.6, 0.7, 4.2, 2, "2-Way Set Associative\n4 set x 2 way (LRU/FIFO)\n2 pembanding tag", "#DDEFE9")
box(15.0, 2.5, 2.8, 2, "Main Memory\n(saat miss:\npenalty 10 siklus)", "#FBEBC8")
def arrow(a, b): ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="->", lw=1.3))
arrow((3.4, 3.5), (4.5, 3.5)); arrow((8.1, 3.9), (9.5, 5.2)); arrow((8.1, 3.1), (9.5, 1.8))
arrow((13.9, 5.2), (15.3, 4.4)); arrow((13.9, 1.8), (15.3, 2.6))
ax.text(6.3, 1.2, "dua desain dibandingkan\npada trace yang sama", fontsize=7, style="italic", ha="center")
fig.tight_layout(); fig.savefig("results/block_diagram.png", dpi=180); plt.close(fig)
