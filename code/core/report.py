"""PDF report for an E-PROM analysis (ReportLab only, no external fonts)."""

from __future__ import annotations
import io
from datetime import datetime

import numpy as np
from reportlab.graphics.charts.barcharts import HorizontalBarChart, VerticalBarChart
from reportlab.graphics.shapes import Drawing, String
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle,
)

from .i18n import tr
from .promethee import display_rank, promethee_i_relation

NAVY = colors.HexColor("#1F3864")
BLUE = colors.HexColor("#305496")
LIGHT = colors.HexColor("#F4F6FB")


def _safe(value):
    """Make text encodable by the standard PDF fonts."""
    text = "" if value is None else str(value)
    return (
        text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        .encode("cp1252", errors="replace").decode("cp1252")
    )


def _fmt(x, nd=4):
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "-"
    if isinstance(x, (int, np.integer)):
        return str(int(x))
    return f"{float(x):.{nd}f}"


def _span(lo, hi):
    lo = 0.0 if abs(lo) < 1e-4 * abs(hi) else lo
    return f"{lo:,.4g} - {hi:,.4g}"


def _styles():
    ss = getSampleStyleSheet()
    return {
        "title": ParagraphStyle("t", parent=ss["Title"], textColor=NAVY, fontSize=22, spaceAfter=4),
        "h1": ParagraphStyle("h1", parent=ss["Heading2"], textColor=BLUE, fontSize=14, spaceBefore=14, spaceAfter=6, keepWithNext=1),
        "h2": ParagraphStyle("h2", parent=ss["Heading3"], textColor=NAVY, fontSize=11, spaceBefore=8, spaceAfter=4, keepWithNext=1),
        "body": ParagraphStyle("b", parent=ss["BodyText"], fontSize=9, leading=12),
        "small": ParagraphStyle("s", parent=ss["BodyText"], fontSize=7.5, leading=9.5, textColor=colors.HexColor("#444444")),
        "cell": ParagraphStyle("c", parent=ss["BodyText"], fontSize=7.5, leading=9),
        "mono": ParagraphStyle("m", parent=ss["Code"], fontSize=6.5, leading=8),
    }


def _table(rows, col_widths=None, header=True, font=7.5, zebra=True):
    st = _styles()
    data = [
        [Paragraph(_safe(c), st["cell"]) if isinstance(c, str) else c for c in row]
        for row in rows
    ]
    t = Table(data, colWidths=col_widths, repeatRows=1 if header else 0)
    style = [
        ("FONTSIZE", (0, 0), (-1, -1), font),
        ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#CCCCCC")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
    ]
    if header:
        style += [("BACKGROUND", (0, 0), (-1, 0), BLUE), ("TEXTCOLOR", (0, 0), (-1, 0), colors.white)]
        # header cells are Paragraphs: recolour their text
        for j, cell in enumerate(data[0]):
            if isinstance(cell, Paragraph):
                cell.style = ParagraphStyle("hc", parent=cell.style, textColor=colors.white, fontName="Helvetica-Bold")
                data[0][j] = Paragraph(cell.text, cell.style)
        t = Table(data, colWidths=col_widths, repeatRows=1)
    if zebra:
        for r in range(1, len(data)):
            if r % 2 == 0:
                style.append(("BACKGROUND", (0, r), (-1, r), LIGHT))
    t.setStyle(TableStyle(style))
    return t


def _bar_chart(labels, values, title, width=470, height=170, horizontal=False):
    d = Drawing(width, height)
    d.add(String(width / 2, height - 10, _safe(title), fontSize=9, fontName="Helvetica-Bold", textAnchor="middle", fillColor=NAVY))
    chart = HorizontalBarChart() if horizontal else VerticalBarChart()
    chart.x, chart.y = 70 if horizontal else 40, 28
    chart.width, chart.height = width - (110 if horizontal else 70), height - 50
    vals = [float(v) for v in values]
    chart.data = [vals]
    chart.bars[0].fillColor = BLUE
    chart.categoryAxis.categoryNames = [_safe(l)[:22] for l in labels]
    chart.categoryAxis.labels.fontSize = 7
    chart.categoryAxis.labelAxisMode = "low"
    chart.valueAxis.labels.fontSize = 7
    lo, hi = min(vals + [0.0]), max(vals + [0.0])
    pad = (hi - lo) * 0.1 or 0.1
    chart.valueAxis.valueMin, chart.valueAxis.valueMax = lo - (pad if lo < 0 else 0), hi + pad
    chart.valueAxis.labelTextFormat = "%.3f"
    if not horizontal:
        chart.categoryAxis.labels.angle = 30 if len(labels) > 6 else 0
        chart.categoryAxis.labels.boxAnchor = "ne" if len(labels) > 6 else "n"
    d.add(chart)
    return d


def _footer(T):
    def draw(canvas, doc):
        canvas.saveState()
        canvas.setFont("Helvetica", 7.5)
        canvas.setFillColor(colors.HexColor("#777777"))
        canvas.drawString(15 * mm, 9 * mm, T("E-PROM report"))
        canvas.drawRightString(A4[0] - 15 * mm, 9 * mm, T("Page {n}", n=doc.page))
        canvas.restoreState()
    return draw


def build_report(data, result, config_df, fahp, extras=None, config_json=None, version="E-PROM", lang="en"):
    """Return the PDF bytes.

    extras may contain: contributions, agreement, loo, reversal, sensitivity,
    thresholds, mc, mc_text, flowsort, portfolio (each optional).
    """
    def T(text, **kw):
        return tr(text, lang, **kw)

    extras = extras or {}
    st = _styles()
    story = []
    section = iter(range(1, 50))
    ids = [str(x) for x in data["ids"]]
    names = list(data["criteria"])
    n, k = len(ids), len(names)
    pos = display_rank(result["rank_e_prom"])
    order = np.argsort(np.asarray(result["rank_e_prom"], dtype=float), kind="mergesort")
    yn = lambda x: T("yes") if x else T("no")

    def h1(text):
        story.append(Paragraph(_safe(f"{next(section)}. {text}"), st["h1"]))

    def h2(text):
        story.append(Paragraph(_safe(text), st["h2"]))

    def para(text, style="body"):
        story.append(Paragraph(_safe(text), st[style]))

    def levels(key, title):
        h2(title)
        rows = [[T("Decision maker")] + names]
        for e, row in enumerate(fahp[key]):
            rows.append([str(fahp["expert_names"][e])] + [T(str(x)) for x in row])
        story.append(_table(rows))

    # ------------------------------------------------------------ title
    story.append(Paragraph(_safe(T("E-PROM — Analysis report")), st["title"]))
    para(f"Express Fuzzy Preference Ranking with PROMETHEE · {datetime.now():%Y-%m-%d %H:%M} · {version}", "small")
    story.append(Spacer(1, 6))
    para(T("{e} decision maker(s) ({names}), {a} alternatives, {c} criteria. The weights come from FAHP-Express and stay fuzzy; the alternatives are ranked by the defuzzified net flow of Fuzzy PROMETHEE.",
           e=data["n_experts"], names=", ".join(map(str, data["expert_names"])), a=n, c=k))

    # ------------------------------------------------------------ ranking
    h1(T("Ranking"))
    rows = [[T("Position"), "ID", T("Alternative"), "Phi+", "Phi-", "Phi"]]
    for i in order:
        rows.append([str(pos[i]), ids[i], str(data["descriptions"][i]),
                     _fmt(result["phi_plus"][i]), _fmt(result["phi_minus"][i]), _fmt(result["phi_net"][i])])
    story.append(_table(rows, [45, 40, 200, 55, 55, 60]))
    if len(set(pos)) < n:
        para(T("Tied alternatives share the same position."), "small")
    story.append(Spacer(1, 6))
    story.append(_bar_chart([ids[i] for i in order], [result["phi_net"][i] for i in order], T("Net flow (Phi) by alternative")))
    if n <= 12:
        h2(T("PROMETHEE I (row against column): P outranks, P- is outranked, I indifferent, R incomparable"))
        rel = [[""] + ids]
        for i in range(n):
            rel.append([ids[i]] + [
                "I" if i == j else promethee_i_relation(result["phi_plus"][i], result["phi_minus"][i], result["phi_plus"][j], result["phi_minus"][j])
                for j in range(n)])
        story.append(_table(rel, [40] + [min(40, 400 // n)] * n))

    # ------------------------------------------------------------ configuration
    h1(T("Configuration"))
    story.append(_table([list(map(str, config_df.columns))] + [
        [f"{v:g}" if isinstance(v, float) else str(v) for v in r.tolist()] for _, r in config_df.iterrows()]))
    ew = np.asarray(result.get("expert_weights", []), dtype=float)
    if len(ew) and not np.allclose(ew, ew[0]):
        h2(T("Decision-maker weights"))
        story.append(_table([[T("Decision maker"), T("Weight")]] + [[str(a), _fmt(b, 3)] for a, b in zip(result["expert_names"], ew)], [150, 60]))
    levels("precision_levels", T("Attribute precision"))
    if "weight_confidence" in fahp:
        levels("weight_confidence", T("Weight confidence"))

    # ------------------------------------------------------------ weights
    h1(T("Criterion weights (FAHP-Express)"))
    wf = np.asarray(fahp["w_fuzzy_group"], dtype=float)
    wc = np.asarray(fahp["w_crisp_group"], dtype=float)
    ind = np.asarray(fahp["w_crisp_individual"], dtype=float)
    rows = [[T("Criterion"), "a", "b", "c", "d", T("Group")] + [str(x) for x in fahp["expert_names"]]]
    for i in range(k):
        rows.append([names[i]] + [_fmt(v, 3) for v in wf[i]] + [_fmt(wc[i], 3)] + [_fmt(ind[i, e], 3) for e in range(ind.shape[1])])
    story.append(_table(rows))
    refs = fahp.get("reference_criteria")
    if refs:
        para(T("Reference criteria") + ": " + ", ".join(f"{a}: {b}" for a, b in zip(fahp["expert_names"], refs)), "small")

    # ------------------------------------------------------------ explain
    contrib = extras.get("contributions")
    if contrib is not None:
        h1(T("Contribution of each criterion"))
        rows = [["ID"] + names + ["Phi"]]
        for i in order:
            rows.append([ids[i]] + [_fmt(v, 3) for v in contrib[i]] + [_fmt(result["phi_net"][i], 3)])
        story.append(_table(rows, font=6.5))
        para(T("Defuzzification is not exactly additive, so the sum can differ slightly from Phi."), "small")

    # ------------------------------------------------------------ agreement
    ag = extras.get("agreement")
    if ag is not None:
        h1(T("Agreement among decision makers"))
        para(f"Kendall W = {_fmt(ag['kendall_w'], 3)} ({T(ag['kendall_w_label'])}).")
        m = len(ag["expert_names"])
        rows = [["Spearman"] + [str(x) for x in ag["expert_names"]]]
        for a in range(m):
            rows.append([str(ag["expert_names"][a])] + [_fmt(ag["spearman"][a, b], 2) for b in range(m)])
        story.append(_table(rows))

    # ------------------------------------------------------------ sensitivity
    sens = extras.get("sensitivity")
    if sens:
        h1(T("Sensitivity to the weights"))
        rows = [[T("Criterion"), T("Current weight"), T("Full ranking unchanged between"), T("1st place unchanged between")]]
        for s in sens:
            rows.append([names[s["criterion"]], f"{s['share_now']:.1%}",
                         f"{s['order_lower']:.1%} - {s['order_upper']:.1%}", f"{s['top_lower']:.1%} - {s['top_upper']:.1%}"])
        story.append(_table(rows))
    ts = extras.get("thresholds")
    if ts:
        h1(T("Sensitivity to q and p"))
        rows = [[T("Criterion"), T("Threshold"), T("Current"), T("Full ranking unchanged between"), T("1st place unchanged between")]]
        for s in ts:
            rows.append([names[s["criterion"]], s["param"], f"{s['value']:,.4g}",
                         _span(s["order_lower"], s["order_upper"]), _span(s["top_lower"], s["top_upper"])])
        story.append(_table(rows))
        para(T("Each threshold is moved alone, with all the others fixed."), "small")

    loo = [r for r in extras.get("loo") or [] if not r.get("skipped")]
    rev = extras.get("reversal")
    if loo or rev:
        h1(T("Remove one"))
    if loo:
        h2(T("Without one decision maker"))
        rows = [[T("Removed"), T("Same full ranking"), T("Same 1st place"), "Spearman"]]
        for r in loo:
            rows.append([str(r["removed"]), yn(r["same_order"]), yn(r["same_first"]), _fmt(r["spearman_vs_full"], 3)])
        story.append(_table(rows))
    if rev:
        h2(T("Without one alternative (rank reversal)"))
        rows = [[T("Removed"), T("Pairs that change order")]]
        for r in rev:
            rows.append([ids[r["removed"]], "; ".join(f"{ids[a]} x {ids[b]}" for a, b in r["reversals"]) or "-"])
        story.append(_table(rows, [80, 380]))

    # ------------------------------------------------------------ Monte Carlo
    mc = extras.get("mc")
    if mc is not None:
        h1("Monte Carlo")
        para(T("{n} simulations · seed {s}", n=f"{mc['n_mc']:,}", s=mc["seed"])
             + f" · weight_sampling = {mc['weight_sampling']} · ordinal_sampling = {mc.get('ordinal_sampling', 'pooled')}"
             + (f" · {extras['mc_text']}" if extras.get("mc_text") else ""))
        om = np.argsort(mc["mean_rank"], kind="mergesort")
        rows = [["ID", T("Position in the ranking"), T("Mean position"), T("Position SD"), T("1st place (%)"), T("Mean Phi"), T("SD of Phi")]]
        for i in om:
            rows.append([ids[i], str(pos[i]), _fmt(mc["mean_rank"][i], 2), _fmt(mc["std_rank"][i], 2),
                         _fmt(100 * mc["freq_top1"][i], 1), _fmt(mc["mean_phi"][i]), _fmt(mc["std_phi"][i])])
        story.append(_table(rows))
        if n <= 20:
            h2(T("Chance of each position (%)"))
            rows = [["ID"] + [str(r + 1) for r in range(n)]]
            for i in om:
                rows.append([ids[i]] + [_fmt(mc["rank_acceptability"][i, r], 1) for r in range(n)])
            story.append(_table(rows, [60] + [max(20, 420 // n)] * n, font=6.5))

    # ------------------------------------------------------------ FlowSort
    fs = extras.get("flowsort")
    if fs is not None:
        h1(T("Classes (FlowSort)"))
        cls = fs["class_names"]
        h2(T("Limiting profiles (worst boundary first)"))
        story.append(_table([[""] + names] + [[f"P{h + 1}"] + [f"{v:g}" for v in row] for h, row in enumerate(np.asarray(fs["profiles"], dtype=float))]))
        story.append(Spacer(1, 6))
        acc = fs.get("class_acceptability")
        rows = [["ID", T("Class"), "Phi (R+a)"] + ([f"% {c}" for c in cls] if acc is not None else [])]
        for i in range(n):
            rows.append([ids[i], cls[int(fs["class_index"][i])], _fmt(fs["phi"][i], 3)]
                        + ([_fmt(acc[i, c], 1) for c in range(len(cls))] if acc is not None else []))
        story.append(_table(rows))

    # ------------------------------------------------------------ portfolio
    pf = extras.get("portfolio")
    if pf is not None:
        h1(T("Set of alternatives (PROMETHEE V)"))
        sol = pf["solution"]
        if not sol["feasible"]:
            para(T("No set satisfies all the limits. Relax a budget or a number."))
        else:
            para(T("Objective") + ": " + (T("Shifted net flow (Φ minus the lowest Φ)") if pf.get("mode") == "shifted" else T("Net flow (classic PROMETHEE V)")).replace("Φ", "Phi")
                 + f". {T('Total value')}: {sol['objective']:.4f}.")
            for label, use, bud in zip(pf["resource_names"], sol["usage"], sol["budgets"]):
                para(T("{c}: {u} used of {b}", c=label, u=f"{use:,.2f}", b=f"{bud:,.2f}"), "small")
            rows = [["ID", T("Alternative"), "Phi", T("Selected")]]
            for i in order:
                rows.append([ids[i], str(data["descriptions"][i]), _fmt(result["phi_net"][i], 3), T("yes") if sol["selected"][i] else ""])
            story.append(_table(rows, [40, 260, 60, 80]))

    # ------------------------------------------------------------ reproducibility
    if config_json:
        story.append(Paragraph(_safe(T("Configuration file")), st["h1"]))
        text = config_json.decode("utf-8") if isinstance(config_json, bytes) else str(config_json)
        story.append(Paragraph(_safe(text).replace("\n", "<br/>").replace(" ", "&nbsp;"), st["mono"]))

    buf = io.BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=A4, leftMargin=15 * mm, rightMargin=15 * mm, topMargin=15 * mm, bottomMargin=16 * mm, title=T("E-PROM report"))
    doc.build(story, onFirstPage=_footer(T), onLaterPages=_footer(T))
    return buf.getvalue()
