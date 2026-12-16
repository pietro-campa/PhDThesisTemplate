"""
Generate the FAKE figures and tables used by the template.

    python scripts/make_placeholders.py

Everything here is random data: it only exists so the template compiles
and shows what a finished thesis looks like. Replace the files in
ChapterN/figures and ChapterN/tables with your own output
(from Stata, R, Python, ...), keeping or updating the file names used
in the .tex files.

Requires: numpy, matplotlib
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
rng = np.random.default_rng(42)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 11,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.alpha": 0.3,
    "savefig.bbox": "tight",
    "savefig.dpi": 200,
})
COLORS = ["#1f4e79", "#c55a11", "#548235", "#7030a0"]
BINS = ["Poor", "Fair", "Good", "Very good"]


def out(chapter, kind, name):
    p = ROOT / f"Chapter{chapter}" / kind / name
    p.parent.mkdir(parents=True, exist_ok=True)
    return p


def save(fig, chapter, name):
    fig.savefig(out(chapter, "figures", name))
    plt.close(fig)


def stars(coef, se):
    t = abs(coef / se)
    return "***" if t > 2.58 else "**" if t > 1.96 else "*" if t > 1.645 else ""


def event_study(ax, effect=0.5, color=COLORS[0], pre=5, post=8):
    k = np.arange(-pre, post + 1)
    beta = np.where(k < 0, rng.normal(0, 0.05, k.size),
                    effect * (1 - np.exp(-(k + 1) / 3)) + rng.normal(0, 0.05, k.size))
    beta[k == -1] = 0
    se = np.where(k == -1, 0, 0.08 + 0.01 * np.abs(k))
    ax.axhline(0, color="black", lw=0.8)
    ax.axvline(-0.5, color="grey", ls="--", lw=0.8)
    ax.errorbar(k, beta, yerr=1.96 * se, fmt="o", color=color, capsize=3, ms=4)
    ax.set_xlabel("Periods relative to event")
    ax.set_ylabel("Estimate")


def lifecycle(ax, levels, slope=0.0, ylabel="Outcome"):
    age = np.arange(18, 31)
    for i, (lvl, lab) in enumerate(zip(levels, BINS)):
        y = lvl + slope * (len(levels) - i) * (age - 18) + rng.normal(0, 2, age.size).cumsum() * 0.3
        se = 3 + 0.3 * (age - 18)
        ax.plot(age, y, color=COLORS[i], label=lab, lw=1.8)
        ax.fill_between(age, y - 1.96 * se, y + 1.96 * se, color=COLORS[i], alpha=0.15)
    ax.set_xlabel("Age")
    ax.set_ylabel(ylabel)
    ax.legend(frameon=False, fontsize=9)


# --------------------------------------------------------------------- figures
def figures():
    # ---- Chapter 1
    x = rng.uniform(0, 100, 5000)
    y = 30 + 0.08 * x + rng.normal(0, 10, x.size)
    edges = np.quantile(x, np.linspace(0, 1, 21))
    idx = np.digitize(x, edges[1:-1])
    bx = [x[idx == b].mean() for b in range(20)]
    by = [y[idx == b].mean() for b in range(20)]
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.scatter(bx, by, color=COLORS[0], zorder=3)
    b1, b0 = np.polyfit(x, y, 1)
    ax.plot([0, 100], [b0, b0 + 100 * b1], color=COLORS[1], lw=1.5, label=f"Slope = {b1:.3f}")
    ax.set_xlabel("Lorem (percentile)")
    ax.set_ylabel("Ipsum (percentile)")
    ax.legend(frameon=False)
    save(fig, 1, "fig_binscatter.png")

    fig, ax = plt.subplots(figsize=(6.5, 4))
    event_study(ax, effect=0.6)
    save(fig, 1, "fig_eventstudy.pdf")

    fig, ax = plt.subplots(figsize=(4.5, 3.5))
    ax.hist(rng.normal(50, 15, 4000), bins=40, color=COLORS[0], alpha=0.8)
    ax.set_xlabel("Lorem")
    ax.set_ylabel("Frequency")
    save(fig, 1, "fig_hist_a.png")

    fig, ax = plt.subplots(figsize=(4.5, 3.5))
    ax.hist(rng.normal(0, 4, 4000), bins=40, color=COLORS[1], alpha=0.8)
    ax.set_xlabel("Lorem (residualized)")
    ax.set_ylabel("Frequency")
    save(fig, 1, "fig_hist_b.png")

    fig, ax = plt.subplots(figsize=(6.5, 4))
    dec = np.arange(1, 10)
    for i, lab in enumerate(["Bottom tercile", "Middle tercile", "Top tercile"]):
        me = 0.15 - 0.012 * dec - 0.02 * i + rng.normal(0, 0.005, dec.size)
        ax.errorbar(dec + (i - 1) * 0.15, me, yerr=0.03, fmt="o-", color=COLORS[i],
                    capsize=3, ms=4, label=lab)
    ax.axhline(0, color="black", lw=0.8)
    ax.set_xlabel("Decile of treatment distribution")
    ax.set_ylabel("Marginal effect")
    ax.legend(frameon=False)
    save(fig, 1, "fig_nonlinear.png")

    # ---- Chapter 2
    fig, ax = plt.subplots(figsize=(6.5, 4))
    lifecycle(ax, [560, 630, 710, 810], slope=0.6, ylabel="Score")
    save(fig, 2, "fig_lifecycle.pdf")

    m = rng.dirichlet(np.ones(4), 4) * 0.5 + np.eye(4) * 0.5
    m = m / m.sum(axis=1, keepdims=True)
    fig, ax = plt.subplots(figsize=(5, 4.3))
    im = ax.imshow(m, cmap="Blues", vmin=0, vmax=1)
    for i in range(4):
        for j in range(4):
            ax.text(j, i, f"{m[i, j]:.2f}", ha="center", va="center",
                    color="white" if m[i, j] > 0.5 else "black")
    ax.set_xticks(range(4), BINS)
    ax.set_yticks(range(4), BINS)
    ax.set_xlabel("Final bin")
    ax.set_ylabel("Initial bin")
    ax.grid(False)
    fig.colorbar(im, ax=ax, fraction=0.046)
    save(fig, 2, "fig_heatmap.pdf")

    fig, ax = plt.subplots(figsize=(4.5, 3.5))
    age = np.arange(18, 31)
    for i, (lvl, lab) in enumerate(zip([0.6, 0.9, 1.0, 1.0], BINS)):
        y = lvl * (1 - np.exp(-(age - 17) / 2.5)) + rng.normal(0, 0.01, age.size)
        ax.plot(age, y, color=COLORS[i], label=lab, lw=1.8)
        ax.fill_between(age, y - 0.04, y + 0.04, color=COLORS[i], alpha=0.15)
    ax.set_xlabel("Age")
    ax.set_ylabel("Share")
    ax.set_ylim(0, 1.1)
    ax.legend(frameon=False, fontsize=9)
    save(fig, 2, "fig_panel_a.pdf")

    fig, ax = plt.subplots(figsize=(4.5, 3.5))
    lifecycle(ax, [2000, 4000, 6000, 9000], slope=80, ylabel="Amount (USD)")
    save(fig, 2, "fig_panel_b.pdf")

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.hist(np.clip(rng.normal(660, 80, 6000), 300, 850), bins=50, color=COLORS[2], alpha=0.85)
    for c in (600, 660, 780):
        ax.axvline(c, color="black", ls="--", lw=0.8)
    ax.set_xlabel("Initial score")
    ax.set_ylabel("Frequency")
    save(fig, 2, "fig_appendix_hist.png")

    # ---- Chapter 3
    grid = (rng.random((30, 45)) < 0.25).astype(float)
    grid[rng.random(grid.shape) < 0.08] = np.nan  # "no data" cells
    fig, ax = plt.subplots(figsize=(8, 5.3))
    cmap = matplotlib.colormaps["Blues"].copy()
    cmap.set_bad("#dddddd")
    ax.imshow(grid, cmap=cmap, vmin=-0.3, vmax=1.2)
    ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_title("Fake map: treated (dark) vs. control (light) areas", fontsize=10)
    save(fig, 3, "fig_map.png")

    for i, eff in enumerate([0.4, -0.3, 0.2, 0.0], start=1):
        fig, ax = plt.subplots(figsize=(4.5, 3.3))
        event_study(ax, effect=eff, color=COLORS[i - 1])
        save(fig, 3, f"fig_event_{i}.pdf")

    fig, ax = plt.subplots(figsize=(6, 4))
    ages = np.arange(0, 19, 2)
    est = 0.5 - 0.025 * ages + rng.normal(0, 0.03, ages.size)
    ax.errorbar(ages, est, yerr=0.12, fmt="o", color=COLORS[0], capsize=3)
    ax.axhline(0, color="black", lw=0.8)
    ax.set_xlabel("Age at exposure")
    ax.set_ylabel("Estimate")
    save(fig, 3, "fig_het_age.pdf")


# ---------------------------------------------------------------------- tables
def reg_table(rows, ncols, footer, coef_sd=0.05, header=None):
    """Return an esttab-like LaTeX tabular with fake coefficients."""
    lines = [r"{", r"\def\sym#1{\ifmmode^{#1}\else\(^{#1}\)\fi}",
             rf"\begin{{tabular}}{{l*{{{ncols}}}{{c}}}}", r"\toprule"]
    if header:
        lines.append(" & " + " & ".join(header) + r" \\")
    lines.append(" & " + " & ".join(f"({j + 1})" for j in range(ncols)) + r" \\")
    lines.append(r"\midrule")
    for k, (name, present) in enumerate(rows):
        c_line, s_line = [name], [""]
        for j in range(ncols):
            if present(j):
                coef = rng.normal(0.08 if k == 0 else 0.03, coef_sd)
                se = abs(rng.normal(0.02, 0.008)) + 0.005
                c_line.append(f"{coef:.3f}\\sym{{{stars(coef, se)}}}")
                s_line.append(f"({se:.3f})")
            else:
                c_line.append(""); s_line.append("")
        lines.append(" & ".join(c_line) + r" \\")
        lines.append(" & ".join(s_line) + r" \\[0.3em]")
    lines.append(r"\midrule")
    for name, vals in footer:
        lines.append(name + " & " + " & ".join(vals) + r" \\")
    lines += [r"\bottomrule", r"\end{tabular}", r"}"]
    return "\n".join(lines) + "\n"


def write_table(chapter, name, text):
    out(chapter, "tables", name).write_text(text, encoding="utf-8")


def tables():
    # summary statistics
    vars_ = [("Lorem (USD)", 52000, 21000), ("Ipsum (USD)", 48000, 25000),
             ("Female", 0.49, 0.50), ("Age at entry", 18.4, 0.7),
             ("College degree", 0.31, 0.46), ("Group size", 142, 61)]
    rows = [r"\begin{tabular}{lcccc}", r"\toprule",
            r" & Mean & SD & Min & Max \\", r"\midrule"]
    for n, m, s in vars_:
        fmt = (lambda v: f"{v:,.0f}") if m > 100 else (lambda v: f"{v:.2f}")
        rows.append(f"{n} & {fmt(m)} & {fmt(s)} & {fmt(max(0, m - 2 * s))} & {fmt(m + 3 * s)} \\\\")
    rows += [r"\midrule", r"Observations & \multicolumn{4}{c}{345,834} \\", r"\bottomrule", r"\end{tabular}"]
    write_table(1, "summary_stats.tex", "\n".join(rows) + "\n")

    write_table(1, "main_results.tex", reg_table(
        [("Own Lorem", lambda j: True), ("Peers' Lorem", lambda j: j > 0)], 4,
        [("Observations", ["345,834", "345,791", "345,791", "345,791"]),
         ("Cohort FE", ["No", "No", "Yes", "Yes"]),
         ("Group FE", ["No", "No", "Yes", "Yes"]),
         ("Group time trend", ["No", "No", "No", "Yes"]),
         ("$R^2$", ["0.07", "0.07", "0.10", "0.10"])]))

    subs = ["All", "Female", "Male", "Low SES", "Mid SES", "High SES", "Urban", "Rural"]
    write_table(1, "heterogeneity_wide.tex", reg_table(
        [("Peers' Lorem", lambda j: True), ("Own Lorem", lambda j: True)], len(subs),
        [("Observations", [f"{rng.integers(40000, 345000):,}" for _ in subs]),
         ("Fixed effects", ["Yes"] * len(subs))], header=subs))

    rows = [r"{", r"\def\sym#1{\ifmmode^{#1}\else\(^{#1}\)\fi}",
            r"\begin{tabular}{lcc}", r"\toprule",
            r" & Coefficient & SE \\", r"\midrule"]
    for n in ["Female", "Birth weight", "Mother age at birth", "Father age at birth",
              "Parents' education", "Siblings", "Immigrant background"]:
        c, s = rng.normal(0, 0.01), abs(rng.normal(0.012, 0.003))
        rows.append(f"{n} & {c:.3f}\\sym{{{stars(c, s)}}} & ({s:.3f}) \\\\")
    rows += [r"\bottomrule", r"\end{tabular}", r"}"]
    write_table(1, "balance.tex", "\n".join(rows) + "\n")

    # chapter 2
    write_table(2, "regression.tex", reg_table(
        [("History (months)", lambda j: j == 0), ("Any history", lambda j: j == 1)], 2,
        [("Observations", ["24,512", "24,512"]), ("$R^2$", ["0.20", "0.10"])], coef_sd=0.5))

    # chapter 3
    rows = [r"\begin{tabular}{lccc}", r"\toprule",
            r" & Treated & Control & p-value \\", r"\midrule"]
    for n, m in [("Lorem", 0.62), ("Ipsum (USD)", 1840), ("Dolor", 0.13),
                 ("Sit amet", 31.2), ("Consectetur", 0.44)]:
        f = (lambda v: f"{v:,.0f}") if m > 100 else (lambda v: f"{v:.2f}")
        mc = m * rng.uniform(0.95, 1.05)
        rows.append(f"{n} & {f(m)} & {f(mc)} & {rng.uniform(0.1, 0.9):.2f} \\\\")
        rows.append(f" & [{f(m * 0.4)}] & [{f(mc * 0.4)}] & \\\\")
    rows += [r"\midrule", r"Individuals & 12,034 & 48,211 & \\", r"\bottomrule", r"\end{tabular}"]
    write_table(3, "descriptives.tex", "\n".join(rows) + "\n")

    write_table(3, "did_results.tex", reg_table(
        [("ATT", lambda j: True)], 5,
        [("Pre-treatment mean", [f"{rng.uniform(0.1, 0.9):.2f}" for _ in range(5)]),
         ("Observations", ["602,450"] * 5)],
        header=["Lorem", "Ipsum", "Dolor", "Sit", "Amet"], coef_sd=0.1))

    rows = [r"\begin{tabular}{llcc}", r"\toprule",
            r"Event & Region & Year & Units affected \\", r"\midrule"]
    names = ["Lorem", "Ipsum", "Dolor", "Sit", "Amet", "Consectetur", "Adipiscing", "Elit"]
    for n in names:
        rows.append(f"{n} Event & Region {rng.integers(1, 9)} & {rng.integers(2005, 2008)} & {rng.integers(5, 120)} \\\\")
    rows += [r"\bottomrule", r"\end{tabular}"]
    write_table(3, "event_list.tex", "\n".join(rows) + "\n")


if __name__ == "__main__":
    figures()
    tables()
    print("Placeholder figures and tables written.")
