#!/usr/bin/env python3
"""November readout: tables (always) and a chart (if matplotlib is installed).

    python tools/readout.py                        # uses fixtures/FIXTURE-polaris-last-batch.csv
    python tools/readout.py path/to/results.csv    # any file with the same columns

Writes part4-readout/tables.md and part4-readout/chart.png.
Groupings are fixed in code so a new month's file is read the same way.
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "part4-readout"

TYPE = {  # hook_style -> post type used in the readout
    "product announcement": "Product announcement",
    "meme": "Meme",
    "founder story": "Company story",
    "how-to": "Teaching or opinion",
    "founder story + how-to": "Teaching or opinion",
    "contrarian take": "Teaching or opinion",
}
TYPE_ORDER = ["Teaching or opinion", "Product announcement", "Meme", "Company story"]


def slot(t: str) -> str:
    hh = int(t.split(":")[0])
    if hh >= 20:
        return "11:30 pm ET (5:30 am CET)"
    if hh < 11:
        return "Morning ET, 8:45-10:00"
    return "Midday ET, 12:15"


def load(path: Path):
    rows = list(csv.DictReader(path.open(encoding="utf-8")))
    for r in rows:
        for k in ("impressions", "reactions", "comments", "reposts", "profile_visits", "link_clicks", "demo_requests"):
            r[k] = int(r[k])
        r["type"] = TYPE.get(r["hook_style"], r["hook_style"].title())
        r["slot"] = slot(r["time_us_eastern"])
    return rows


def per_k(n, d):
    return f"{n / d * 1000:.1f}" if d else "-"


def pct(n, d):
    return f"{n / d * 100:.0f}%" if d else "-"


def group_table(rows, key, order=None):
    tot = {k: sum(r[k] for r in rows) for k in ("impressions", "profile_visits", "comments", "link_clicks", "demo_requests")}
    groups = {}
    for r in rows:
        groups.setdefault(r[key], []).append(r)
    keys = order or sorted(groups, key=lambda k: -sum(r["impressions"] for r in groups[k]))
    out = ["| Group | Posts | Impressions | Share of impressions | Comments | Profile visits | Visits per 1k impr. | Link clicks | Demo requests | Share of demos |",
           "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for k in keys:
        g = groups.get(k, [])
        if not g:
            continue
        s = {m: sum(r[m] for r in g) for m in tot}
        out.append(f"| {k} | {len(g)} | {s['impressions']:,} | {pct(s['impressions'], tot['impressions'])} | {s['comments']} | {s['profile_visits']} | {per_k(s['profile_visits'], s['impressions'])} | {s['link_clicks']} | {s['demo_requests']} | {pct(s['demo_requests'], tot['demo_requests'])} |")
    out.append(f"| **All posts** | {len(rows)} | {tot['impressions']:,} | 100% | {tot['comments']} | {tot['profile_visits']} | {per_k(tot['profile_visits'], tot['impressions'])} | {tot['link_clicks']} | {tot['demo_requests']} | {pct(tot['demo_requests'], tot['demo_requests'])} |")
    return "\n".join(out)


def post_table(rows):
    out = ["| Post | Day, time ET | Format | Type | Impressions | Comments | Profile visits | Visits per 1k | Clicks per 1k | Demos |",
           "|---|---|---|---|---:|---:|---:|---:|---:|---:|"]
    for r in sorted(rows, key=lambda r: -r["profile_visits"] / r["impressions"]):
        out.append(f"| {r['post_id']} {r['title'][:48]} | {r['weekday']} {r['time_us_eastern']} | {r['format']} | {r['type']} | {r['impressions']:,} | {r['comments']} | {r['profile_visits']} | {per_k(r['profile_visits'], r['impressions'])} | {per_k(r['link_clicks'], r['impressions'])} | {r['demo_requests'] or ''} |")
    return "\n".join(out)


def chart(rows, path: Path):
    try:
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib not installed: skipped chart.png (pip install matplotlib). Tables were written.")
        return False

    metrics = [("impressions", "Impressions"), ("profile_visits", "Profile visits"), ("demo_requests", "Demo requests")]
    colors = {"Teaching or opinion": "#2a6f97", "Meme": "#c9822b", "Product announcement": "#8a8f98", "Company story": "#b9bcc2"}
    tot = {m: sum(r[m] for r in rows) for m, _ in metrics}
    shares = {t: [sum(r[m] for r in rows if r["type"] == t) / tot[m] * 100 for m, _ in metrics] for t in TYPE_ORDER}

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5.6), gridspec_kw={"width_ratios": [1.05, 1]})
    fig.patch.set_facecolor("white")

    # Left: where November's attention went vs where the demos came from (100% stacked bars).
    y = range(len(metrics))
    left = [0, 0, 0]
    for t in TYPE_ORDER:
        vals = shares[t]
        ax1.barh(list(y), vals, left=left, color=colors[t], edgecolor="white", linewidth=2, height=0.56, label=t)
        for i, v in enumerate(vals):
            if v >= 7:
                ax1.text(left[i] + v / 2, i, f"{v:.0f}%", ha="center", va="center", color="white", fontsize=10, fontweight="bold")
        left = [l + v for l, v in zip(left, vals)]
    ax1.set_yticks(list(y))
    ax1.set_yticklabels([f"{lab}\n(total {tot[m]:,})" for m, lab in metrics], fontsize=10)
    ax1.invert_yaxis()
    ax1.set_xlim(0, 100)
    ax1.set_xlabel("Share of November total, by post type", fontsize=10, color="#444")
    ax1.set_title("The meme took 46% of the impressions.\nTeaching posts got every demo request.", loc="left", fontsize=12, fontweight="bold")
    ax1.legend(loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=4, frameon=False, fontsize=9)
    for s in ("top", "right"):
        ax1.spines[s].set_visible(False)

    # Right: per-post profile visits per 1,000 impressions, the best leading indicator in this file.
    rs = sorted(rows, key=lambda r: r["profile_visits"] / r["impressions"])
    vals = [r["profile_visits"] / r["impressions"] * 1000 for r in rs]
    def short(t, n=34):
        return t if len(t) <= n else t[:n].rsplit(" ", 1)[0] + "..."

    labels = [f"{r['post_id']} {r['weekday']} {r['time_us_eastern']}  {short(r['title'])}" for r in rs]
    bar_colors = [colors[r["type"]] for r in rs]
    bars = ax2.barh(range(len(rs)), vals, color=bar_colors, edgecolor="white", linewidth=2, height=0.7)
    for i, r in enumerate(rs):
        if r["slot"].startswith("11:30"):
            bars[i].set_hatch("///")
        tag = ", demo request" if r["demo_requests"] else ""
        ax2.text(vals[i] + 0.4, i, f"{vals[i]:.0f}{tag}", va="center", fontsize=8.5, color="#222", fontweight="bold" if tag else "normal")
    ax2.set_yticks(range(len(rs)))
    ax2.set_yticklabels(labels, fontsize=8)
    ax2.set_xlim(0, max(vals) * 1.35)
    ax2.set_xlabel("Profile visits per 1,000 impressions\n(hatched bars were posted at 11:30 pm ET)", fontsize=10, color="#444")
    ax2.set_title("Profile visits per 1,000 impressions:\nthe three demo posts lead", loc="left", fontsize=12, fontweight="bold")
    for s in ("top", "right"):
        ax2.spines[s].set_visible(False)

    fig.text(0.01, 0.005, "Source: FIXTURE-polaris-last-batch.csv (12 Brindlepost LinkedIn posts, Nov 2026). Fictional company, First Epic challenge.", fontsize=8, color="#666")
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(path, dpi=160)
    print(f"wrote {path.relative_to(ROOT)}")
    return True


def main(argv=None) -> int:
    argv = argv if argv is not None else sys.argv[1:]
    src = Path(argv[0]) if argv else ROOT / "fixtures" / "FIXTURE-polaris-last-batch.csv"
    rows = load(src)
    OUT.mkdir(exist_ok=True)
    md = [
        "# November tables (generated by tools/readout.py)",
        f"Source: `{src.name}`. Rates are per 1,000 impressions. Do not edit by hand; re-run the script.",
        "",
        "## By post type",
        group_table(rows, "type", TYPE_ORDER),
        "",
        "## By time slot",
        group_table(rows, "slot", ["Morning ET, 8:45-10:00", "Midday ET, 12:15", "11:30 pm ET (5:30 am CET)"]),
        "",
        "## Product announcements only, by time slot (checks the time-of-day confound)",
        group_table([r for r in rows if r["type"] == "Product announcement"], "slot", ["Morning ET, 8:45-10:00", "11:30 pm ET (5:30 am CET)"]),
        "",
        "## Every post, ranked by profile visits per 1,000 impressions",
        post_table(rows),
        "",
    ]
    (OUT / "tables.md").write_text("\n".join(md), encoding="utf-8")
    print(f"wrote {(OUT / 'tables.md').relative_to(ROOT)}")
    chart(rows, OUT / "chart.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
