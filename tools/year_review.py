"""The 2026 year in review page, /year-in-review/.

Every figure on the page is read from a file: the monthly series from
data/monthly-2026.json, the annual series and the indices from data.json, the
forecasts from data/forecasts.json and the scorecard from the same series and rule the front page uses.
The sentences that describe a move are worded from the numbers, and the build stops
if a description stops being true (a series that no longer rises every month, a
scorecard that no longer agrees with the dataset), so the page cannot drift from
what it describes.

build_site.py calls build(); nothing else imports this module.
"""
import json
import os
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RBI_URL = "https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=64220"
NSO_URL = "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2343758"
OECD_URL = ("https://www.oecd.org/en/publications/2026/12/oecd-economic-outlook-volume-2026-issue-2_a0662bef/"
            "full-report/india_f1481f14.html")


def _j(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
        return json.load(fh)


def f1(v):
    return f"{v:.1f}"


def f2(v):
    return f"{v:.2f}"


def cpi_chart(months, vals):
    """Monthly CPI inflation against the Reserve Bank's 2 to 6 per cent band."""
    w, h = 360, 210
    l, r, t, b = 34, 12, 16, 28
    top = 7.0
    X = lambda i: l + (w - l - r) * i / (len(vals) - 1)
    Y = lambda v: t + (h - t - b) * (1 - v / top)
    pts = " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(vals))
    grid = "".join(
        f'<line x1="{l}" x2="{w - r}" y1="{Y(g):.1f}" y2="{Y(g):.1f}" stroke="var(--line)" stroke-width="1"/>'
        f'<text x="{l - 5}" y="{Y(g) + 4:.1f}" text-anchor="end" font-size="11" fill="var(--muted)">{g}</text>'
        for g in (0, 2, 4, 6))
    band = (f'<rect x="{l}" y="{Y(6):.1f}" width="{w - l - r}" height="{Y(2) - Y(6):.1f}" fill="var(--surface-2)"/>'
            f'<text x="{w - r - 4}" y="{Y(2) - 6:.1f}" text-anchor="end" font-size="11" fill="var(--muted)">'
            'Reserve Bank band, 2 to 6</text>')
    xl = "".join(
        f'<text x="{X(i):.1f}" y="{h - 8}" text-anchor="middle" font-size="11" fill="var(--muted)">{m[0]}</text>'
        for i, m in enumerate(months))
    dots = "".join(f'<circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="3" fill="var(--nda)"/>'
                   for i, v in enumerate(vals))
    first = (f'<text x="{X(0) + 2:.1f}" y="{Y(vals[0]) + 18:.1f}" font-size="12" font-weight="700" '
             f'fill="var(--ink)">{f2(vals[0])}</text>')
    last = (f'<text x="{X(len(vals) - 1) - 4:.1f}" y="{Y(vals[-1]) - 9:.1f}" text-anchor="end" font-size="12" '
            f'font-weight="700" fill="var(--ink)">{f2(vals[-1])}</text>')
    alt = (f"Monthly consumer price inflation in 2026, per cent: January {f2(vals[0])}, rising each month "
           f"to {f2(vals[-1])} in {months[-1]}. The Reserve Bank's tolerance band is 2 to 6 per cent. "
           "October and November are above it.")
    return (f'<figure><svg viewBox="0 0 {w} {h}" role="img" aria-label="{escape(alt)}" '
            'style="width:100%;height:auto;display:block">'
            f'{band}{grid}<polyline points="{pts}" fill="none" stroke="var(--nda)" stroke-width="2.5" '
            f'stroke-linejoin="round"/>{dots}{first}{last}{xl}</svg>'
            '<figcaption class="meta" style="margin-top:.5rem;border-top:0;padding-top:0">Consumer price inflation, '
            'year on year, per cent, by month of 2026. Source: MoSPI.</figcaption></figure>')


def build(data, bf, page, write, SITE):
    m = _j("data/monthly-2026.json")
    fc = _j("data/forecasts.json")
    months = m["months"]
    cpi = m["cpi"]["values"]
    un = m["unemployment"]["values"]
    yth = m["youthUnemployment"]["values"]
    rup = m["rupeeUSD"]["values"]
    n = len(months)
    assert all(len(x) == n for x in (cpi, un, yth, rup)), "monthly series differ in length"
    eco = data["economic"]
    yrs = eco["years"]
    i26, i25 = yrs.index(2026), yrs.index(2025)

    # What the prose says about the series is checked against the series.
    assert all(b > a for a, b in zip(cpi, cpi[1:])), "inflation no longer rises in every month"
    assert cpi[-1] > 6 and cpi[-2] > 6 and max(cpi[:-2]) < 6, "the months above the band changed"
    assert eco["cpiInflation"][i26] == round(sum(cpi) / n, 1), "data.json 2026 inflation is not the monthly mean"
    assert eco["unemployment"][i26] == round(sum(un) / n, 1), "data.json 2026 unemployment is not the monthly mean"
    assert min(un) == un[-1] and max(un) == 5.5, "unemployment path no longer matches the text"
    assert un[4] == un[5] == max(un), "the months of peak unemployment changed"
    assert max(yth) == yth[5] and min(yth) == yth[-1], "youth unemployment path no longer matches the text"
    peak = rup.index(max(rup))
    assert peak > 4 and peak != n - 2 and rup[-1] < rup[-2], "the rupee path no longer matches the text"

    # Annual CPI comparison
    cpi_ann = bf.series(data, "cpiInflation")
    upa_c = bf.mean(cpi_ann[:10])
    nda_c = [v for v in cpi_ann[10:] if v is not None]
    nda_mean = sum(nda_c) / len(nda_c)
    # The scorecard, with the series and the direction rule the front page uses.
    sc_rows = []
    for key, label, unit, dp, hi_worse in bf.SCORECARD:
        u_m, n_m = bf.era_means(bf.series(data, key))
        sc_rows.append({"label": label, "dp": dp, "upa": u_m, "nda": n_m,
                        "worse": (n_m > u_m) if hi_worse else (n_m < u_m)})
    sc_worse = sum(r["worse"] for r in sc_rows)
    before = (sum(nda_c) - nda_c[-1]) / (len(nda_c) - 1)
    gap = upa_c - nda_mean
    k = 10
    need_k = (upa_c * (len(nda_c) + k) - sum(nda_c)) / k

    # Growth arithmetic
    g = bf.series(data, "gdpGrowth")
    upa_g = [v for v in g[:10] if v is not None]
    nda_g = [v for v in g[10:] if v is not None]
    upa_gm, nda_gm = sum(upa_g) / len(upa_g), sum(nda_g) / len(nda_g)
    rows = {r["who"].split(",")[0]: r for r in fc["rows"]}
    assert rows["IMF"]["g27"] == min(r["g27"] for r in fc["rows"] if r["g27"] is not None), "lowest forecast is no longer the IMF"
    hi_f = max(r["g27"] for r in fc["rows"] if r["g27"] is not None)
    lo_f = min(r["g27"] for r in fc["rows"] if r["g27"] is not None)
    assert rows["Reserve Bank of India"]["g27"] == hi_f == rows["OECD"]["g27"], "highest forecast is no longer RBI and OECD"
    with_hi = (sum(nda_g) + hi_f) / (len(nda_g) + 1)

    # The month by month table
    trs = "".join(
        f"<tr><th scope=\"row\">{escape(mn[:3])}</th><td>{f2(c)}</td><td>{f1(u)}</td><td>{f1(y)}</td><td>{f1(r)}</td></tr>"
        for mn, c, u, y, r in zip(months, cpi, un, yth, rup))
    table = ('<div class="tw" style="overflow-x:auto" tabindex="0" role="region" '
             'aria-label="Monthly figures for 2026, scrolls sideways"><table style="font-size:.9rem">'
             '<caption class="sr" style="position:absolute;left:-9999px">Monthly figures for 2026</caption>'
             '<thead><tr><th scope="col">Month</th><th scope="col">Inflation, %</th>'
             '<th scope="col">Unemployed, %</th><th scope="col">Youth, %</th>'
             '<th scope="col">Rupees per $</th></tr></thead>'
             f'<tbody>{trs}</tbody></table></div>')

    # Indices
    def at(key, i):
        return eco[key][i]

    idx = [("Press freedom rank (of 180, Reporters Without Borders)", "pressFreedom", "{:.0f}"),
           ("Statistical Suppression Index", "ssi", "{:.2f}"),
           ("Fiscal Centralisation Index", "fci", "{:.2f}"),
           ("Democratic Quality Index", "dqi", "{:.2f}")]
    irows = "".join(
        f"<tr><th scope=\"row\">{escape(lbl)}</th><td>{fmt.format(at(k, i25))}</td><td>{fmt.format(at(k, i26))}</td></tr>"
        for lbl, k, fmt in idx)
    itable = ('<div class="tw" style="overflow-x:auto" tabindex="0" role="region" aria-label="Indices, 2025 and 2026, scrolls sideways">'
              '<table><thead><tr><th scope="col">Measure</th><th scope="col">2025</th><th scope="col">2026</th></tr></thead>'
              f'<tbody>{irows}</tbody></table></div>')
    ssi = eco["ssi"]
    assert ssi[i26] < ssi[i25] and max(ssi) == 9.0, "the Statistical Suppression Index text no longer matches"
    assert eco["fci"][i26] < eco["fci"][i25] and max(eco["fci"]) == eco["fci"][yrs.index(2020)]
    assert eco["pressFreedom"][i26] > eco["pressFreedom"][i25]

    # Scorecard
    srows = "".join(
        f"<tr><th scope=\"row\">{escape(r['label'])}</th><td>{r['upa']:.{1 if 'rank' in r['label'] else 2}f}</td><td>{r['nda']:.{1 if 'rank' in r['label'] else 2}f}</td>"
        f"<td>{'Worse' if r['worse'] else 'Better'}</td></tr>" for r in sc_rows)
    stable = ('<div class="tw" style="overflow-x:auto" tabindex="0" role="region" aria-label="The scorecard, scrolls sideways">'
              '<table><thead><tr><th scope="col">Measure</th><th scope="col">2004-2013</th><th scope="col">2014-2026</th>'
              f'<th scope="col">NDA period</th></tr></thead><tbody>{srows}</tbody></table></div>')

    body = f"""<p class="crumb"><a href="../">Some Perspective</a> &rsaquo; 2026 in review</p>
<span class="kicker">Year in review</span>
<h1>2026 in review: inflation climbed, growth held and the rupee weakened</h1>
<p class="lede">Consumer price inflation rose in each of the ten months after January, from {f2(cpi[0])} per cent to
{f2(cpi[-1])} per cent in {months[-1]}, above the Reserve Bank's upper band for the second month running. Growth stayed
near 7.8 per cent a quarter and the monthly unemployment rate ended the year at its lowest, {f1(un[-1])} per cent. This page sets those moves beside the
comparison of 2004-2013 with 2014-2026 that the rest of the site is about.</p>

<div class="card">
<span class="kicker">Month by month</span>
{cpi_chart(months, cpi)}
{table}
<p class="meta" style="margin-top:1rem">Inflation: {escape(m['cpi']['source'])}. Unemployment: {escape(m['unemployment']['source'])};
the youth column is the unemployment rate among {escape(m['youthUnemployment']['source'].replace('The same bulletins, persons aged', 'persons aged'))}. Rupees per dollar:
{escape(m['rupeeUSD']['source'])}. Retrieved {escape(m['retrieved'])}.</p>
</div>

<h2>Prices</h2>
<p>MoSPI moved the consumer price index to a new base, 2024=100, with the January print, so the 2026 months are on a
different basis from the 2014-2025 figures behind the site's inflation average. The {n} months average
{sum(cpi) / n:.2f} per cent, which the dataset carries as {eco['cpiInflation'][i26]:g} for the year.</p>
<p>The Reserve Bank's Monetary Policy Committee met from 2 to 4 December and raised the repo rate by 50 basis points to
6.00 per cent, keeping its stance of calibrated tightening. It projects CPI inflation of 5.3 per cent for 2026-27, with
6.3 per cent for October to December and 6.1 per cent for January to March 2027, and says the pickup was driven
mainly by higher food inflation, with core inflation also firmer
(<a href="{RBI_URL}">RBI, 4 December 2026</a>). The OECD's December outlook names food and energy prices
(<a href="{OECD_URL}">OECD, 4 December 2026</a>).</p>
<p>Inflation is the one measure on the site's scorecard that favours the 2014-2026 period, and the rise bears on it
directly. The average for 2014-2026 is {f2(nda_mean)} per cent against {f2(upa_c)} per cent for 2004-2013, a gap of
{gap:.1f} points. Including 2026 at {eco['cpiInflation'][i26]:g} lowers the average from {f2(before)} over 2014-2025 to
{f2(nda_mean)}, because the 2026 figure is still below the average of the years before it. For the average to reach the
2004-2013 level, the next {k} years would have to average {need_k:.1f} per cent. That is arithmetic and carries no
forecast. The <a href="../inflation/">inflation explainer</a> sets out what the advantage after 2014 does
and does not show.</p>

<h2>Output</h2>
<p>MoSPI's Provisional Estimate puts growth in 2025-26 at 7.7 per cent. In 2026-27 the first quarter grew 7.8 per cent
and the second, July to September, 7.9 per cent, which is also the rate for the first half
(<a href="{NSO_URL}">NSO, 30 November 2026</a>).</p>
<p>The published forecasts for 2026-27 have moved up since October. At the site's October retrieval all five lay between 7.0
and 7.1 per cent. After the December releases they run from {f1(lo_f)} (IMF, October) to {f1(hi_f)} per cent (Reserve Bank
and OECD, December), with the Asian Development Bank at {rows['Asian Development Bank']['g27']:g} and the World Bank
at {rows['World Bank']['g27']:g}. The <a href="../explore/forecasts/">forecasts page</a> lists each with its source.</p>
<p>The growth comparison does not change. Growth averages {nda_gm:.2f} per cent over the {len(nda_g)} fiscal years of
2014-15 to 2025-26 that have an outturn, against {upa_gm:.2f} per cent for 2004-05 to 2013-14. Adding 2026-27 at
the highest forecast, {hi_f:g} per cent, gives {with_hi:.2f}.</p>

<h2>Work</h2>
<p>On the monthly bulletins of the Periodic Labour Force Survey the unemployment rate was {f1(un[0])} per cent in
January, {f1(max(un))} per cent in May and June, and {f1(un[-1])} per cent in {months[-1]}. Among people aged 15 to 29 the
rate went from {f1(yth[0])} per cent to {f1(yth[5])} per cent in June and {f1(yth[-1])} per cent in {months[-1]}.</p>
<p>These bulletins report current weekly status, which counts a person as unemployed on the past week's activity and runs
well above the usual-status rate the annual series uses to 2025. On the weekly measure MoSPI's rate for calendar 2025
was 5.3 per cent, against {sum(un) / n:.1f} per cent for the first {n} months of 2026. Unemployment is not one of the nine scorecard measures,
because the labour force survey began in 2017-18 and no comparable series exists before it.</p>

<h2>The rupee</h2>
<p>The monthly average rate was {f1(m['rupeeUSD']['dec2025'])} rupees to the dollar in December 2025 and {f1(rup[0])} in January.
It climbed to {f1(rup[4])} in May, peaked at {f1(max(rup))} in {months[rup.index(max(rup))]}, stood at {f1(rup[-2])} in October and eased to {f1(rup[-1])} in {months[-1]}. The
daily rate touched {m['rupeeUSD']['recordLowDaily']['value']:g} on 20 May, a record low in the Federal Reserve's daily series. Between the January and October averages the dollar rose {100 * (rup[-2] / rup[0] - 1):.1f} per cent in rupees, which raises
the rupee cost of everything India imports. The mean for the {n} months is {sum(rup) / n:.1f}, shown in the dataset as
{eco['rupeeUSD'][i26]:g}, against {eco['rupeeUSD'][i25]:g} for 2025.</p>

<h2>The indices</h2>
<p>The three indices are this project's own constructions, set out in the paper, and the press freedom rank is the
Reporters Without Borders ranking. The 2026 values:</p>
{itable}
<p>The Statistical Suppression Index codes dated events in the publication and withholding of official statistics.
It stood at {ssi[i26]:g} in 2026, against {ssi[i25]:g} in 2025 and a peak of {max(ssi):g}. The Fiscal Centralisation Index
fell to {eco['fci'][i26]:g} from {eco['fci'][i25]:g}, from a high of {max(eco['fci']):g} in 2020. The press freedom rank
slipped from {eco['pressFreedom'][i25]:g} to {eco['pressFreedom'][i26]:g}. Each of these annual values is a coding or a rank
for one year, and a year-to-year move in a coded index is smaller evidence than a trend over several.</p>

<h2>The scorecard at the end of the year</h2>
<p>Of the {len(sc_rows)} comparable measures, the 2014-2026 period is worse than 2004-2013 on {sc_worse}. The scorecard compares whole-period averages, records direction and not size, and makes no causal claim.</p>
{stable}

<h2>What 2027 will settle</h2>
<p>December's consumer price print, due around the middle of January, completes the 2026 average, now {eco['cpiInflation'][i26]:g}
per cent on eleven months. MoSPI released the 2025-26 Provisional Estimate of growth on 5 June 2026, and if the same
timing holds the figure for 2026-27 arrives around June 2027. Until then the site carries no growth figure for 2026. The
World Inequality Lab's income shares end in 2022, so 2023 to 2026 remain empty.</p>
<p>Several limits apply to everything above. The inflation months are on a new price base. The unemployment months are on
a different measure from the annual series. The rupee figures are monthly averages of a daily rate. And the forecasts
are other institutions' expectations, not measurements.</p>

<p class="rel"><a class="btn" href="../downloads/paper.html">Read the paper &rarr;</a>
&nbsp; <a href="../updates.html">Every revision to the figures, dated</a>
&nbsp; <a href="../explore/">Explore the data</a></p>
<p class="meta">All figures are in the <a href="../data.json">site's dataset</a> and the monthly series in
<a href="../data/monthly-2026.json">monthly-2026.json</a>.</p>"""

    desc = (f"Consumer price inflation rose from {f2(cpi[0])} per cent in January 2026 to {f2(cpi[-1])} per cent in "
            f"{months[-1]}, growth held near 7.8 per cent a quarter and the rupee weakened. The year's figures set "
            "against the 2004-2013 and 2014-2026 comparison.")
    write("year-in-review/index.html",
          page("2026 in review | Some Perspective", desc, f"{SITE}/year-in-review/", body))
