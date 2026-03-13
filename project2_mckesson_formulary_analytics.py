"""
McKesson Canada Project 2: Hospital Formulary Adherence & High-Alert Medication Analytics
XmR (formulary adherence rate) + p-chart (high-alert prescribing error rate)
Author: Nicholas Steven | github.com/nicholasstevenr
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BLUE   = "#1F4E79"
ORANGE = "#E36C09"
TEAL   = "#00B0A8"
RED    = "#C00000"
LGREY  = "#F2F2F2"

np.random.seed(65)

def formulary_xmr(n=24):
    base  = 88.4
    noise = np.random.normal(0, 0.8, n)
    x = base + noise
    x[3]  = 81.2   # COVID emergency formulary additions lag
    x[12] = 95.8   # PharmacyRx therapeutic substitution v8.2
    x[20] = 80.8   # Paxlovid formulary lag
    mr     = np.abs(np.diff(x))
    mr_bar = mr.mean()
    x_bar  = x.mean()
    sigma  = mr_bar / 1.128
    ucl    = min(100.0, x_bar + 3 * sigma)
    lcl    = max(0.0,   x_bar - 3 * sigma)
    return x, x_bar, ucl, lcl

def error_pchart(n=24):
    p_bar = 0.0284
    ni    = 4200
    ucl   = p_bar + 3 * np.sqrt(p_bar * (1 - p_bar) / ni)
    lcl   = max(0, p_bar - 3 * np.sqrt(p_bar * (1 - p_bar) / ni))
    base  = np.random.normal(p_bar, 0.001, n)
    p     = np.clip(base, p_bar - 0.005, p_bar + 0.005)
    p[4]  = 0.0412   # COVID LMWH anticoagulation dose alerts
    p[13] = 0.0184   # ISMP CDS rule expansion v8.2
    p[21] = 0.0388   # chemo order set migration discrepancies
    return p, p_bar, ucl, lcl

def plot_charts():
    months = [f"M{i+1}" for i in range(24)]
    x_vals, x_bar, ucl_x, lcl_x = formulary_xmr()
    p_vals, p_bar, ucl_p, lcl_p = error_pchart()

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
    fig.patch.set_facecolor("white")

    # Left: Formulary adherence XmR
    ax1.set_facecolor(LGREY)
    ax1.plot(range(24), x_vals, color=BLUE, marker="o", markersize=4, linewidth=1.6, zorder=3)
    ax1.axhline(x_bar, color=TEAL, linestyle="--", linewidth=1.2, label=f"X-bar={x_bar:.1f}%")
    ax1.axhline(ucl_x, color=RED,  linestyle=":",  linewidth=1.2, label=f"UCL={ucl_x:.1f}%")
    ax1.axhline(lcl_x, color=RED,  linestyle=":",  linewidth=1.2, label=f"LCL={lcl_x:.1f}%")

    ooc = [i for i in range(24) if x_vals[i] > ucl_x or x_vals[i] < lcl_x]
    for i in ooc:
        ax1.plot(i, x_vals[i], "o", color=ORANGE, markersize=9, zorder=4)

    ann = {3: "COVID\nFormulary Lag", 12: "Therapeutic\nSubstitution v8.2", 20: "Paxlovid\nFormulary Gap"}
    for i, lbl in ann.items():
        offset = 12 if x_vals[i] > x_bar else -28
        ax1.annotate(lbl, (i, x_vals[i]), textcoords="offset points",
                     xytext=(0, offset), fontsize=6.5, ha="center", color=ORANGE, fontweight="bold")

    # Non-adherence category breakdown
    cats   = ["Novel/Emerg.\n38.4%", "Branded\n28.4%", "Restricted\n18.4%"]
    c_vals = [38.4, 28.4, 18.4]
    c_col  = [ORANGE, BLUE, TEAL]
    for j, (lbl, val, col) in enumerate(zip(cats, c_vals, c_col)):
        ax1.bar(16.5 + j * 2.3, val * 0.05, 1.8, bottom=lcl_x + 0.5,
                color=col, alpha=0.82, zorder=3)
        ax1.text(16.5 + j * 2.3, lcl_x + 0.5 + val * 0.05 + 0.2, lbl.split("\n")[1],
                 ha="center", fontsize=5.5, fontweight="bold")
        ax1.text(16.5 + j * 2.3, lcl_x - 1.2, lbl.split("\n")[0], ha="center", fontsize=5.5, color=col)

    ax1.set_xticks(range(24))
    ax1.set_xticklabels(months, fontsize=6.5, rotation=45)
    ax1.set_ylabel("Medication Orders Written for Formulary Agents (%)", fontsize=8)
    ax1.set_title("Hospital Formulary Adherence XmR\n(X-bar=88.4% | Therapeutic Substitution +7.4pp | Paxlovid Lag -7.6pp | PharmacyRx)", fontsize=9, fontweight="bold", color=BLUE)
    ax1.legend(fontsize=7)
    ax1.grid(axis="y", alpha=0.4)
    ax1.tick_params(axis="y", labelsize=8)

    # Right: High-alert prescribing error p-chart
    ax2.set_facecolor(LGREY)
    ax2.plot(range(24), p_vals * 100, color=BLUE, marker="o", markersize=4, linewidth=1.6, zorder=3)
    ax2.axhline(p_bar * 100, color=TEAL, linestyle="--", linewidth=1.2, label=f"p-bar={p_bar*100:.2f}%")
    ax2.axhline(ucl_p * 100, color=RED,  linestyle=":",  linewidth=1.2, label=f"UCL={ucl_p*100:.2f}%")
    ax2.axhline(lcl_p * 100, color=RED,  linestyle=":",  linewidth=1.2, label=f"LCL={lcl_p*100:.2f}%")

    ooc_p = [i for i in range(24) if p_vals[i] > ucl_p or p_vals[i] < lcl_p]
    for i in ooc_p:
        ax2.plot(i, p_vals[i] * 100, "o", color=ORANGE, markersize=9, zorder=4)

    ann_p = {4: "COVID\nLMWH Alerts", 13: "ISMP CDS\nRule Expansion", 21: "Chemo Order\nSet Migration"}
    for i, lbl in ann_p.items():
        offset = 14 if p_vals[i] > p_bar else -26
        ax2.annotate(lbl, (i, p_vals[i] * 100), textcoords="offset points",
                     xytext=(0, offset), fontsize=6.5, ha="center", color=ORANGE, fontweight="bold")

    ax2.set_xticks(range(24))
    ax2.set_xticklabels(months, fontsize=6.5, rotation=45)
    ax2.set_ylabel("High-Alert Medication Orders Flagged as Prescribing Error (%)", fontsize=8)
    ax2.set_title("High-Alert Medication Error Rate p-Chart\n(p-bar=2.84% | ISMP CDS -1.0pp | Chemo Migration +1.04pp | ISMP Canada)", fontsize=9, fontweight="bold", color=BLUE)
    ax2.legend(fontsize=7, loc="upper right")
    ax2.grid(axis="y", alpha=0.4)
    ax2.tick_params(axis="y", labelsize=8)

    fig.text(0.5, 0.01, "Nicholas Steven - github.com/nicholasstevenr",
             ha="center", fontsize=7, color="#888888", style="italic")
    plt.tight_layout(rect=[0, 0.04, 1, 1])
    out = "/sessions/focused-epic-turing/mnt/job application/Applications/McKessonCanada/chart_p2.png"
    plt.savefig(out, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"  Saved: {out}")

if __name__ == "__main__":
    plot_charts()
