#!/usr/bin/env python3
"""Analysis of the round-2 runs (pre-registered in REVISION.md).

E1: Delaunay graphs, solver seeds 1-3. Per graph, the mean over seeds; relative gap to
the best mean on that graph; paired Wilcoxon signed-rank test over graphs, Cascade
against each baseline, Holm-corrected over the baselines.
E2: the other instances, one seed; same statistics on single values.
Writes LaTeX tables to paper/tables/ when --tex is given.
"""
import argparse
import collections
import csv
import os

from scipy.stats import wilcoxon

LABEL = {"cascade": r"\textsc{Cascade}", "redumis": "ReduMIS", "fastvc": "FastVC", "infvc": "InfVC"}
ORDER = ["cascade", "redumis", "fastvc", "infvc"]


def load(path):
    runs = collections.defaultdict(lambda: collections.defaultdict(list))
    meta = {}
    for r in csv.DictReader(open(path)):
        meta[r["instance"]] = (r["family"], int(r["n"]))
        if r["size"]:
            runs[r["instance"]][r["solver"]].append(int(r["size"]))
    return runs, meta


def holm(ps):
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    adj, run = [0.0] * len(ps), 0.0
    for k, i in enumerate(order):
        run = max(run, min(1.0, (len(ps) - k) * ps[i]))
        adj[i] = run
    return adj


def compare(values, label):
    """values[inst][solver] = number; returns rows for each baseline."""
    insts = [i for i in values if all(s in values[i] for s in ORDER)]
    ref = {i: max(values[i].values()) for i in insts}
    gap = {s: [(ref[i] - values[i][s]) / ref[i] for i in insts] for s in ORDER}
    rows = []
    for s in ORDER[1:]:
        d = [a - b for a, b in zip(gap["cascade"], gap[s])]
        win, tie, loss = sum(x < 0 for x in d), sum(x == 0 for x in d), sum(x > 0 for x in d)
        p = 1.0 if all(x == 0 for x in d) else wilcoxon(gap["cascade"], gap[s], zero_method="zsplit").pvalue
        rows.append([s, len(insts), win, tie, loss, p])
    for r, q in zip(rows, holm([r[5] for r in rows])):
        r.append(q)
    print("\n%s: %d instances with all four solvers" % (label, len(insts)))
    for s in ORDER:
        g = gap[s]
        print("  %-8s mean gap %.4f%%  max %.4f%%  #best %d" % (s, 100 * sum(g) / len(g), 100 * max(g),
                                                               sum(x == 0 for x in g)))
    for s, n, w, t, l, p, q in rows:
        print("  Cascade vs %-8s win %2d tie %2d loss %2d  p=%.5f  p_holm=%.5f" % (s, w, t, l, p, q))
    return insts, gap, rows


def fmt_p(p):
    return "$<10^{-4}$" if p < 1e-4 else "%.4f" % p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--delaunay", default="results/round2_delaunay.csv")
    ap.add_argument("--main", default="results/round2_main.csv")
    ap.add_argument("--tex", action="store_true")
    a = ap.parse_args()

    if os.path.exists(a.delaunay):
        runs, meta = load(a.delaunay)
        means = {i: {s: sum(v) / len(v) for s, v in per.items()} for i, per in runs.items()}
        insts, gap, rows = compare(means, "E1 Delaunay (mean over seeds)")
        print("\n  per graph (mean over seeds; min-max):")
        for i in sorted(means, key=lambda x: (meta[x][1], x)):
            print("  %-14s " % i + "  ".join("%s=%.1f[%d-%d]" % (s, means[i][s], min(runs[i][s]), max(runs[i][s]))
                                              for s in ORDER if s in means[i]))
        if a.tex:
            L = [r"\begin{table}[htbp]", r"\centering",
                 r"\caption{Independent Delaunay graphs, all four solvers on the same machine, 60\,s, solver seeds 1--3: "
                 r"mean size over seeds (larger is better), best mean in bold. \texttt{del}$k$\texttt{\_s}$j$ is "
                 r"generator seed $j$ at $2^k$ points (seed 1 is the main-benchmark graph); \texttt{delaunay\_n}$k$ "
                 r"are the public DIMACS10 graphs. InfVC prints the cover size without the set, so its values are "
                 r"unverified.}",
                 r"\label{tab:r2delaunay}", r"\small", r"\fittable{\begin{tabular}{lrrrr}", r"\toprule",
                 "Graph & " + " & ".join(LABEL[s] for s in ORDER) + r" \\", r"\midrule"]
            for i in sorted(means, key=lambda x: (meta[x][1], x)):
                top = max(means[i].values())
                cells = []
                for s in ORDER:
                    v = means[i].get(s)
                    cells.append("--" if v is None else (r"\textbf{%.1f}" % v if v == top else "%.1f" % v))
                L.append(r"\texttt{%s} & " % i.replace("_", r"\_") + " & ".join(cells) + r" \\")
            L += [r"\midrule", "mean gap (\\%) & " + " & ".join("%.3f" % (100 * sum(gap[s]) / len(gap[s])) for s in ORDER) + r" \\",
                  r"\bottomrule", r"\end{tabular}}", r"\end{table}"]
            open("paper/tables/r2delaunay.tex", "w").write("\n".join(L) + "\n")

    if os.path.exists(a.main):
        runs, meta = load(a.main)
        if os.path.exists(a.delaunay):
            r1, m1 = load(a.delaunay)
            for i in ("del16", "del18", "del20"):
                if i in r1:
                    for s, v in r1[i].items():
                        runs[i][s] = v[:1]  # seed 1 only, as in the main benchmark
                    meta[i] = m1[i]
        vals = {i: {s: v[0] for s, v in per.items()} for i, per in runs.items()}
        insts, gap, rows = compare(vals, "E2 main benchmark (seed 1)")
        missing = [(i, s) for i in vals for s in ORDER if s not in vals[i]]
        print("  missing (no solution within cutoff):", missing)
        if a.tex:
            fam_order = ["geometric", "road", "social", "web", "bhoslib"]
            L = [r"\begin{table}[htbp]", r"\centering",
                 r"\caption{The 27 benchmark instances rerun with all four solvers on one machine, 60\,s, solver seed "
                 r"1 (larger is better; best in bold; -- no solution within the cutoff). InfVC values are "
                 r"unverified (cover size printed without the set).}",
                 r"\label{tab:r2main}", r"\footnotesize", r"\fittable{\begin{tabular}{llrrrr}", r"\toprule",
                 "Instance & Family & " + " & ".join(LABEL[s] for s in ORDER) + r" \\", r"\midrule"]
            last = None
            for i in sorted(vals, key=lambda x: (fam_order.index(meta[x][0]), meta[x][1])):
                if last and meta[i][0] != last:
                    L.append(r"\midrule")
                last = meta[i][0]
                top = max(vals[i].values())
                cells = ["--" if s not in vals[i] else (r"\textbf{%d}" % vals[i][s] if vals[i][s] == top else str(vals[i][s]))
                         for s in ORDER]
                L.append(r"\texttt{%s} & %s & " % (i, meta[i][0]) + " & ".join(cells) + r" \\")
            L += [r"\bottomrule", r"\end{tabular}}", r"\end{table}"]
            open("paper/tables/r2main.tex", "w").write("\n".join(L) + "\n")
            T = [r"\begin{table}[htbp]", r"\centering",
                 r"\caption{Paired Wilcoxon signed-rank tests of \textsc{Cascade} against each baseline on relative gaps "
                 r"to the best value, Holm-corrected over the three baselines. E1: the 18 Delaunay graphs, mean over "
                 r"three seeds (pre-registered primary test). E2: the 27-instance benchmark, seed 1.}",
                 r"\label{tab:r2tests}", r"\small", r"\fittable{\begin{tabular}{llrrrrr}", r"\toprule",
                 r"Set & Baseline & win & tie & loss & $p$ & $p_{\mathrm{Holm}}$ \\", r"\midrule"]
            open("paper/tables/r2tests_e2.part", "w").write("\n".join(
                "E2 & %s & %d & %d & %d & %s & %s \\\\" % (LABEL[s], w, t, l, fmt_p(p), fmt_p(q))
                for s, n, w, t, l, p, q in rows) + "\n")
            open("paper/tables/r2tests_head.part", "w").write("\n".join(T) + "\n")


if __name__ == "__main__":
    main()
