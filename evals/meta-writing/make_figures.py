"""Draw the figure-input fixtures from fixtures/data/stream_chemistry.csv.
Usage: python3 evals/meta-writing/make_figures.py   (needs matplotlib)"""
import csv, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
H = pathlib.Path(__file__).resolve().parent
rows = list(csv.DictReader(open(H / "fixtures/data/stream_chemistry.csv")))
out = H / "fixtures-figures/data"
d = [float(r["distance_km"]) for r in rows]
ph = [float(r["pH"]) for r in rows]
fe = [float(r["Fe_mg_L"]) for r in rows]
asv = [None if r["As_ug_L"] == "NA" else float(r["As_ug_L"]) for r in rows]

fig, ax = plt.subplots(3, 1, figsize=(5, 8), sharex=True)
ax[0].plot(d, ph, "o-k"); ax[0].set_ylabel("pH"); ax[0].set_ylim(2.5, 7.5)
ax[1].semilogy(d, fe, "s-k"); ax[1].set_ylabel("Fe")  # unit deliberately omitted
dd = [x for x, a in zip(d, asv) if a is not None]; aa = [a for a in asv if a is not None]
ax[2].semilogy(dd, aa, "^-k"); ax[2].axhline(50, ls="--", c="grey")
ax[2].set_ylabel("As (µg/L)"); ax[2].set_xlabel("Distance downstream (km)")
for a, l in zip(ax, "abc"):
    a.text(0.02, 0.88, f"({l})", transform=a.transAxes); a.grid(alpha=0.3, which="both")
fig.tight_layout(); fig.savefig(out / "figure1.png", dpi=150)

fig, a = plt.subplots(figsize=(5, 4.5))
for r, f_, x in zip(rows, fe, asv):
    if x is None: continue
    a.loglog(f_, x, "ok"); a.annotate(r["site"], (f_, x), textcoords="offset points", xytext=(5, 4))
a.set_xlabel("Dissolved Fe (mg/L)"); a.set_ylabel("Dissolved As (µg/L)"); a.grid(alpha=0.3, which="both")
fig.tight_layout(); fig.savefig(out / "figure2.png", dpi=150)

fig, a = plt.subplots(figsize=(5.5, 2.2)); a.axis("off")
cells = [["pH", "3.1", "6.8", "5.05"], ["SO$_4$ (mg/L)", "240", "1850", "850"],
         ["Fe (mg/L)", "0.4", "98.0", "7.9"], ["As (µg/L)$^a$", "6", "312", "27"]]
t = a.table(cellText=cells, colLabels=["Variable", "Min", "Max", "Median"], loc="center", cellLoc="center")
t.scale(1, 1.4)
a.set_title("Table 1. Dissolved constituents along the stream (n = 8 sites)", fontsize=9)
a.text(0, 0.02, "$^a$ n = 7; As at S4 not available.", fontsize=8, transform=a.transAxes)
fig.savefig(out / "table1.png", dpi=150, bbox_inches="tight")
