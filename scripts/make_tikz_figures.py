"""Generate native pgfplots/TikZ code for the screening figures of the manuscript.

Usage: python scripts/make_tikz_figures.py results/screening paper_outputs/summary paper_outputs/tikz
(run `dmgsa-svm paper` first: it writes per_run.csv, summary.json and dmgsa_composition.csv)."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd

R = Path(sys.argv[1]); G = Path(sys.argv[2]); OUT = Path(sys.argv[3]); OUT.mkdir(parents=True, exist_ok=True)
DS = [("nsl_kdd", "NSL-KDD"), ("kdd99", "KDD CUP 99"), ("cicids2017", "CIC-IDS2017"), ("RT-IoT2022", "RT-IoT2022"),
      ("TON_IoT_network", "TON\\_IoT"), ("ASEADOS_SDN_IoT", "ASEADOS-SDN-IoT"), ("ML-EdgeIIoT", "Edge-IIoTset")]
M = ["DMGSA", "PcGSA", "GSA", "PSO", "BBA", "GWO", "GA", "WOA", "HHO", "SCA", "SSA", "DE", "CS", "FA"]
FOCUS = ["DMGSA", "PcGSA", "GSA", "GWO", "GA", "PSO"]
CN = {"DMGSA": "cDM", "PcGSA": "cPC", "GSA": "cGSA", "GWO": "cGWO", "GA": "cGA", "PSO": "cPSO"}
per_run = pd.read_csv(G / "per_run.csv")
summ = json.load(open(G / "summary.json"))
f3 = lambda v: f"{v:.4g}"

def coords(xs, ys):
    return " ".join(f"({f3(x)},{f3(y)})" for x, y in zip(xs, ys))

def step_coords(xs, ys):
    """Keep only change points of a step curve (plus the last point); draw with const plot."""
    xs, ys = list(xs), [round(float(y), 5) for y in ys]
    keep = [0] + [i for i in range(1, len(ys)) if ys[i] != ys[i - 1]]
    if keep[-1] != len(ys) - 1: keep.append(len(ys) - 1)
    return " ".join(f"({f3(xs[i])},{f3(ys[i])})" for i in keep)

def legend_entries():
    return ["DMGSA (proposed)", "PcGSA", "GSA", "GWO", "GA", "PSO", "other 8 wrappers"]

# ------------------------------------------------------------------ convergence
def convergence():
    L = [r"\begin{tikzpicture}", r"\begin{groupplot}[group style={group size=4 by 2, horizontal sep=1.15cm, vertical sep=1.15cm},",
         r"  paperaxis, width=0.262\textwidth, height=0.2\textwidth, xmin=0, xmax=100, xtick={0,50,100},",
         r"  scaled y ticks=false, yticklabel style={/pgf/number format/fixed, /pgf/number format/precision=3}]"]
    for k, (d, n) in enumerate(DS):
        c = pd.read_csv(R / d / "curves.csv").groupby(["method", "iteration"]).best_fitness.mean().unstack(0)
        lo = float(np.nanpercentile(c.values[5:], 2)) - 0.002; hi = float(c.values.max()) + 0.002
        opts = [f"title={{{n}}}", f"ymin={lo:.4f}", f"ymax={hi:.4f}"]
        if k >= 3: opts.append("xlabel={Iteration}")
        if k % 4 == 0: opts.append("ylabel={Best-so-far fitness}")
        if k == 0: opts.append("legend to name=convlegend, legend columns=1")
        L.append(r"\nextgroupplot[" + ", ".join(opts) + "]")
        first_grey = True
        for m in M:
            if m in FOCUS: continue
            fp = "" if (k == 0 and first_grey) else ", forget plot"
            L.append(rf"\addplot[cGrey, line width=0.45pt, const plot{fp}] coordinates {{{step_coords(c.index, c[m])}}};")
            first_grey = False
        order = FOCUS[::-1]
        for m in order:
            lw = "1.1pt" if m == "DMGSA" else "0.75pt"
            fp = "" if k == 0 else ", forget plot"
            L.append(rf"\addplot[{CN[m]}, line width={lw}, const plot{fp}] coordinates {{{step_coords(c.index, c[m])}}};")
        if k == 0:
            L.append(r"\legend{other 8 wrappers, PSO, GA, GWO, GSA, PcGSA, DMGSA (proposed)}")
    L.append(r"\nextgroupplot[group/empty plot]")
    L.append(r"\end{groupplot}")
    L.append(r"\node at ($(group c4r2.center)+(0,0)$) {\pgfplotslegendfromname{convlegend}};")
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)

# ------------------------------------------------------------------ ROC
def roc():
    grid = np.logspace(-3, 0, 90)
    L = [r"\begin{tikzpicture}", r"\begin{groupplot}[group style={group size=4 by 2, horizontal sep=0.95cm, vertical sep=1.15cm},",
         r"  paperaxis, width=0.27\textwidth, height=0.2\textwidth, xmode=log, xmin=1e-3, xmax=1, ymax=1.005,",
         r"  xtick={1e-3,1e-2,1e-1,1}, log basis x=10]"]
    for k, (d, n) in enumerate(DS):
        roc = json.load(open(R / d / "roc_run0.json"))
        opts = [f"title={{{n}}}", "ymin=0" if d == "nsl_kdd" else "ymin=0.5"]
        if k >= 3: opts.append("xlabel={False-positive rate (log)}")
        if k % 4 == 0: opts.append("ylabel={True-positive rate}")
        if k == 0: opts.append("legend to name=roclegend")
        L.append(r"\nextgroupplot[" + ", ".join(opts) + "]")
        first_grey = True
        def curve(m):
            r = roc[f"{m}|rbf"]; fpr = np.asarray(r["fpr"]); tpr = np.asarray(r["tpr"])
            ys = [tpr[fpr <= x].max() if np.any(fpr <= x) else 0.0 for x in grid]
            return step_coords(grid, ys)
        for m in M:
            if m in FOCUS: continue
            fp = "" if (k == 0 and first_grey) else ", forget plot"
            L.append(rf"\addplot[cGrey, line width=0.4pt, const plot{fp}] coordinates {{{curve(m)}}};")
            first_grey = False
        for m in FOCUS[::-1]:
            lw = "1.0pt" if m == "DMGSA" else "0.7pt"
            fp = "" if k == 0 else ", forget plot"
            L.append(rf"\addplot[{CN[m]}, line width={lw}, const plot{fp}] coordinates {{{curve(m)}}};")
        if k == 0:
            L.append(r"\legend{other 8 wrappers, PSO, GA, GWO, GSA, PcGSA, DMGSA (proposed)}")
    L += [r"\nextgroupplot[group/empty plot]", r"\end{groupplot}",
          r"\node at (group c4r2.center) {\pgfplotslegendfromname{roclegend}};", r"\end{tikzpicture}"]
    return "\n".join(L)

# ------------------------------------------------------------------ fold boxplots
def boxplots():
    L = [r"\begin{tikzpicture}", r"\begin{groupplot}[group style={group size=7 by 2, horizontal sep=0.62cm, vertical sep=0.25cm, x descriptions at=edge bottom},",
         r"  paperaxis, width=0.19\textwidth, height=0.24\textwidth, xmin=0.4, xmax=6.6, xtick={1,...,6},",
         r"  xticklabels={DMGSA,PcGSA,GSA,GWO,GA,PSO}, xticklabel style={rotate=90, font=\tiny}, xmajorgrids=false,",
         r"  boxplot/draw direction=y, scaled y ticks=false, yticklabel style={/pgf/number format/fixed}]"]
    for row, (met, lab) in enumerate([("dr", "Detection rate (\\%)"), ("fpr", "False-positive rate (\\%)")]):
        for k, (d, n) in enumerate(DS):
            f = pd.read_csv(R / d / "folds.csv"); f = f[f.kernel == "rbf"]
            opts = []
            if row == 0: opts.append(f"title={{{n}}}")
            if k == 0: opts.append(f"ylabel={{{lab}}}")
            L.append(r"\nextgroupplot[" + ", ".join(opts) + "]")
            for i, m in enumerate(FOCUS, 1):
                v = np.sort(f[f.method == m][met].values * 100)
                q1, med, q3 = np.percentile(v, [25, 50, 75]); iqr = q3 - q1
                lw = v[v >= q1 - 1.5 * iqr].min(); uw = v[v <= q3 + 1.5 * iqr].max()
                out = v[(v < lw) | (v > uw)]
                L.append(rf"\addplot[solid, boxplot prepared={{draw position={i}, median={med:.4g}, lower quartile={q1:.4g}, upper quartile={q3:.4g}, lower whisker={lw:.4g}, upper whisker={uw:.4g}, box extend=0.6}}, draw=cInk2, fill={CN[m]}, mark=o, mark size=0.8pt, mark options={{draw=cInk2, fill=none}}, line width=0.35pt] "
                         + ("coordinates {" + " ".join(f"(0,{x:.4g})" for x in out) + "};" if len(out) else "coordinates {};"))
    L += [r"\end{groupplot}", r"\end{tikzpicture}"]
    return "\n".join(L)

# ------------------------------------------------------------------ trade-off
def tradeoff():
    rt = summ["rt"]["mean"]; cv = summ["cv_acc"]["mean"]; auc = summ["ho_auc"]["mean"]
    L = [r"\begin{tikzpicture}", r"\begin{groupplot}[group style={group size=2 by 1, horizontal sep=1.6cm},",
         r"  paperaxis, width=0.44\textwidth, height=0.27\textwidth, xlabel={Mean runtime per run (s)}, xmin=10, xmax=140,",
         r"  scaled y ticks=false, yticklabel style={/pgf/number format/fixed, /pgf/number format/precision=2}]"]
    for vals, ylab in [(cv, "Mean CV accuracy (\\%)"), (auc, "Mean held-out AUC (\\%)")]:
        L.append(rf"\nextgroupplot[ylabel={{{ylab}}}]")
        for m in M:
            col = CN.get(m, "cInk2!60")
            size = "2.6pt" if m == "DMGSA" else "1.9pt"
            L.append(rf"\addplot[only marks, mark=*, mark size={size}, mark options={{fill={col}, draw=white, line width=0.5pt}}] coordinates {{({rt[m]:.3f},{vals[m]:.3f})}};")
            if m in CN or m in ("HHO", "CS"):
                anchor = "north west" if m == "GWO" else "south west"
                weight = r"\bfseries" if m == "DMGSA" else ""
                L.append(rf"\node[anchor={anchor}, font=\tiny{weight}, text=cInk, inner sep=1.5pt] at (axis cs:{rt[m]:.3f},{vals[m]:.3f}) {{{m}}};")
    L += [r"\end{groupplot}", r"\end{tikzpicture}"]
    return "\n".join(L)

# ------------------------------------------------------------------ composition + linear FPR
def composition():
    comp = pd.read_csv(G / "dmgsa_composition.csv").groupby("dataset")[["raw", "kpca", "D"]].mean()
    names = [n for _, n in DS]
    yl = ",".join("{" + n + "}" for n in names[::-1])
    raw = [comp.loc[d, "raw"] for d, _ in DS][::-1]; kp = [comp.loc[d, "kpca"] for d, _ in DS][::-1]
    Dd = [int(comp.loc[d, "D"]) for d, _ in DS][::-1]
    lin = per_run[per_run.kernel == "linear"].groupby(["dataset", "method"]).test_fpr.mean().unstack()
    L = [r"\begin{tikzpicture}",
         r"\begin{axis}[name=pa, paperaxis, xbar stacked, width=0.46\textwidth, height=0.3\textwidth, bar width=7pt,",
         r"  ytick={0,...,6}, yticklabels={" + yl + r"}, ymin=-0.6, ymax=6.6, xmin=0, xmax=48, ymajorgrids=false,",
         r"  xlabel={Columns kept by DMGSA (mean of two runs)}, title={(a) Composition of the selected subset},",
         r"  area legend, legend style={at={(0.98,0.98)}, anchor=north east, font=\tiny, draw=none, fill=white, fill opacity=0.85, text opacity=1}, legend cell align=left]"]
    L.append(r"\addplot[fill=cDM, draw=white] coordinates {" + " ".join(f"({v:.2f},{i})" for i, v in enumerate(raw)) + "};")
    L.append(r"\addplot[fill=cPC, draw=white] coordinates {" + " ".join(f"({v:.2f},{i})" for i, v in enumerate(kp)) + "};")
    L.append(r"\legend{raw attributes, kernel-PCA components}")
    for i, (a, b, Dv) in enumerate(zip(raw, kp, Dd)):
        L.append(rf"\node[anchor=west, font=\tiny, text=cInk] at (axis cs:{a + b + 0.6:.2f},{i}) {{{a + b:.1f}/{Dv}}};")
    L.append(r"\end{axis}")
    short = ["NSL", "KDD99", "CIC17", "RT-IoT", "TON", "ASEADOS", "Edge"]
    L += [r"\begin{axis}[at={(pa.east)}, anchor=west, xshift=1.3cm, paperaxis, ybar, width=0.5\textwidth, height=0.3\textwidth, bar width=4pt,",
          r"  xtick={0,...,6}, xticklabels={" + ",".join(short) + r"}, xticklabel style={font=\tiny}, xmin=-0.6, xmax=6.6, ymin=0, xmajorgrids=false,",
          r"  ylabel={Held-out FPR (\%), SVM-Linear}, title={(b) Linear-kernel false-positive rate},",
          r"  area legend, legend style={at={(0.02,0.97)}, anchor=north west, font=\tiny, draw=none}, legend cell align=left]"]
    for m in ["GSA", "PcGSA", "DMGSA"]:
        L.append(rf"\addplot[fill={CN[m]}, draw=white] coordinates {{" + " ".join(f"({i},{lin.loc[d, m]:.3f})" for i, (d, _) in enumerate(DS)) + "};")
    L += [r"\legend{GSA, PcGSA, DMGSA}", r"\end{axis}", r"\end{tikzpicture}"]
    return "\n".join(L)

# ------------------------------------------------------------------ head-to-head delta
def delta():
    rbf = per_run[per_run.kernel == "rbf"].groupby(["dataset", "method"])[["cv_accuracy", "test_accuracy", "test_fpr"]].mean()
    panels = [("(a) CV accuracy", [rbf.loc[(d, "DMGSA"), "cv_accuracy"] - rbf.loc[(d, "PcGSA"), "cv_accuracy"] for d, _ in DS]),
              ("(b) Held-out accuracy", [rbf.loc[(d, "DMGSA"), "test_accuracy"] - rbf.loc[(d, "PcGSA"), "test_accuracy"] for d, _ in DS]),
              ("(c) Held-out FPR reduction", [rbf.loc[(d, "PcGSA"), "test_fpr"] - rbf.loc[(d, "DMGSA"), "test_fpr"] for d, _ in DS])]
    names = [n for _, n in DS][::-1]
    L = [r"\begin{tikzpicture}", r"\begin{groupplot}[group style={group size=3 by 1, horizontal sep=0.35cm, y descriptions at=edge left},",
         r"  paperaxis, xbar, width=0.36\textwidth, height=0.3\textwidth, /pgf/bar width=7pt, /pgf/bar shift=0pt,",
         r"  ytick={0,...,6}, yticklabels={" + ",".join("{" + n + "}" for n in names) + r"}, ymin=-0.6, ymax=6.6, ymajorgrids=false,",
         r"  xlabel={percentage points}, extra x ticks={0}, extra x tick style={grid=major, grid style={cInk2, line width=0.6pt}, tick label style={opacity=0}}]"]
    for title, vals in panels:
        v = vals[::-1]; lim = max(abs(x) for x in v) * 1.45
        L.append(rf"\nextgroupplot[title={{{title}}}, xmin={-lim:.3f}, xmax={lim:.3f}]")
        for i, x in enumerate(v):
            col = "cDM" if x >= 0 else "cPC"
            L.append(rf"\addplot[fill={col}, draw=none] coordinates {{({x:.3f},{i})}};")
            anchor = "west" if x >= 0 else "east"
            L.append(rf"\node[anchor={anchor}, font=\tiny, text=cInk, inner sep=1.5pt] at (axis cs:{x:.3f},{i}) {{{x:+.2f}}};")
    L += [r"\end{groupplot}",
          r"\node[anchor=north, font=\scriptsize] at ($(group c2r1.south)+(0,-0.9cm)$) {\tikz{\fill[cDM] (0,0) rectangle (0.3,0.2);}~favours DMGSA \qquad \tikz{\fill[cPC] (0,0) rectangle (0.3,0.2);}~favours PcGSA};",
          r"\end{tikzpicture}"]
    return "\n".join(L)

# ------------------------------------------------------------------ critical-difference diagrams
def cd_panel(ranks, title, y0, CD):
    items = sorted(ranks.items(), key=lambda kv: kv[1]); k = len(items)
    sx = lambda r: (r - 1) * 0.95          # cm per rank
    L = [rf"\node[anchor=west, font=\scriptsize\bfseries] at (-2.6,{y0 + 1.05:.2f}) {{{title}}};",
         rf"\draw[cInk, line width=0.5pt] (0,{y0}) -- ({sx(k):.3f},{y0});"]
    for t in range(1, k + 1):
        L.append(rf"\draw[cInk, line width=0.5pt] ({sx(t):.3f},{y0}) -- ({sx(t):.3f},{y0 + 0.12:.2f}) node[above, font=\tiny, text=cInk2] {{{t}}};")
    L.append(rf"\draw[cRed, line width=1pt, |-|] (0,{y0 + 0.75:.2f}) -- ({sx(1 + CD):.3f},{y0 + 0.75:.2f}) node[right, font=\tiny, text=cInk] {{CD = {CD:.2f} (Nemenyi, $\alpha=0.05$)}};")
    half = (k + 1) // 2
    for i, (m, r) in enumerate(items):
        left = i < half
        yy = y0 - 0.35 - 0.3 * (i if left else (k - 1 - i))
        xt = -0.4 if left else sx(k) + 0.4
        col = CN.get(m, "cInk2")
        lab = rf"\textbf{{{m} ({r:.2f})}}" if m == "DMGSA" else f"{m} ({r:.2f})"
        L.append(rf"\draw[{col}, line width=0.5pt] ({sx(r):.3f},{y0}) |- ({xt:.3f},{yy:.3f}) node[{'left' if left else 'right'}, font=\tiny, text=cInk] {{{lab}}};")
    rs = [r for _, r in items]; cl = []
    for i in range(k):
        j = max(jj for jj in range(i, k) if rs[jj] - rs[i] <= CD)
        if j > i and not any(a <= i and j <= b for a, b in cl): cl.append((i, j))
    for q, (i, j) in enumerate(cl[:4]):
        yy = y0 - 0.12 - 0.09 * q
        L.append(rf"\draw[cInk, line width=1.1pt, line cap=round] ({sx(rs[i]) - 0.05:.3f},{yy:.3f}) -- ({sx(rs[j]) + 0.05:.3f},{yy:.3f});")
    return L

def cd():
    CD = summ["CD"]
    L = [r"\begin{tikzpicture}"]
    for j, (key, title) in enumerate([("cv_acc", "(a) Cross-validated accuracy, SVM-RBF"), ("ho_auc", "(b) Held-out AUC, SVM-RBF"),
                                      ("ho_acc", "(c) Held-out accuracy, SVM-RBF")]):
        L += cd_panel(summ[key]["rank"], title, -j * 3.6, CD)
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)

for name, fn in [("convergence", convergence), ("roc", roc), ("boxplots", boxplots), ("tradeoff", tradeoff),
                 ("composition", composition), ("delta", delta), ("cd", cd)]:
    (OUT / f"fig_{name}.tex").write_text(fn() + "\n")
    print(name, len((OUT / f"fig_{name}.tex").read_text()) // 1024, "KB")

# ================================================================== figures restored from the earlier draft
SHORTDS = {"nsl_kdd": "NSL-KDD", "kdd99": "KDD CUP 99", "cicids2017": "CIC-IDS2017", "RT-IoT2022": "RT-IoT2022",
           "TON_IoT_network": "TON\\_IoT", "ASEADOS_SDN_IoT": "ASEADOS-SDN-IoT", "ML-EdgeIIoT": "Edge-IIoTset"}

def heatmap():
    """CV accuracy of every method on every dataset; shade = rank within the dataset (darker = better)."""
    rbf = per_run[per_run.kernel == "rbf"].groupby(["dataset", "method"]).cv_accuracy.mean().unstack()[M]
    cw, ch = 0.92, 0.5                          # cell width / height (cm)
    L = [r"\begin{tikzpicture}[x=1cm, y=1cm, font=\sffamily\tiny]"]
    for r, (d, n) in enumerate(DS):
        vals = rbf.loc[d]; ranks = vals.round(4).rank(ascending=False)
        best = vals.max()
        y = -r * ch
        L.append(rf"\node[anchor=east, font=\sffamily\scriptsize] at (-0.08,{y:.3f}) {{{n}}};")
        for c, m in enumerate(M):
            rk = ranks[m]; shade = int(round(6 + 86 * (14 - rk) / 13))      # 6%..92% of the DMGSA blue
            txt = "white" if shade >= 55 else "cInk"
            v = f"{vals[m]:.2f}"
            if abs(vals[m] - best) < 1e-9: v = r"\textbf{" + v + "}"
            L.append(rf"\fill[cDM!{shade}] ({c * cw:.3f},{y - ch / 2:.3f}) rectangle ++({cw - 0.03:.3f},{ch - 0.03:.3f});")
            L.append(rf"\node[text={txt}] at ({c * cw + (cw - 0.03) / 2:.3f},{y - 0.015:.3f}) {{{v}}};")
    ybot = -(len(DS) - 1) * ch - ch / 2
    for c, m in enumerate(M):
        lab = r"\textbf{" + m + "}" if m == "DMGSA" else m
        L.append(rf"\node[anchor=north, font=\sffamily\scriptsize] at ({c * cw + (cw - 0.03) / 2:.3f},{ybot - 0.05:.3f}) {{{lab}}};")
    # colour key
    kx = len(M) * cw + 0.25
    for i in range(14):
        shade = int(round(6 + 86 * (13 - i) / 13))
        L.append(rf"\fill[cDM!{shade}] ({kx:.3f},{-i * 0.25 + 0.2:.3f}) rectangle ++(0.3,0.24);")
    L.append(rf"\node[anchor=west, font=\sffamily\tiny] at ({kx + 0.35:.3f},{0.32:.3f}) {{rank 1}};")
    L.append(rf"\node[anchor=west, font=\sffamily\tiny] at ({kx + 0.35:.3f},{-13 * 0.25 + 0.32:.3f}) {{rank 14}};")
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)

def runtime_per_dataset():
    rt = per_run[per_run.kernel == "rbf"].groupby(["dataset", "method"]).runtime.mean().unstack()[M]
    L = [r"\begin{tikzpicture}", r"\begin{groupplot}[group style={group size=4 by 2, horizontal sep=0.95cm, vertical sep=1.5cm},",
         r"  paperaxis, width=0.27\textwidth, height=0.2\textwidth, ybar, /pgf/bar width=3.2pt, /pgf/bar shift=0pt,",
         r"  xmin=-0.7, xmax=13.7, ymin=0, xtick={0,...,13}, xticklabels={" + ",".join(M) + r"},",
         r"  xticklabel style={rotate=90, font=\tiny, anchor=east, inner sep=1pt}, xmajorgrids=false, enlarge y limits={upper, value=0.08}]"]
    for k, (d, n) in enumerate(DS):
        opts = [f"title={{{n}}}"]
        if k % 4 == 0: opts.append("ylabel={Runtime (s)}")
        L.append(r"\nextgroupplot[" + ", ".join(opts) + "]")
        for i, m in enumerate(M):
            col = CN.get(m, "cInk2!45")
            L.append(rf"\addplot[fill={col}, draw=none] coordinates {{({i},{rt.loc[d, m]:.2f})}};")
    L += [r"\nextgroupplot[group/empty plot]", r"\end{groupplot}",
          r"\node[align=left, font=\tiny, text=cInk] at (group c4r2.center) {\tikz{\fill[cDM] (0,0) rectangle (0.25,0.15);} DMGSA \quad \tikz{\fill[cPC] (0,0) rectangle (0.25,0.15);} PcGSA\\[1pt]"
          r"\tikz{\fill[cGSA] (0,0) rectangle (0.25,0.15);} GSA \quad \tikz{\fill[cGWO] (0,0) rectangle (0.25,0.15);} GWO\\[1pt]"
          r"\tikz{\fill[cGA] (0,0) rectangle (0.25,0.15);} GA \quad \tikz{\fill[cPSO] (0,0) rectangle (0.25,0.15);} PSO\\[1pt]"
          r"\tikz{\fill[cInk2!45] (0,0) rectangle (0.25,0.15);} other 8 wrappers};",
          r"\end{tikzpicture}"]
    return "\n".join(L)

def overall_rank():
    keys = ["cv_acc", "ho_acc", "ho_dr", "ho_fpr", "ho_f1", "ho_auc"]       # same six measures as Table 17
    ov = {m: float(np.mean([summ[k]["rank"][m] for k in keys])) for m in M}
    order = sorted(ov, key=lambda m: ov[m])            # best first
    names = order[::-1]                                # bottom-to-top in the plot
    L = [r"\begin{tikzpicture}", r"\begin{axis}[paperaxis, xbar, width=0.9\columnwidth, height=0.85\columnwidth, /pgf/bar width=7pt, /pgf/bar shift=0pt,",
         r"  ytick={0,...,13}, yticklabels={" + ",".join(names) + r"}, ymin=-0.7, ymax=13.7, xmin=0, xmax=13, ymajorgrids=false,",
         r"  yticklabel style={font=\tiny}, xlabel={Overall rank (mean of six measures; lower is better)}]"]
    for i, m in enumerate(names):
        col = CN.get(m, "cInk2!45")
        L.append(rf"\addplot[fill={col}, draw=none] coordinates {{({ov[m]:.3f},{i})}};")
        w = r"\bfseries" if m == "DMGSA" else ""
        L.append(rf"\node[anchor=west, font=\tiny{w}, inner sep=1.5pt] at (axis cs:{ov[m]:.3f},{i}) {{{ov[m]:.2f}}};")
    L += [r"\end{axis}", r"\end{tikzpicture}"]
    return "\n".join(L)

for name, fn in [("heatmap", heatmap), ("runtime_ds", runtime_per_dataset), ("overall", overall_rank)]:
    (OUT / f"fig_{name}.tex").write_text(fn() + "\n")
    print(name, len((OUT / f"fig_{name}.tex").read_text()) // 1024, "KB")
