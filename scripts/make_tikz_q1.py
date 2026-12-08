"""pgfplots/TikZ code for the three figures of the confirmatory study, ablation and sensitivity analysis.
Usage: python scripts/make_tikz_q1.py <folder with runlevel_*.csv> <output folder>"""
import sys
from pathlib import Path
import numpy as np, pandas as pd
S = Path(sys.argv[1]); OUT = Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)
DS = [("nsl_kdd","NSL-KDD"),("kdd99","KDD CUP 99"),("cicids2017","CIC-IDS2017"),("RT-IoT2022","RT-IoT2022"),
      ("TON_IoT_network","TON\\_IoT"),("ASEADOS_SDN_IoT","ASEADOS-SDN-IoT"),("ML-EdgeIIoT","Edge-IIoTset")]
M4 = ["DMGSA","PcGSA","GWO","GA"]; CN = {"DMGSA":"cDM","PcGSA":"cPC","GWO":"cGWO","GA":"cGA"}
f = lambda v: f"{v:.4g}"

def box_stats(v):
    v = np.sort(np.asarray(v, float)); q1, med, q3 = np.percentile(v, [25, 50, 75]); iqr = q3 - q1
    lw = v[v >= q1 - 1.5*iqr].min(); uw = v[v <= q3 + 1.5*iqr].max()
    out = v[(v < lw) | (v > uw)]
    return med, q1, q3, lw, uw, out

def tenruns():
    """One row of seven panels per measure (Figure 5 colours and box style), shared legend below."""
    R = pd.read_csv(S/"runlevel_main.csv"); R = R[R.kernel=="rbf"]
    L = []
    groups = [("cv_accuracy", "CV accuracy (\\%)", "cvbox"), ("test_accuracy", "Held-out accuracy (\\%)", "hobox")]
    for b, (meas, lab, name) in enumerate(groups):
        if b: L += [r"", r"\vspace{0.25cm}", r""]
        L += [r"\begin{tikzpicture}", rf"\begin{{groupplot}}[group style={{group name={name}, group size=7 by 1, horizontal sep=0.72cm}},",
              r"  paperaxis, scale only axis, width=1.72cm, height=2.5cm, xmin=0.4, xmax=4.6, xtick=\empty, xmajorgrids=false, title style={at={(0.5,1)}, anchor=south, yshift=2pt},",
              r"  boxplot/draw direction=y, scaled y ticks=false, yticklabel style={/pgf/number format/fixed, /pgf/number format/precision=1}]"]
        for k, (d, n) in enumerate(DS):
            x = R[R.dataset==d]; vals = [x[x.method==m][meas].values for m in M4]
            allv = np.concatenate(vals); pad = max(0.1, 0.06*(allv.max()-allv.min()))
            opts = ["clip=false", f"ymin={allv.min()-pad:.3f}", f"ymax={allv.max()+pad:.3f}"]
            if k == 0: opts.append(f"ylabel={{{lab}}}")
            if k == 0 and b == len(groups)-1: opts.append("legend to name=tenrunslegend, legend columns=4, legend style={/tikz/every even column/.append style={column sep=8pt}}")
            L.append(r"\nextgroupplot[" + ", ".join(opts) + "]")
            L.append(rf"\node[anchor=base, font=\scriptsize\bfseries, text=cInk, inner sep=0pt] at (rel axis cs:0.5,1.07) {{{n}}};")
            if k == 0 and b == len(groups)-1:
                for m, t in zip(M4, ["DMGSA (proposed)", "PcGSA", "GWO", "GA"]):
                    L.append(rf"\addlegendimage{{area legend, draw=cInk2, fill={CN[m]}, line width=0.35pt}}\addlegendentry{{{t}}}")
            for i, (m, v) in enumerate(zip(M4, vals), start=1):
                med, q1, q3, lw, uw, out = box_stats(v)
                L.append(rf"\addplot[solid, forget plot, boxplot prepared={{draw position={i}, median={f(med)}, lower quartile={f(q1)}, upper quartile={f(q3)}, lower whisker={f(lw)}, upper whisker={f(uw)}, box extend=0.6}}, draw=cInk2, fill={CN[m]}, mark=o, mark size=0.8pt, mark options={{draw=cInk2, fill=none}}, line width=0.35pt] "
                         + ("coordinates {" + " ".join(f"(0,{f(o)})" for o in out) + "};" if len(out) else "coordinates {};"))
        L.append(r"\end{groupplot}")
        short = lab.replace(" (\\%)", "")
        L.append(rf"\node[anchor=south west, font=\scriptsize\bfseries, text=cInk] at ($({name} c1r1.north west)+(-0.9cm,0.45cm)$) {{({'ab'[b]}) {short}}};")
        if b == len(groups)-1:
            L.append(r"\node[anchor=north] at ($(hobox c4r1.south)+(0,-0.25cm)$) {\pgfplotslegendfromname{tenrunslegend}};")
        L.append(r"\end{tikzpicture}")
    return "\n".join(L)

VAR = [("views:PcMGSA","w/o raw view (kPCA only)"),("views:MGSA","w/o kPCA view (raw only)"),("noprior","w/o MI prior"),
       ("noobl","w/o opposition init."),("nomem","w/o memory term ($c=0$)"),("sigmoid","S-shaped transfer"),
       ("nols","w/o local search"),("norestart","w/o restart")]
def ablation():
    A = pd.read_csv(S/"runlevel_ablation.csv"); A = A[A.kernel=="rbf"]
    full = A[A.variant=="full"].set_index(["dataset","seed"])
    n = len(VAR); L = [r"\begin{tikzpicture}",
         r"\begin{axis}[paperaxis, xbar, width=0.9\columnwidth, height=0.62\columnwidth, /pgf/bar width=6pt, /pgf/bar shift=0pt,",
         f"  ytick={{0,...,{n-1}}}, yticklabels={{{','.join('{'+l+'}' for _, l in VAR[::-1])}}}, ymin=-0.6, ymax={n-0.4}, ymajorgrids=false,",
         r"  y tick label style={font=\tiny}, xlabel={Change in CV accuracy vs full DMGSA (points)}, xmin=-2.45, xmax=0.35,",
         r"  extra x ticks={0}, extra x tick style={grid=major, grid style={cInk2, line width=0.6pt}, tick label style={opacity=0}},",
         r"  legend style={at={(0.5,-0.3)}, anchor=north, legend columns=2, /tikz/every even column/.append style={column sep=6pt}}]"]
    for j, (v, lab) in enumerate(VAR[::-1]):
        x = A[A.variant==v].set_index(["dataset","seed"]); c = x.index.intersection(full.index)
        d = (x.loc[c,"cv_accuracy"]-full.loc[c,"cv_accuracy"]).groupby(level=0).mean(); m = d.mean()
        col = "cRed" if m < 0 else "cDM"
        L.append(rf"\addplot[fill={col}!80, draw=none, forget plot] coordinates {{({f(m)},{j})}};")
        L.append(rf"\addplot[only marks, mark=*, mark size=1.1pt, cInk, fill opacity=0.7, draw opacity=0.7, forget plot] coordinates {{{' '.join(f'({f(t)},{j})' for t in d.values)}}};")
    L.append(r"\addlegendimage{only marks, mark=*, mark size=1.1pt, cInk}\addlegendentry{one dataset (mean of 5 runs)}")
    L.append(r"\addlegendimage{area legend, fill=cRed!80, draw=none}\addlegendentry{mean over datasets}")
    L += [r"\end{axis}", r"\end{tikzpicture}"]
    return "\n".join(L)

def sensitivity():
    T = pd.read_csv(S/"runlevel_sensitivity.csv"); T = T[T.kernel=="rbf"]
    Mn = T.groupby(["dataset","setting"]).cv_accuracy.mean()
    PAR = [("$w$ (accuracy weight)",[("w090","0.90"),("default","0.95"),("w099","0.99")]),
           ("$c$ (memory coefficient)",[("c05","0.5"),("default","1.0"),("c20","2.0")]),
           ("$\\beta$ (MI init.\\ bias)",[("b04","0.4"),("default","0.8"),("b10","1.0")])]
    D3 = [("nsl_kdd","NSL-KDD","cDM","*"),("cicids2017","CIC-IDS2017","cPC","square*"),("ML-EdgeIIoT","Edge-IIoTset","cGSA","triangle*")]
    L = [r"\begin{tikzpicture}",
         r"\begin{groupplot}[group style={group size=3 by 1, horizontal sep=1.2cm}, paperaxis, width=0.34\textwidth, height=0.24\textwidth,",
         r"  xmin=-0.3, xmax=2.3, xtick={0,1,2}, ymin=-0.6, ymax=0.3, yticklabel style={/pgf/number format/fixed, /pgf/number format/precision=1},",
         r"  extra y ticks={0}, extra y tick style={grid=major, grid style={cInk2, line width=0.6pt}, tick label style={opacity=0}}]"]
    for k, (pn, sets) in enumerate(PAR):
        opts = [f"xticklabels={{{','.join(v for _, v in sets)}}}", f"xlabel={{{pn}}}"]
        if k == 0: opts.append("ylabel={$\\Delta$ CV accuracy (points)}")
        if k == 2: opts.append("legend style={at={(0.98,0.03)}, anchor=south east}")
        L.append(r"\nextgroupplot[" + ", ".join(opts) + "]")
        for d, nm, col, mk in D3:
            ys = [Mn[(d, s)] - Mn[(d, "default")] for s, _ in sets]
            L.append(rf"\addplot[{col}, line width=0.9pt, mark={mk}, mark size=1.4pt] coordinates {{{' '.join(f'({i},{f(y)})' for i, y in enumerate(ys))}}};")
            if k == 2: L.append(rf"\addlegendentry{{{nm}}}")
    L += [r"\end{groupplot}", r"\end{tikzpicture}"]
    return "\n".join(L)

for name, fn in [("tenruns", tenruns), ("ablation", ablation), ("sensitivity", sensitivity)]:
    (OUT/f"fig_{name}.tex").write_text(fn() + "\n")
print("ok")
