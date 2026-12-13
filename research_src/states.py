"""Multi-state research pages for Orvys Research.

Every figure comes from Lok Sabha Unstarred Question No. 161, answered on
20 July 2026 by the Ministry of Corporate Affairs (Annexure-I: State/UT-wise
CSR expenditure FY 2020-21 to 2024-25, data updated to 31 March 2026;
Annexure-III: district-wise CSR in Odisha). Population: Census of India 2011.
"""
import charts as C

YRS = ["FY21", "FY22", "FY23", "FY24", "FY25"]
SRC_LS161 = ("Lok Sabha Unstarred Q.161, answered 20 Jul 2026 (Ministry of Corporate Affairs): "
             "State/UT-wise CSR expenditure FY 2020-21 to 2024-25, data updated to 31 Mar 2026",
             "https://sansad.in/getFile/lsapps/loksabhaquestions/annex/188/AU161_1zCBRl.pdf")
SRC_CENSUS = ("Census of India 2011, state populations", "https://censusindia.gov.in/")

# ₹ crore, FY21..FY25, verbatim from Annexure-I
SPEND = {
    "Maharashtra":   [3464.81, 5407.40, 5723.29, 6283.97, 8630.80],
    "Gujarat":       [1461.60, 1613.18, 2066.67, 2780.14, 4549.10],
    "Karnataka":     [1277.81, 1849.82, 2061.40, 2328.53, 3395.43],
    "Delhi":         [724.59, 1198.50, 1518.29, 2004.31, 2752.75],
    "Tamil Nadu":    [1174.07, 1441.03, 1641.23, 2055.31, 2738.49],
    "Uttar Pradesh": [907.32, 1345.02, 1213.76, 1590.66, 2212.68],
    "Rajasthan":     [670.00, 713.85, 1123.16, 1176.73, 1620.16],
    "Odisha":        [578.16, 752.37, 998.07, 1404.24, 1574.98],
    "Madhya Pradesh":[375.51, 427.48, 669.11, 612.99, 1195.34],
    "West Bengal":   [471.48, 571.89, 783.45, 877.09, 1075.33],
    "Jharkhand":     [226.54, 243.95, 400.92, 417.40, 842.38],
    "Assam":         [180.23, 406.42, 475.11, 495.60, 607.04],
    "Bihar":         [89.89, 178.97, 247.93, 261.62, 456.12],
}
TOTAL = [26210.95, 27141.45, 31183.28, 35917.98, 40794.00]
PAN_INDIA = [7805.03, 5789.58, 6233.04, 7066.44, 662.74]

POP = {  # Census 2011
    "Maharashtra": 112374333, "Gujarat": 60439692, "Karnataka": 61095297, "Tamil Nadu": 72147030,
    "Uttar Pradesh": 199812341, "Rajasthan": 68548437, "Odisha": 41974218, "Madhya Pradesh": 72626809,
    "West Bengal": 91276115, "Jharkhand": 32988134, "Assam": 31205576, "Bihar": 104099452,
}
INDIA_POP = 1210854977

ODISHA_DISTRICTS = [  # Annexure-III, ₹ crore FY21..FY25
    ("Angul", [1.13, 15.25, 44.41, 213.39, 392.40]), ("Balangir", [10.06, 3.69, 7.74, 15.21, 17.74]),
    ("Balasore", [0.91, 10.85, 6.02, 8.90, 26.73]), ("Bargarh", [0, 11.43, 5.54, 1.08, 6.69]),
    ("Bhadrak", [8.40, 3.07, 7.77, 12.35, 16.40]), ("Boudh", [0.25, 0.38, 0.31, 1.05, 0.20]),
    ("Cuttack", [5.67, 42.74, 37.23, 41.39, 56.02]), ("Deogarh", [0, 7.14, 1.42, 0.38, 1.11]),
    ("Dhenkanal", [3.37, 9.10, 9.27, 8.73, 30.33]), ("Gajapati", [0, 7.76, 1.15, 0.29, 5.27]),
    ("Ganjam", [13.23, 13.40, 6.03, 5.27, 28.22]), ("Jagatsinghapur", [5.41, 11.55, 6.28, 8.83, 23.37]),
    ("Jajpur", [6.81, 11.30, 30.07, 37.81, 60.45]), ("Jharsuguda", [6.82, 22.15, 223.41, 303.11, 97.10]),
    ("Kalahandi", [8.12, 24.84, 20.84, 21.63, 53.62]), ("Kandhamal", [0.04, 2.86, 6.16, 3.25, 16.45]),
    ("Kendrapara", [0.44, 2.11, 3.45, 3.90, 3.09]), ("Keonjhar", [5.80, 35.52, 54.51, 90.55, 186.39]),
    ("Khordha", [112.17, 70.44, 63.14, 102.00, 211.65]), ("Koraput", [15.52, 17.56, 24.77, 33.00, 59.99]),
    ("Malkangiri", [0, 0.23, 0.12, 1.30, 9.57]), ("Mayurbhanj", [1.27, 5.53, 8.55, 8.73, 16.75]),
    ("Nabarangpur", [0.47, 2.52, 1.71, 2.09, 8.59]), ("Nayagarh", [1.69, 2.56, 0.62, 0.55, 0.71]),
    ("Nuapada", [0.44, 3.32, 0.60, 0.51, 2.89]), ("Puri", [10.54, 8.40, 12.43, 10.91, 61.59]),
    ("Rayagada", [5.39, 11.86, 9.50, 14.03, 57.62]), ("Sambalpur", [0.39, 14.52, 33.08, 8.77, 38.89]),
    ("Sonepur", [0, 0.19, 0.02, 0.75, 0.44]), ("Sundargarh", [8.42, 77.45, 113.72, 37.13, 84.41]),
]

def pc(state, i=4):
    return SPEND[state][i] * 1e7 / POP[state]

INDIA_PC25 = TOTAL[4] * 1e7 / INDIA_POP

def share(state, i=4):
    return SPEND[state][i] / TOTAL[i] * 100

def growth(state):
    s = SPEND[state]
    return s[4] / s[0]

PROFILES = {
    "maharashtra": dict(name="Maharashtra", tag="India's largest destination",
        lede="Maharashtra receives more corporate social spending than any other state, driven by the concentration of company headquarters in Mumbai and Pune.",
        points=["Largest single state every year from FY 2020-21 to FY 2024-25.",
                "Receives more than Uttar Pradesh, Bihar, Jharkhand, Odisha and Assam combined.",
                "Opportunity: steer more of it from metro areas to the state's rural and tribal districts."]),
    "gujarat": dict(name="Gujarat", tag="Fastest-growing large state",
        lede="Gujarat's corporate social spending tripled in five years, the steepest rise among India's large industrial states.",
        points=["Grew from ₹1,461.60 Cr in FY 2020-21 to ₹4,549.10 Cr in FY 2024-25.",
                "Second-largest state destination in FY 2024-25.",
                "Opportunity: link the growth to measurable outcomes in health, water and skills."]),
    "karnataka": dict(name="Karnataka", tag="Technology-led giving",
        lede="Karnataka's spending is anchored by Bengaluru's technology and services sector, and has grown steadily every year.",
        points=["Rose every single year, from ₹1,277.81 Cr to ₹3,395.43 Cr.",
                "Third-largest state destination in FY 2024-25.",
                "Opportunity: spread programmes from Bengaluru to the northern Kalyana-Karnataka districts."]),
    "uttar-pradesh": dict(name="Uttar Pradesh", tag="India's largest population",
        lede="Uttar Pradesh is home to about one in six Indians, but receives far less than its share of corporate social spending.",
        points=["About 16.5% of India's population (Census 2011), but about 5.4% of corporate social spending in FY 2024-25.",
                "Spending fell in FY 2022-23 before recovering to ₹2,212.68 Cr in FY 2024-25.",
                "Opportunity: a state project bank that brings funding to eastern and Bundelkhand districts."]),
    "odisha": dict(name="Odisha", tag="Mineral belt, uneven reach",
        lede="Odisha's spending has nearly tripled, but it is heavily concentrated in its mining and industrial districts. The state has run a dedicated CSR portal since 2017.",
        points=["Angul alone received ₹392.40 Cr in FY 2024-25, about a quarter of the state's total.",
                "Several southern and western districts received under ₹10 Cr each.",
                "Opportunity: direct funding to Malkangiri, Nabarangpur, Nuapada and other high-need districts."]),
    "jharkhand": dict(name="Jharkhand", tag="High need, rising inflows",
        lede="Jharkhand's spending doubled in FY 2024-25, but per-person levels remain well below the national average.",
        points=["Rose from ₹417.40 Cr in FY 2023-24 to ₹842.38 Cr in FY 2024-25.",
                "Per person, it is still below the all-India average despite the jump.",
                "Opportunity: programmes for tribal districts in health, nutrition and livelihoods."]),
}

def _rupees(x): return f"₹{x:,.2f} Cr"
def _r0(x): return f"₹{x:,.0f}"

def state_hero(crumb_label, eyebrow, h1, sub, ctas=""):
    return f"""
<section class="hero page-hero state-hero">
  <div class="bg" style="background:radial-gradient(1200px 500px at 80% 10%,#24395a 0%,#0e1a29 60%)"></div>
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb" style="color:rgba(255,255,255,0.7);margin-bottom:18px"><a href="/" style="color:#fff;border-bottom:1px solid rgba(255,255,255,0.3)">Home</a> / <a href="/research/index.html" style="color:#fff;border-bottom:1px solid rgba(255,255,255,0.3)">Research</a> / {crumb_label}</nav>
    <span class="eyebrow" style="color:var(--gold2)">{eyebrow}</span>
    <h1 style="margin-top:20px">{h1}</h1>
    <p>{sub}</p>
    {ctas}
  </div>
</section>"""

def comparison_block(highlight=None, compact=False):
    """Shared multi-state comparison: FY25 totals and per-person chart."""
    states = sorted(POP, key=lambda s: -SPEND[s][4])
    tot = C.hbar([(s, SPEND[s][4], s == highlight) for s in states], _rupees,
                 title="Corporate social spending by state, FY 2024-25 (₹ Cr)")
    pcs = sorted(POP, key=lambda s: -pc(s))
    per = C.hbar([(s, pc(s), s == highlight) for s in pcs], lambda x: f"₹{x:,.0f}",
                 title="Per person, FY 2024-25 (₹)", ref=(INDIA_PC25, f"India ₹{INDIA_PC25:,.0f}"))
    return tot, per

def multi_state_table(link=True):
    rows = ""
    for s in sorted(POP, key=lambda s: -SPEND[s][4]):
        v = SPEND[s]
        slug = s.lower().replace(" ", "-")
        if s in [p["name"] for p in PROFILES.values()] and link:
            name = f'<a href="/research/states/{slug}.html" style="font-weight:600;color:var(--navy)">{s}</a>'
        elif s == "Bihar" and link:
            name = '<a href="/research/diagnostic.html" style="font-weight:600;color:var(--navy)">Bihar</a>'
        else:
            name = f'<span style="font-weight:600;color:var(--navy)">{s}</span>'
        rows += (f"<tr><td>{name}</td>" + "".join(f"<td>{x:,.0f}</td>" for x in v[:4]) +
                 f'<td style="font-weight:700">{v[4]:,.0f}</td><td>{share(s):.1f}%</td><td>₹{pc(s):,.0f}</td><td>{growth(s):.1f}×</td></tr>')
    return f"""<div class="formcard rv" style="overflow-x:auto">
<table class="data-table" style="width:100%;border-collapse:collapse;font-size:14.5px;min-width:720px">
<thead><tr style="background:var(--navy);color:#fff"><th style="text-align:left;padding:12px 10px">State</th>{''.join(f'<th style="padding:12px 10px">{y}</th>' for y in YRS)}<th style="padding:12px 10px">Share FY25</th><th style="padding:12px 10px">₹/person</th><th style="padding:12px 10px">5-yr growth</th></tr></thead>
<tbody>{rows}</tbody></table></div>
<p class="small muted" style="margin-top:12px">₹ crore. FY = financial year. Per-person figures use Census 2011 population. Source: Ministry of Corporate Affairs, Lok Sabha Unstarred Q.161 (20 Jul 2026).</p>"""

ATTRIB_NOTE = ("<strong>Reading FY 2024-25:</strong> spending that companies reported as \"PAN India\" (not tied to one state) "
               f"fell from ₹{PAN_INDIA[3]:,.0f} Cr in FY 2023-24 to ₹{PAN_INDIA[4]:,.0f} Cr in FY 2024-25. More spending was attributed "
               "to individual states, so part of each state's FY 2024-25 jump reflects better reporting, not only new money.")


def sources_html(srcs):
    li = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for t, u in srcs)
    return f'<div class="sources rv" style="margin:60px 0"><h3 style="font-size:18px;margin-bottom:12px">Sources</h3><ol style="color:var(--mute);font-size:14px;padding-left:18px">{li}</ol></div>'


def build_states_index(wrap_page, orvys_cta):
    tot, per = comparison_block()
    trend_states = ["Maharashtra", "Gujarat", "Karnataka", "Uttar Pradesh", "Odisha", "Jharkhand", "Bihar"]
    cards = ""
    for slug, p in PROFILES.items():
        s = p["name"]
        cards += f"""<a class="state-card rv" href="/research/states/{slug}.html"><span class="k">{p['tag']}</span><h3>{s}</h3>
<div class="sc-n"><b>{_rupees(SPEND[s][4])}</b><span>FY 2024-25</span></div>
<div class="sc-row"><span>₹{pc(s):,.0f} per person</span><span>{growth(s):.1f}× in 5 years</span></div><span class="link" style="font-size:14px">Read the profile</span></a>"""
    cards += f"""<a class="state-card rv hl" href="/research/diagnostic.html"><span class="k">Deep-dive · 38 districts</span><h3>Bihar</h3>
<div class="sc-n"><b>{_rupees(SPEND['Bihar'][4])}</b><span>FY 2024-25</span></div>
<div class="sc-row"><span>₹{pc('Bihar'):,.0f} per person</span><span>{growth('Bihar'):.1f}× in 5 years</span></div><span class="link" style="font-size:14px">Open the Bihar diagnostic</span></a>"""
    top3 = sum(SPEND[s][4] for s in ["Maharashtra", "Gujarat", "Karnataka"])
    content = state_hero("<span>States</span>", "State Research · India",
        "Where India's social investment <em>goes, state by state</em>",
        "Five years of official Ministry of Corporate Affairs data for India's major states: totals, per-person spending, growth and gaps.",
        '<div class="ctas"><a href="#profiles" class="btn btn-gold">State profiles</a><a href="#table" class="btn btn-ghost">Full data table</a></div>') + f"""
<section class="dark sec-sm"><div class="wrap"><div class="stats rv">
  <div><b>₹40,794 Cr</b><span>total corporate social spending, FY 2024-25</span></div>
  <div><b>{top3/TOTAL[4]*100:.0f}%</b><span>went to just three states: Maharashtra, Gujarat and Karnataka</span></div>
  <div><b>₹{pc('Maharashtra'):,.0f} vs ₹{pc('Bihar'):,.0f}</b><span>per person in Maharashtra vs Bihar</span></div>
  <div><b>13</b><span>major states compared in this research</span></div>
</div></div></section>
<div class="wrap" style="margin-top:70px">
<div class="narrow rv"><span class="chip">Totals</span><h2 style="margin-top:16px">Which states receive the most</h2>
<p style="color:var(--mute);margin:12px 0 24px">Industrial states with large corporate headquarters dominate. The states with the greatest development needs sit at the bottom.</p></div>
<div class="chart-wrap rv">{tot}</div>
<div class="narrow rv" style="margin-top:80px"><span class="chip">Per person</span><h2 style="margin-top:16px">The per-person gap</h2>
<p style="color:var(--mute);margin:12px 0 24px">Dividing by population shows the real gap. The dashed line marks the all-India average of ₹{INDIA_PC25:,.0f} per person, which includes spending not tied to a single state.</p></div>
<div class="chart-wrap rv">{per}</div>
<div class="note-box rv" style="margin-top:40px">{ATTRIB_NOTE}</div>
<div class="narrow rv" style="margin-top:80px" id="profiles"><span class="chip">State profiles</span><h2 style="margin-top:16px">Six states, one Bihar deep-dive</h2></div>
<div class="state-cards">{cards}</div>
<div class="narrow rv" style="margin-top:80px" id="table"><span class="chip">Data</span><h2 style="margin-top:16px">Five-year data for 12 states</h2></div>
{multi_state_table()}
{sources_html([SRC_LS161, SRC_CENSUS])}
</div>
{orvys_cta("Bring this analysis to your state.", "Orvys works with state governments and companies to turn this data into a costed, district-level programme pipeline.")}
"""
    return wrap_page(content,
        title="State-wise Social Investment in India, FY21 to FY25 | Orvys Research",
        desc="Official MCA data on corporate social spending in Maharashtra, Gujarat, Karnataka, Uttar Pradesh, Odisha, Jharkhand, Bihar and more, FY 2020-21 to 2024-25.",
        path="research/states/index.html")


def build_state(slug, wrap_page, orvys_cta):
    p = PROFILES[slug]; s = p["name"]; v = SPEND[s]
    trend = C.vbar(YRS, v, lambda x: f"₹{x:,.0f}", title=f"{s}: corporate social spending by year (₹ Cr)")
    tot, per = comparison_block(highlight=s)
    rank = sorted(SPEND, key=lambda k: -SPEND[k][4]).index(s) + 1
    pts = "".join(f"<li>{x}</li>" for x in p["points"])
    extra = ""
    if slug == "odisha":
        rows = sorted(ODISHA_DISTRICTS, key=lambda r: -r[1][4])
        bar = C.hbar([(n, d[4], d[4] < 10) for n, d in rows], _rupees, title="Odisha districts, FY 2024-25 (₹ Cr)")
        trs = "".join(f"<tr><td style='font-weight:600;color:var(--navy)'>{n}</td>" + "".join(f"<td>{x:,.2f}</td>" if x else "<td>—</td>" for x in d[:4]) + f"<td style='font-weight:700'>{d[4]:,.2f}</td></tr>" for n, d in rows)
        extra = f"""
<div class="narrow rv" style="margin-top:80px"><span class="chip">Districts</span><h2 style="margin-top:16px">Odisha, district by district</h2>
<p style="color:var(--mute);margin:12px 0 24px">The Ministry published district-wise figures for Odisha. <span style="color:#a8864f;font-weight:600">Gold bars</span> mark districts that received under ₹10 Cr in FY 2024-25.</p></div>
<div class="chart-wrap rv">{bar}</div>
<div class="formcard rv" style="overflow-x:auto;margin-top:30px"><table style="width:100%;border-collapse:collapse;font-size:14.5px;min-width:600px">
<thead><tr style="background:var(--navy);color:#fff"><th style="text-align:left;padding:12px 10px">District</th>{''.join(f'<th style="padding:12px 10px">{y}</th>' for y in YRS)}</tr></thead><tbody>{trs}</tbody></table></div>
<p class="small muted" style="margin-top:12px">₹ crore. Spending not classified by district (₹407.36 Cr in FY 2023-24; ₹0.32 Cr in FY 2024-25) is excluded.</p>"""
    content = state_hero(f'<a href="/research/states/index.html" style="color:#fff;border-bottom:1px solid rgba(255,255,255,0.3)">States</a> / <span>{s}</span>',
        f"State profile · {p['tag']}", f"{s}: <em>social investment profile</em>", p["lede"]) + f"""
<section class="dark sec-sm"><div class="wrap"><div class="stats rv">
  <div><b>{_rupees(v[4])}</b><span>corporate social spending, FY 2024-25</span></div>
  <div><b>#{rank}</b><span>among the 13 states compared</span></div>
  <div><b>₹{pc(s):,.0f}</b><span>per person, against an all-India ₹{INDIA_PC25:,.0f}</span></div>
  <div><b>{growth(s):.1f}×</b><span>growth from FY 2020-21 to FY 2024-25</span></div>
</div></div></section>
<div class="wrap" style="margin-top:70px">
<div class="split r" style="gap:50px;align-items:start">
  <div class="rv"><span class="chip">Five-year trend</span><h2 style="margin:16px 0 20px">{s}, FY 2020-21 to FY 2024-25</h2><div class="chart-wrap">{trend}</div></div>
  <div class="rv"><span class="chip">Key findings</span><ul class="findings">{pts}</ul>
  <p class="small muted" style="margin-top:18px">{share(s):.1f}% of India's total in FY 2024-25.</p></div>
</div>
{extra}
<div class="narrow rv" style="margin-top:80px"><span class="chip">Compared</span><h2 style="margin-top:16px">How {s} compares</h2></div>
<div class="chart-wrap rv">{per}</div>
<div class="note-box rv" style="margin-top:40px">{ATTRIB_NOTE}</div>
<p class="rv" style="margin-top:40px;display:flex;gap:24px;flex-wrap:wrap"><a class="link" href="/research/states/index.html">All states</a><a class="link" href="/research/diagnostic.html">Bihar district deep-dive</a><a class="link" href="/government-partnerships.html">Work with Orvys</a></p>
{sources_html([SRC_LS161, SRC_CENSUS])}
</div>
{orvys_cta(f"Planning programmes in {s}?", "Orvys helps governments and companies turn state data into district-level programmes that can be funded and measured.")}
"""
    return wrap_page(content,
        title=f"{s} Social Investment Profile, FY21 to FY25 | Orvys Research",
        desc=f"{s}: five years of official MCA data on corporate social spending, per-person levels, growth and how it compares with other states.",
        path=f"research/states/{slug}.html")


def build_all(wrap_page, orvys_cta):
    pages = {"research/states/index.html": build_states_index(wrap_page, orvys_cta)}
    for slug in PROFILES:
        pages[f"research/states/{slug}.html"] = build_state(slug, wrap_page, orvys_cta)
    return pages
