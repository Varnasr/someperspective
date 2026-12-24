# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

> Note: the entry marked `[3.0.0 — ROLLED BACK]` further down describes the
> monolith→split build that never shipped to live traffic. The service-worker
> cache trapped browsers on the broken build; a cleanup rides in-page and the
> shipping line continued at `2.x`. Do not treat any `3.0.0` item as active.

## [2.60.0] - 2026-12-24

### Added
- A page, 2026 in review (`/year-in-review/`, built by `tools/year_review.py` from `data/monthly-2026.json`, `data.json`, `data/forecasts.json` and `replication_output.json`). The build stops if a described move stops being true. `data/monthly-2026.json` holds the monthly inflation, unemployment, youth unemployment and rupee series and is refreshed by hand.
- Response headers in `netlify.toml`: `X-Content-Type-Options`, `Referrer-Policy`, `X-Frame-Options: SAMEORIGIN` and `Permissions-Policy`. There is no Content-Security-Policy, because the pages carry inline styles and scripts.
- `tools/check_data_parity.py` compares Appendix B of the paper with `data.json` for 2014 to 2026.

### Changed
- CPI inflation for 2026 is now 4.4%, the average of the eleven monthly prints from January to November 2026 on the 2024=100 base. It was 4.2% over ten months. November's print was 6.17%, up from 6.09% in October. The NDA-period average moves from 4.85% to 4.86%, and the gap to the UPA average of 7.98% stays at 3.1 points. The scorecard count is unchanged.
- Unemployment for 2026 stays at 5.1% on eleven PLFS monthly bulletins (November 4.7%); MoSPI's data service returns the March bulletin again. Youth unemployment averages 15.2% over the eleven bulletins. The 2026 rupee average covers January to November and is 94.0.
- Forecasts: the Reserve Bank (4 December), the OECD (4 December) and the Asian Development Bank (9 December) rows are replaced. The outturn line carries the second-quarter growth of 7.9% (NSO, 30 November 2026).

### Fixed
- Appendix B of the paper showed 4.0% for 2026 CPI inflation, the figure from the September update. It is 4.4%.

## [2.59.0] - 2026-12-01

### Changed
- CPI inflation for 2026 is now 4.2%, the average of the ten monthly prints from January to October 2026 on the 2024=100 base. It was 4.0% over nine months. October's print was 6.09%, up from 5.54% in September (MoSPI, 12 November 2026). The NDA-period average moves from 4.83% to 4.85%, and the gap to the UPA average of 7.98% narrows from 3.2 to 3.1 points. The scorecard count is unchanged.
- Unemployment for 2026 stays at 5.1%, now the average of ten PLFS monthly bulletins from January to October 2026 on the current weekly status measure. October's rate was 4.9%. MoSPI's data service no longer returns a March figure, so March keeps the 5.1% retrieved in October. Youth unemployment averages 15.3% over the nine bulletins it returns.
- The 2026 rupee average now covers January to October and is 94.1 to the dollar, still shown as 94.

## [2.58.0] - 2026-10-31

### Fixed
- The front page said growth was higher once the pandemic year was left out and did not say that the earlier decade had a crisis year of its own. With 2008-09 left out of the UPA decade and 2020-21 out of the NDA period the averages are 7.2% and 7.3%, and with the rebound years 2009-10 and 2021-22 left out as well, 7.15% and 7.05%. The headline finding, the scorecard note, the primer and section 9.3 of the paper now give both. The scorecard count is unchanged.

### Added
- A front-page section, "What would change these conclusions", drawn from sections 6.10.2, 8, 9 and 10.7 of the paper.

### Changed
- The scorecard note states which measures are compared, how the averages are taken and what the count does not show.
- Reader-facing text no longer describes the build: `data.json`, scripts, CI and layout mechanics were removed from the front page, the data pages, the care and inflation notes, the primer sources, one walkthrough slide and the updates log. The paper, methodology and appendix are unchanged apart from section 9.3.

## [2.57.0] - 2026-10-19

### Changed
- CPI inflation for 2026 is now 4.0%, the average of the nine monthly prints from January to September 2026 on the 2024=100 base. It was 3.8% over eight months. The NDA-period average moves from 4.82% to 4.83%.
- Unemployment for 2026 is now 5.1%, the average of the nine PLFS monthly bulletins from January to September 2026, on the current weekly status measure. It was 5.2%. Youth unemployment on the same monthly measure averages 15.3% over the nine months.
- The IMF row on the forecasts page now carries the October 2026 World Economic Outlook: 7.0% growth for 2026-27 and for 2027-28, and 5.0% consumer price inflation for 2026-27, on India's fiscal year. It had the July Update's 6.4% and 6.7%. All five published forecasts for 2026-27 now lie between 7.0% and 7.1%.

## [2.56.0] - 2026-10-12

### Added
- Every page has its own link-preview card, drawn from the page's own title, summary and first chart in the site's split design, so a link shared on WhatsApp, X or LinkedIn shows what the page says. The cards are rebuilt by tools/build_og.py and CI fails when one is out of date.
- Every page has a share row: WhatsApp with the title, summary and link already written, X, LinkedIn, email, and a copy-link button where the browser allows it. The links load nothing from those services until a reader taps one.
- Structured data for search engines: each topic page under /explore/ is described as a dataset (licence, coverage, the series it measures and the CSV and JSON downloads), and the working paper as a scholarly article.

### Removed
- The old social card (og-preview.png), which showed the earlier design and figures since corrected.

## [2.55.0] - 2026-10-12

### Added
- The forecasts page now shows what each published GDP forecast for 2026-27 does to the NDA-period average. With any of them the average stays below the UPA decade's 6.82%; matching it would need 14.3% growth in 2026-27.
- The site's own projections, to 2026, for three series no institution forecasts: the top 1% and bottom 50% income shares and formal-job coverage. Three simple models are scored by a rolling-origin back-test, the winner is used, and each projection carries an 80% interval built from its past errors. They are drawn as hollow markers with a shaded interval and never enter an average. The site does not forecast GDP or inflation itself.

## [2.54.1] - 2026-10-12

### Added
- The four accounts from the old dashboard are back, on a page of their own: three from the author's fieldwork interviews, with the quotations as recorded, and one from the public record. Each sits beside the charts of the series it relates to. The account of the withheld consumption survey now dates MoSPI's decision correctly (15 November 2019).

### Fixed
- The writing check now reads every /explore/ page and the primer, forecasts and fieldwork sources.

## [2.54.0] - 2026-10-10

### Changed
- The data pages are rebuilt in the site's design. The 16-tab dashboard is replaced by one page per topic (growth and prices, work, income shares, democracy, official statistics, the Union and the states), a sortable states table, a two-series comparison, a primer and a sources page, all generated from data.json. Old dashboard links forward to the page that now holds the material.
- The 2030 trajectory scenarios are replaced by a page of published forecasts for 2026-27 and 2027-28 from the RBI, the World Bank, the OECD, the ADB and the IMF, each quoted from the publication. The site makes no forecast of its own.
- Every analysis page now carries charts of its own series and links to the topic page behind it. Analyses whose titles had changed get new addresses that match them; the old addresses forward.
- The site has a logo and a favicon: the page split drawn as a mark.

### Removed
- The dashboard's three worker stories, which quoted named people with no interview record, and two methodology charts drawn from figures the indices do not compute.

### Fixed
- GDP growth for 2023-24, 2024-25 and 2025-26 is 7.2, 7.1 and 7.7%, as MoSPI's releases of 27 February and 5 June 2026 give them. The site had 7.3, 7.2 and 7.8, the values MoSPI's data API returns. The NDA-period average is 6.20% (7.29% without 2020-21).
- CPI inflation for 2025 is 2.4%, the change in the annual average index, the convention used for every other year. The NDA-period average is 4.82%.
- The 2026-27 fiscal deficit (4.3%) and NITI's 2020-21 gig-worker figure (7.7 million) are a Budget Estimate and a projection. They are now drawn as hollow markers beside the observed series and left out of every average.
- The paper: the 2026-27 deficit is below the earlier era's average; the current-account deficit was 0.6% of GDP in 2025-26; the services surplus about $217 billion; the CPI weights are MoSPI's (housing and utilities 17.67%, transport 8.80%, health 6.10%); the recruitment figures cover central government, 2014-15 to 2021-22; the April 2026 delimitation amendment that failed is recorded; the 2013-14 growth figure was later revised to 6.4%; and a robustness check on the RSF country count is added.
- Sector shares use the 2022-23 national accounts base and PLFS 2025; the goods deficit and FPI outflow use the RBI balance of payments; states are grouped by zonal council.
- The front page: the growth series joins two national-accounts bases (it had said three); RSF ranked 167 to 179 countries in the UPA years; the fiscal index is higher after 2014 because of GST and the 2020 borrowing conditions, while the measured ratios were slightly more centralised before.
- The downloads: the share of workers in regular jobs with social security (10.1%) replaces a residual presented as a count of workers without cover; worked examples are labelled as made up; the policy brief no longer sets deadlines it did not model; the licence notice states that CC BY allows commercial use; the research package lists what its files contain and now includes the index code and the master dataset.
- The care valuations name their sources, and the EPW range, which could not be traced to the article, is labelled as reported.

## [2.53.2] - 2026-10-10

### Fixed
- The SSI's NDA-period mean is 4.7846, which rounds to 4.78; the paper, technical appendix, METHODOLOGY, data dictionary and the 2.52.0 update note said 4.79. Every other quoted index average was recomputed and holds (DQI 0.37, FCI 0.43, FCI on the four ratios 0.49 against 0.45, SSI without the census stream 3.57, SSI cut 20% 3.83).
- One title for the paper: *Growth Without Accountability: Measuring India's Institutional and Distributional Transformation, 2004-2026*. The executive summary, the research package and the dashboard's citation metadata still carried *Narratives, Numbers, and Democratic Accountability*.
- The dashboard's touch icon and the web-app manifest still carried the old orange; the manifest description had an em dash.

## [2.53.1] - 2026-10-10

### Fixed
- Phones: below 700px the text panels ran at full width with two 12px slivers of field at the edges. Text now runs on plain paper with a 16px margin, and the split stays only where it carries data: the era header, the scorecard rows and the charts. The three indices stack as number beside description. Same treatment on the analysis pages, explainers, walkthrough and downloads.

## [2.53.0] - 2026-10-10

### Changed
- Redesign: every page is split at 10/23 of its width, the UPA decade's share of 2004-2026, with a teal field on the left, a violet field on the right and an ink seam. Text sits in flat slabs; one type family, Archivo. The burnt-orange accent and the serif are gone.
- The front page is a reading page generated from the data by `tools/build_front.py`: the scorecard with a sparkline under each pair, six findings whose charts cross the seam at 2013/2014 and the three indices, with the declared interest as a note in the footer. CI checks it is current.
- The declaration of interest now says the author is a former Manmohan Singh Fellow of the AIPC and that this work began before the fellowship (README, CITATION, paper, dashboard, walkthrough, media kit).
- The dashboard moved to `/explore/`; links to `/#tab` forward there. Analysis pages, explainers and the walkthrough link to it directly, and the sitemap lists it.
- Tokens: `--accent` is now ink; `--upa`, `--nda`, `--field-upa`, `--field-nda` added, plus `--good` and `--bad` on the downloads pages. `tools/check_palette.py` measures the new pairs.

### Fixed
- Dashboard, found by axe tab by tab: four Tailwind inks under 4.5:1 on grey panels, a grey with no dark value at 2.37:1, and four sideways-scrolling blocks a keyboard could not reach.

## [2.52.0] - 2026-10-10

### Fixed
- Full fact check: nine read-only verification passes (index.html in two halves, data.json primer blocks, paper in two halves, features and walkthrough, explainers and docs, downloads, data series), then file-partitioned fixes.
- `gdpGrowth`: fiscal-year-starting convention, latest MoSPI estimates, 2022-23 base from 2023; `eraHistory` 2005-2006 from the current World Bank series. `cpiInflation`: calendar years; 2025 2.2. `unemployment` 2014, 2016 empty. Basis-break marker for GDP at 2023.
- SSI employment and consumption streams dated to the events; NDA mean 4.79.
- `international.press2014/press2026` corrected to RSF files.
- `data/society_communal_incidents.csv` rebuilt (MHA 2004-2017); `data/sanitation_odf_verified.csv` rebuilt (published figures); incarceration and exam CSVs deleted with their charts.
- data.json primer blocks, index.html, paper, features, walkthrough, explainers, README, METHODOLOGY, data dictionary and all hand-written downloads corrected to sources.

## [2.51.0] - 2026-10-10

### Fixed
- FCI rebuilt from published inputs: C1 cess+surcharge % GTR (15th FC Table 3.8; Receipt Budgets), C2 devolution % GTR (16th FC Annexure 7.1; Budget at a Glance), C3 states' own revenue % revenue receipts (RBI Handbook Table 94), C4 non-FC grants % transfers (16th FC Annexure 7.1). Missing years empty; FCI averages available components. UPA 0.30, NDA 0.43 (C1-C4 alone 0.49 vs 0.45).
- `data/state_finances_cess_share.csv` replaced with published values (2011-2026); CSV charts handle empty years.
- DQI inputs: Freedom House (UPA years, 2024-2025) and RSF 2012 corrected; V-Dem verified against v16.
- Employment elasticity claims corrected to RBI WP 06/2014 and ORF; appendix A5 rebuilt; unsourced 80% and 45% figures replaced with ILO-IHD IER 2024.
- `downloads/methodology.html` sections 1, 4, 5, 7, 8 rewritten to what the project does.
- `data/SP_masterdataset.csv` written by `tools/build_master.py` (CI `--check`); unsourced columns dropped. `replication_code.py` and `.R` rewritten to run against it; the Python script runs in CI.
- `rupeeUSD` 2023 82 to 83 (Fed H.10).

### Changed
- SSI 2026 census severity 1.0 to 0.3 (scheduled delay): SSI 2026 6.4 to 4.65.

## [2.50.0] - 2026-10-10

### Fixed
- `formalEmployment` and `informalEmployment` derived from MoSPI PLFS (regular wage share x share with any social security): 2017-18 11.5 to 2022-23 9.6 to 2023-24 10.1; other years null. The old 13.0 to 10.9 series and 'ten of twelve years' are gone from every page, the paper and the downloads.
- `top1Share` and `bottom50Share` 2014-2022 and `eraHistory` 2004-2013 from Bharti, Chancel, Piketty and Somanchi (2024), WIL WP 2024/09, statistical appendix; 2023-2026 null. Era averages: top 1% 20.39 vs 21.92, bottom 50% 16.75 vs 14.69; the eight-of-nine verdict holds. 'Twelve straight years' withdrawn.
- Primer 1951/1981 shares corrected to 11.5 (1951) and 6.1 (1982, the low); `bottom50WealthShare` 4 to 6.4; unsourced CMIE vs WID robustness row removed; media-kit timeline corrected.
- `rupeeUSD` 2026 94, `fiscalDeficit` 2026 4.3 (BE 2026-27), record low 96.8.
- Null-safe: tables, timeline tile, era bars, CSV export, scatter correlation, `_trendSlope`, `buildForecast`, trajectory charts, change cards, era averages.

## [2.49.0] - 2026-10-10

### Fixed
- `graduateUnemployment` replaced with MoSPI PLFS, usual status, graduates 15+ (api.mospi.gov.in): 2017-18 17.2 to 2023-24 13.0. The old series (18.5 rising to 26.5-31.0, "PLFS unit-level tabulation") matched no published figure. 2014-2016 and 2024-2026 are null: MoSPI publishes no graduate rate for them. The homepage tile shows the latest published year (13.0%, 2023-24) via `lastObserved()`.
- `youthUnemployment` replaced with MoSPI PLFS, usual status, 15-29: survey years 2017-2023, calendar 2024 and 2025 (17.8 to 9.9). 2014-2016 and 2026 are null; the 2026 monthly CWS average (15.4) is given in the source note only, because the youth charts carry no basis-break marker.
- "Graduate unemployment is five times the headline rate" becomes four times (13.0 against 3.2 on the same measure). "Youth unemployment peaked at 18% during COVID" becomes "has fallen from 17.8% to 9.9% since 2017-18"; the published series peaks in 2017-18. Slugs unchanged. The paper, the homepage, the forecast driver note and the README follow.

- `femaleLFPR` replaced with MoSPI PLFS, usual status, women 15+: 23.3 (2017-18) to 41.7 (2023-24), calendar 2024 40.3 and 2025 40.0. The old series (22.5 falling to 21.0, "PLFS ps+ss") contradicted PLFS. The analysis, Story 3, the paper (§6.11 and the PLI paragraph, now giving men's 79.1), the care explainer, the walkthrough, the technical appendix, the citizen guide and the policy brief follow.
- `gigWorkers` replaced with NITI Aayog (June 2022) Table 14: 2017-18 5.3, 2018-19 5.4, 2019-20 6.8, 2020-21 7.7 million. The old series (0.8 to 8.8) matched neither NITI's actuals nor its projections. Projected years are null. Analysis retitled "nearly tripled between 2011-12 and 2019-20" (2.5 to 6.8 million).
- `ruralIncome` replaced with NABARD NAFIS: two rounds, 2016-17 = 100 and 2021-22 = 126.8 (nominal +57.6%, deflated by CPI-Rural +24.2%). The old annual "NABARD" index (100 falling to 93, flat to 97) cannot exist; NAFIS has two rounds. Analysis retitled; Story 2 rewritten; the primer chart that used household income as a proxy for wages removed (its sourced text kept).
- Story 4: the consumption quotation attributed to P.C. Mohanan, the "last consumption survey 2011-12" line, the unsourced "108 reports" and "Rs 3 lakh crore" claims and an unattributed quotation removed; rewritten from the published record (resignation 28 January 2019 over PLFS 2017-18; consumption survey withheld November 2019; HCES 2022-23 published February 2024).

- The international V-Dem chart was titled "India Shows Steepest Decline", which the 2.39.0 correction made false (Turkey's proportional fall is larger). Now "largest absolute fall".

### Changed
- The three worker quotations in the data stories are attributed to primary research.

## [2.48.0] - 2026-10-10

### Data
- Unemployment 2026: 5.5 to 5.2, the average of the January to August 2026 PLFS monthly bulletins. These report current weekly status (CWS); 2014-2025 are usual status (ps+ss). The source note said "Usual Status" for the monthly figure, and `data_dictionary.md` said CWS for the whole series. Both are corrected, and the paper no longer reads the change of measure as a rise.
- CPI 2026: 4.45 (July print) to 3.8, the January to August 2026 average on base 2024=100. NDA-era mean 4.98 to 4.93.
- GDP 2026 (2025-26): 7.4 (First Advance Estimate, 2011-12 base) to 7.8 (Provisional Estimate, 2022-23 base). MoSPI no longer publishes the old base. NDA-era mean 6.08 to 6.11.
- The interactive explorer circles the 2026 point of all three and says which measure changed.

### Added
- `tools/refresh_monthly.py`: pulls the current year's PLFS monthly unemployment and CPI prints from api.mospi.gov.in, averages the months published, and writes `data.json`, the inline fallback in `index.html` and the source notes. Dry run by default; `--from FILE` replays saved responses. GDP is left out on purpose, because choosing between named estimates is a judgement and not an average.
- `tools/check_publish.py`: the Pages deploy now uploads only the site. It used to upload the whole checkout, which served `CLAUDE.md`, `.claude/`, the git hooks, `src/`, `tools/` and `ai-image-prompts.md`.
- `tools/check_writing.py`: fails on em dashes, "not only" and the stock vocabulary in every published page and its sources.
- `npm audit --audit-level=high` in CI. Overrides for `@parcel/watcher` 2.6.0 (drops the vulnerable `braces`) and `source-map-js` 1.2.2 take the audit from 5 high to 0; `styles.css` rebuilds byte-identical.

### Fixed
- Unemployment 2017-2020 re-mapped to MoSPI's published usual-status rates (agricultural year starting July of the year shown): 6.0, 5.8, 4.8, 4.2. The old series counted 2017-18 twice (6.0, 6.1), dropped 2019-20 (4.8) and carried an unsourced 7.1 for 2020. 2024 and 2025 are calendar-year rates. The source note also gives the 2025 CWS rate (5.3), the like-for-like comparison for 2026.
- "India's 5.1% unemployment rate is unusually low for the income level" claimed 6-10% for middle-income countries. ILO modelled estimates (WDI SL.UEM.TOTL.ZS) give India 4.2, lower-middle 4.5, middle 4.9 for 2025. Rewritten from that source; slug unchanged.
- Formal employment did not fall every year: it rose 11.4 to 11.5 in 2021 and held at 11.2 from 2023 to 2024. The paper and two analyses now say ten of twelve years.
- Stale pre-correction figures in the downloads: appendix table A6 (the crossed top 1% series from 2.33.0, now rebuilt from `data.json` with the unsourced decile, Gini and Palma columns removed), table A8 and the methodology DQI values (pre-2.39.0), the citizen guide's income table, the media kit's era GDP, the executive summary's press-freedom rank, the research package's MIT licence line, the README citation title and its "None declared" conflict line.
- The paper's structure paragraph pointed at Section 2 for the measurement problem (Section 3) and at 6.9 for inflation (6.10), and said a gap "narrows" from 0.18 to 0.19.
- The explorer caption repeated its first sentence and claimed GDP and inflation ran on a consistent basis through 2026.

### Changed
- The paper, the homepage, `data.json`, the analyses, the walkthrough, the explainers, the updates log, the methodology, the README and the downloads were rewritten to the owner's writing rules. About 550 em dashes, about 175 "X, not Y" turns and the stock vocabulary are gone. No figure changed in the rewrite.

## [2.47.0] - 2026-08-15

### Fixed — both explainers were buried
`/care/` had exactly **two** inbound links: one sentence mid-paragraph inside the *Reading
the Economy* tab, and one footer entry. `/inflation/` had five, but all of them inline in
prose. **Neither was in the navigation.** The same mistake as the walkthrough, made twice more.
- New **Explainers** dropdown in the top nav, rendering `<a>` items rather than tab buttons
  (these are pages, not tabs, so they cannot live in `tabGroups`).
- New card near the top of *What is This?*, above today's analysis, carrying both with blurbs.
- Both driven off a new `explainers` array, so the next one appears in the nav and on the
  landing page from a single line.
- The dropdown right-aligns below `sm` and is clamped to `calc(100vw-2.5rem)`. The first
  attempt at 240px `left-0` overflowed a 390px phone by **75px**, caught by re-measuring.

### Added — walkthrough slide 12
The deck now carries the argument rather than pointing at it. Placed directly after the
inflation slide, so the reader reaches the verdict holding both caveats about what the
headline figure contains. Deck is **18 slides**; all 7 charts still draw, no page errors,
no unresolved tokens (verified by walking every slide). The bullet previously added to the
limits slide is removed, the point now having a slide of its own.

### Fixed — counts typed into the page
"Seventeen slides", "17 slides", "All 36 analyses", "Analysis library (36)" — all stale or
about to be. Slide and analysis counts now come from the data.

## [2.46.0] - 2026-08-15

### Changed — the production-boundary argument runs through every document
It was on one page. Now it is where a reader will actually meet it.
- `downloads/methodology.html` — new §6.1 under Limitations, plus the boundary added to the
  critical-limitations list.
- `downloads/technical-appendix.html` — new **A4b**, with both Time Use Survey rounds
  tabulated by sex (minutes, participation, employment participation, caregiving), the
  derived 202→201 result shown as arithmetic, and all five valuations listed with methods.
  Added to the appendix contents.
- `downloads/executive-summary.html` — states before the Five Critical Findings that every
  growth figure below excludes this work.
- `downloads/citizen-guide.html` — plain-language version. Opens on the asymmetry: the
  accounts price a rent you never paid, and nothing for the person who cooked dinner.
- `downloads/policy-brief.html` — the concrete ask, under Statistical System Independence:
  a **household production satellite account**, noting the expensive part (the survey)
  already exists and has run twice.
- `downloads/media-kit.html` — quotable fact card: "289 min … counted in GDP at zero."
- `data/walkthrough.json` — limits slide names it, since it limits every figure in the deck.
- Paper §6.11 rewritten.

### Added
- New standing analysis, "GDP counts the rent on your flat, not the cooking", with its own
  permalink. Library is now **37** pieces.
- The visible analysis count is bound to `dailyFeatures.length` instead of the literal `36`
  in two places, so it stops going stale when the library grows. "Analysis library (36)" in
  the footer is now just "Analysis library".

### Changed — voice
`/care/` and paper §6.11 rewritten. The first draft read as machine prose: em-dashes
throughout, repeated "not X, it is Y", rule-of-three lists, uniform paragraph lengths, a
closing flourish. Measured on the rewrite: **0 em-dashes** (was a dozen), 0 instances of the
"not X, it is Y" construction, 0 filler intensifiers, mean sentence length 11.4 words across
a 1–28 word range, with fragments doing work ("Zero." / "One minute." / "Five years.").
Word count down from 1,681 to 1,230 saying the same things.

### Removed
- The page previously credited the reader whose question prompted it. Removed from the page,
  the updates feed and this changelog. The work is the author's own.

## [2.45.0] - 2026-08-15

### Added — `/care/`, the production boundary
The site already examined how GDP is *compiled* — the disputed 2015 revision, at length in
§8.4 and weighted in the SSI. It said nothing about what GDP counts as production in the
first place, beyond a single sentence about unpaid care work.
- New generated page at `/care/`, sourced from `data/care.json` via `build_care()`,
  sitemap priority 0.9. The argument: the SNA production boundary is a convention, not a
  discovery — it **imputes rent for an owner-occupied dwelling** and records **zero** for
  the care performed inside it.
- Paper gains **Section 6.11**, same argument at length. Paper now ~18,900 words.

### Data — NSO Time Use Surveys 2019 and 2024
New `careEconomy` block in `data.json`, transcribed from the published results.
- Unpaid domestic services, ages 15–59, minutes/day **among participants**:
  women **299 → 289**, men **97 → 88**.
- Participation: women **81.2% → 83.9%**, men **26.1% → 45.8%**.
- Caregiving 2024: participation W **41%** / M **21.4%**; minutes W **140** / M **74**.
- Employment participation: women **21.8% → 25.0%**, men **70.9% → 75.0%**.

**The computed finding, which is sharper than any of the raw numbers:** men's
participation nearly doubled, but minutes fell for both sexes, so the participant gap went
from **202 minutes to 201 — one minute in five years**. More women moved into paid work;
the unpaid work was not meaningfully redistributed.

### Added — the valuation range, published rather than resolved
Five published Indian estimates, **7.5% to 36% of GDP**, a factor of ~4.8 driven almost
entirely by valuation method: SBI Ecowrap 2023 (minimum wage, 7.5%), MWCD 2024 submission
(15–17%), generalised opportunity cost 2019-20 (24.6%), EPW 2024 for 2022-23 (26–36%),
replacement cost 2019-20 (32.4%). The page tabulates all five with methods named and
**publishes no preferred figure**.

### Changed — the effect on this project's own employment numbers
Female LFPR of ~21% is customarily read as an absence of work; the TUS records **83.9%** of
women aged 15–59 doing unpaid domestic work on the reference day. Both true. The
participation figure measures an absence of work *inside the boundary*. Now stated as such.

**No figure on the site is adjusted.** Every growth series remains official, on the official
boundary. The claim is about the boundary, not about the numbers computed within it.

## [2.44.0] - 2026-08-15

### Fixed — the header crushed itself on a phone
`<div class="flex justify-between items-center">` stayed a row at every width, so on a
390px screen the title block held roughly half the width and the theme/script controls
the rest. The subtitle wrapped to **six lines**. Now `flex-col sm:flex-row`: full width
for the title, controls on their own row beneath. Subtitle down to **three lines**.

### Fixed — 16px gutters read as text on the bezel
Tailwind's `px-4` gave 16px either side on phones. Raised to **20px** under
`@media (max-width: 640px)`, in its own width-only query so `pointer: coarse` tablets
keep `sm:px-6`. Selectors compounded with `.mx-auto` because `.px-4` is a class and beats
a bare element selector — the first attempt silently lost that specificity fight and
measured no change. Body text width 326px → 318px.

### Fixed — three copyright lines, three different answers
- `index.html` — "© 2025–2026 … Data through August 2026"
- `downloads/executive-summary.html` — "© 2025"
- `downloads/research-package.html` — "© May 2026 | India Political Economy Assessment"
  (a month-stamped copyright, and the retired project title)

All three now agree on 2025–2026. The main site's line writes its own end year from
`new Date().getFullYear()` with a static `2026` fallback if Alpine never initialises, and
takes the vintage from `data.json` via a new `dataUpdatedLong` getter — so it cannot go
stale on 1 January or drift after a data refresh.

Overflow re-checked at 320/360/390/414/480/640/768/1024/1440px across all tabs: 0px.

## [2.43.0] - 2026-08-15

### Added — `/inflation/`, a dedicated page on the one measure that improved
CPI averaged **4.98%** under the NDA against **8.05%** under the UPA — the single
cross-era row that goes the other way. A project reporting eight findings in its own
direction and disposing of the ninth in a paragraph has not earned the eight.
- New generated page at `/inflation/`, sourced from `data/inflation.json` via
  `build_inflation()` in `tools/build_site.py`. Six factors ordered by how much of the
  gap each explains, then the strongest case against the page's own conclusion, then the
  evidence that would overturn it. In the sitemap at priority 0.9.
- **New material, and it cuts against the government.** Central excise on petrol was
  ₹9.48/l and diesel ₹3.56/l in 2014; raised on **nine occasions between Nov 2014 and
  Jan 2016** — **+₹11.77/l petrol, +₹13.47/l diesel** — for the stated purpose of moving
  the gains from collapsing world oil prices into the exchequer rather than to the pump.
  So the measured disinflation is the *residual after the tax take*, and fiscal policy in
  that window acted to hold pump prices **above** what world prices would have delivered.
- Verified against source before publishing: Brent $115/bbl (Jun 2014) → <$30 (Jan 2016);
  86% crude import dependence; MPFA signed 20 Feb 2015, RBI Act amended by the Finance
  Act 2016, MPC constituted Sept 2016, 4% ±2%; CPI 2024=100 from the Jan 2026 print with
  food weight 45.86% → 36.75%.

### Added — paper Section 6.10
The same argument at full length, replacing the four-paragraph treatment inside §6.9,
with `6.10.1 The strongest case against this section` and `6.10.2 What would change our
reading`. States plainly that a consistent core-inflation series back to 2004 would
settle much of it, that this project does not have one, and that it will not imply the
test has been run. Paper is now ~18,200 words.

### Changed
- The one-line thesis ends "the one honest exception is inflation" in **four** places on
  the site; all four now link to the explanation.
- Footer resources and the walkthrough's inflation slide point at the page.
- Cross-reference in Declarations → Competing interests updated from §6.9 to §6.10.

## [2.42.0] - 2026-08-15

### Data — representation now measured on 2026 population, not the 2011 census
Seats are frozen on the 1971 census; using a 2011 population to compute people-per-seat
compounded one stale denominator with another and **understated the inequality**.
- Source: **National Commission on Population, "Population Projections for India and
  States 2011-2036"** (Report of the Technical Group on Population Projections, Registrar
  General of India, Ministry of Health & Family Welfare), **Table 21 — Projected Total
  Population as on 1st March, 2011–2036**, p.260. Transcribed verbatim from the published
  PDF and converted from '000 to crore.
- `states.items[].pop` → **`pop2011`** (census) + **`pop2026`** (projection). `perMP` now
  derives from `pop2026`; `perMP2011` retained so the change is visible per state.
- Effect on the headline: the best-to-worst representation gap widens from **1.64× to
  1.85×** — Kerala **1.81M** people per seat against Rajasthan **3.34M** (was 1.67M vs
  2.74M). Bihar moves 2.60M → **3.31M**, Uttar Pradesh 2.50M → **3.04M**.
- India total for context: **142.34 crore** projected for 2026; the 16 states here cover
  **90%** of it and 477 of 543 seats.

### Note — the irony is stated in the UI, not smoothed over
The best 2026 population figure available is a *projection*, and it is a projection
precisely because the 2021 census was never held. Whether a vote is worth the same across
India can now only be answered with an estimate. `states.popNote` says so on the page.

## [2.41.0] - 2026-08-15

### Added — `Your State`, a state-level view
The paper's own research agenda names state-level variation as item #1, and "what about
my state?" is the most common question a reader has that the site could not answer.
- New tab under **Data**, deep-linkable at `#your-state`. Pick a state; get a quotable
  sentence assembled from that state's row plus four figures: per-capita NSDP with rank
  and distance from the median, **people per Lok Sabha seat**, rupees returned per ₹100
  of Union tax paid, and projected seat change under a fresh delimitation.
- Three charts: income ranking and representation ranking (both with the selected state
  highlighted), and a per-capita-income × tax-return scatter on a log y-axis.
- **People per MP is computed here for the first time** — `pop(crore) × 10 / seats` — and
  it is the sharpest figure in the section. Seats are frozen on the 1971 census, so
  representation varies **1.64×** across these states: **1.67M** people per seat in Kerala
  against **2.74M** in Rajasthan.

### Changed — state data was fragmented across three blocks
`states` (income, seats, population, TFR), `stateReturns` (8 states) and `delimitation`
(4 states) were three unrelated objects used only by the citizen primer, so no reader
could see all four facts about one state together. `states.items` now carries optional
`ret` and `delim`, with `retNote` and `delimNote` for provenance. `stateReturns` and
`delimitation` are retained unchanged for the primer.
- The inline `PRIMER_FALLBACK.states` held only **7** of the 16 states. Now mirrors all
  16, so the flagship view still works when `data.json` cannot be reached.
- Missing values degrade to `—` with an explicit "not published for this state", rather
  than being hidden — coverage is 8/16 for tax returns and 4/16 for delimitation.

### Notes on provenance, stated in the UI
- Every population figure is **2011 Census**, the most recent India has. Representation is
  therefore measured with a fifteen-year-old ruler — this project's central argument
  arriving somewhere it cannot be avoided. Said plainly in the section.
- The tax-return figures are Praveen Chakravarty's estimates **for the AIPC** — the same
  party body in which the author holds a fellowship. Flagged in the section as a
  politically affiliated source on a politically contested question: direction well
  established, exact ratios contestable.

## [2.40.0] - 2026-08-15

### Added — the walkthrough was effectively hidden
The guided walkthrough — 17 slides, ~10 minutes, every figure drawn live from the
dataset — was reachable from exactly **two** places: a tile in a resource grid inside
the `What Next?` tab (the last tab of the last nav group) and one footer link. It is
arguably the best entry point for a first-time reader.
- Added to the **top navigation** as a pinned link after the featured tab, marked "10 min".
  It is a separate page rather than a tab, so it is an `<a>`, styled to match `.tab-btn`.
- Added a **card at the top of the `What is This?` tab**, above today's analysis.

### Fixed — an untrue claim on the updates page
`data/updates.json` opened with *"Every entry maps to a tagged release."* The repository
has **no tags and no releases** (verified against the GitHub API), so the claim was false.
Reworded to what is actually true: each entry corresponds to a published version, with
the technical detail in this changelog.

### Changed — README was three versions and one project title stale
Declared `v2.9.0` (actual: 2.40.0), titled *"India's Economic Transformation 2014-2026"*,
described the NDA period as ending 2025, and cited the retired work title. Rewritten:
current version, the declaration of interests, links to the walkthrough/paper/updates,
an accurate repository tree, and a table of the four guards that run in CI.

### Changed — dependencies
- `postcss` 8.5.15 → **8.5.26** (transitive via Tailwind; Dependabot #70).
  Verified safe: `styles.css` is **byte-identical** after the update.
- **Not** applied: `actions/configure-pages` v5→v6 and `actions/deploy-pages` v4→v5
  (Dependabot #15, #16, open since April). These are the actions that publish the site.
  Bumping them the same day as a launch risks breaking the deploy for no benefit; they
  should go in as their own change once traffic settles.
- `tailwindcss` remains on 3.4.19. v4 is available but is a rewrite with a new config
  format and different class semantics — a deliberate migration, not a version bump.
- `echarts` remains pinned at 5.6.0 (6.1.0 available). The pin carries an SRI hash, so
  moving requires regenerating it; v6 also changes several defaults this site relies on.

## [2.39.1] - 2026-08-15

### Fixed — the site was rendering at caption size on phones
Measured on a 390px viewport by walking every visible text node and weighting by
character count: **94.5% of visible text rendered at 12px or 14px; 0.4% at 16px.**
The v2.36.0 pass raised a 9px floor to 12px, which stopped text being *unreadable*
but left the whole page at caption size — 12px is a floor for incidental labels,
not a size to read prose at.
- Mobile scale moves up one step under `(pointer: coarse), (max-width: 640px)`:
  `.text-sm` 14 → **16px**, `.text-base` 16 → **17px**, `.text-xs` 12 → **13.5px**,
  and `p.text-xs` / `li.text-xs` (prose rather than labels) → **15px**.
- Exempted where size is load-bearing and a bump would overflow: table cells
  (12.5/13.5px), the tab bar (12.5/14px), chart containers, `code`/`pre`, chips.
- After: **87.6% of visible text ≥ 15px**, and **no prose run anywhere below 15px**
  (verified by re-walking every text node ≥60 chars).
- Horizontal overflow re-checked at **320/360/390/414/480/640/768/1024/1440px across
  all 14 tabs**: 0px everywhere.

### Fixed — 320px header overflow
The header row (title block + theme switcher + script toggle) was 24px wider than a
320px viewport, which is what makes a phone zoom the whole page out. Gap and margin
tightened below `sm`, and the row wraps under 340px.

### Fixed — cache correctness
- `styles.css` was linked without a cache-buster. GitHub Pages serves everything
  with `max-age=600`, so a returning visitor could pair newly deployed markup with a
  ten-minute-old stylesheet. Now `/styles.css?v=<version>`, with a CI check that
  fails if the query and the `version` meta drift apart.
- The walkthrough fetched `../data.json` and `../data/walkthrough.json` with no
  version query and no cache directive — the only same-origin data fetches on the
  site without them. Both now use `?v=<version>` and `cache: 'no-cache'`, matching
  the contract the main page already used.

### Removed
- `downloads/linkedin-post.txt` and `downloads/three-indices.png`, added for the
  launch post and no longer needed. Neither was linked from any page. The withdrawal
  is recorded in the public updates feed rather than made silently, since 2.37.0 had
  announced the PNG. The chart itself is unaffected — it is drawn live in the Three
  Indices section and exportable from there.

## [2.39.0] - 2026-08-15

### Fixed — the author's role, stated correctly
- The declaration named the wrong position. Corrected everywhere to **Manmohan Singh
  Fellow of the All India Professionals' Congress (AIPC), a department of the Indian
  National Congress**: `index.html` (declaration card + footer), `paper/paper.md`,
  `downloads/media-kit.html`, `data/walkthrough.json`, `data/updates.json` and the
  LinkedIn draft. The disclosure logic is unchanged — AIPC is a Congress body, so the
  interest in a UPA-vs-NDA comparison stands exactly as declared.

### Fixed — a headline figure that was wrong in eight places
- **"India's GDP grew at 6.8% annually since 2014"** appeared in `index.html` (×3),
  `executive-summary.html` (×3), `media-kit.html` (×2) and `technical-appendix.html`.
  It is not the published series on any basis: the arithmetic mean for 2014–2026 is
  **6.08%**, ex-pandemic **7.19%**, compound **6.0%**. The paper has reported 6.08 all
  along, so **the front page and the paper contradicted each other**. This error ran in
  the *government's* favour, unlike the others corrected today.
  - All instances now read **6.1%**, with **7.2% ex-pandemic** given alongside so 2020
    is not silently carrying the argument in either direction. The UPA comparator is
    corrected 7.7% → **7.1%** (computed 7.08). Appendix SD corrected 3.8% → **4.01%**.
- **Press freedom rank mislabelled by a year.** The executive summary quoted 161/180 as
  2024; 161 is 2023 and 2024 is 159. The metric panel now carries the latest year
  throughout (157/180 for 2026, top 1% 23.0% for 2026, +1.7pp cross-era).

### Changed — one citation, not five
- The same work was cited five ways: *"Some Perspective: India's Economic
  Transformation"* (index ×4), *"Narratives, Numbers, and Democratic Accountability:
  India 2004–2026"* (footer), *"…A Political Economy Assessment of India, 2014-2025"*
  (research package, `@article{raman2025india}`, year 2025), *"…India's Economic
  Transformation 2014-2026"* (`CITATION.cff`), and *"India Political Economy Dataset
  2014-2025"*. Unified on **Raman, V.S. (2026). _Some Perspective: India's Political
  Economy, 2004–2026._** The paper keeps its own distinct title.
- `CITATION.cff` also still carried `version: 3.0.2` (a rolled-back line) and a May 2026
  release date. Now `2.39.0` / `2026-08-15`.
- Assessment-period labels reading `2014-2025` corrected to `2004–2026` across the
  executive summary, media kit, policy brief, technical appendix and methodology.
  (The `2004-2025` labels on the five `data/*.csv` series charts are correct and kept —
  those series genuinely end in 2025.)

### Fixed — sitewide audit, desktop + phone
Every page rendered at 1280px and 390px and checked for script errors, failed requests,
HTTP ≥400, broken internal links, duplicate ids, horizontal overflow, skipped heading
levels, images without `alt`, links with no accessible name, and touch targets under
44px. Result before fixes: 89/100 page-viewport combinations clean. After: **98/100**,
the two remainders being false positives (bindings that are empty by design and the
`sr-only` skip link, 1×1 until focused).
- **`methodology.html` scrolled sideways on a phone** (417px in a 390px viewport).
  Cause: `.formula` was `display:inline-block` monospace and could not wrap, plus an
  unbreakable clone URL in `<code>`. Now `display:block; overflow-x:auto` and
  `overflow-wrap:anywhere`. Same guard applied to `technical-appendix.html`.
- **Contents links 19px tall** on `methodology.html` and `technical-appendix.html`, and
  the analysis-library tag link **13px tall**. All now 44px under `@media (pointer:coarse)`.
  These are navigation, so the WCAG 2.5.8 inline-text exception does not apply.
- **Skipped heading levels**: h2 → h4 in `citizen-guide.html` (14), `policy-brief.html`
  (7) and `media-kit.html` (6) — promoted to `h3.minor`, styled to the old h4 size so
  nothing moves. h1 → h3 on the homepage's daily-analysis card — now `h2`, size set by
  classes so the change is semantic only.

### Fixed — sharing and metadata
- Seven documents had **no description, no canonical and no Open Graph tags**, so a
  shared link rendered as a bare URL. All seven now carry description, canonical,
  og:*/twitter:* and the site preview image. `research-package.html` also had a
  duplicate description; removed.
- `research-presentation.html` declared `canonical` = the walkthrough while its meta
  refresh sent readers to the paper. Both now point at the paper.

### Added
- `check_docs_consistency.py` gains three value-before-year patterns
  (`161/180 Press Freedom Rank (2024)`, `23.0% Top 1% Income Share (2026)`,
  bottom-50% and graduate-unemployment cards). That ordering was uncovered, and it was
  hiding the mislabelled press-freedom year. Verified to fail on an injected wrong value.

## [2.38.0] - 2026-08-15

### Fixed — a false claim about the author
- **The footer said "No political affiliations." That was false.** The author is a
  Manmohan Singh Fellow of the All India Professionals' Congress (AIPC), a department of
  the Indian National Congress, and this project compares a Congress-led government
  (UPA) with its successor (NDA), concluding against the successor on eight of nine
  measures. On a site whose whole argument is that comparison,
  a denial of affiliation was the single most attackable sentence on it.
- Replaced with an affirmative **Declaration of interests**, carried in four places:
  - `index.html` footer (About column), with a link into the full statement;
  - a new `#declared-interests` card at the top of the Methodology tab;
  - `downloads/media-kit.html`, immediately after the 90-second brief, so a journalist
    hits it before quoting anything;
  - `paper/paper.md` → Declarations → Competing interests, rewritten in full;
  - a point on the walkthrough's "limits" slide.
- The declaration does **not** claim neutrality. It states the interest, states that the
  work is unfunded and that no party body commissioned, reviewed or approved it, and
  then rests on what is actually checkable: published data, published code, one script
  for both eras, the one contrary measure reported as contrary, and corrections published
  rather than made quietly.
- Related rewording: hero kicker "Independent · data-driven · unfunded" →
  "Unfunded · reproducible · interests declared"; footer strapline "Independent research"
  → "Self-funded research … Interests declared". `Independent` was doing work it cannot do.

### Fixed — two errors in this project's own V-Dem inputs, both in its favour
- **DQI components.** Two of the DQI's four inputs are V-Dem series. `DQI_COMPONENTS`
  held *approximated* values for both, systematically too high in the UPA decade:
  Liberal Democracy 0.555 for 2014 against a published **0.488**; Core Civil Society
  0.87 against a published **0.669**. Inflating the earlier baseline while leaving the
  later years roughly right exaggerated the measured decline. Both columns are now the
  published V-Dem series verbatim (`v2x_libdem`, `v2xcs_ccsi`).
  - Effect: UPA-decade DQI mean **0.59 → 0.57**; 2014 **0.54 → 0.49**; 2026 unchanged at
    **0.29**; within-period decline **46.3% → 40.8%**. The eight-of-nine cross-era result
    is unaffected.
- **International comparison.** `international.vdem2014` was on V-Dem's *Electoral*
  Democracy Index and `vdem2026` on the *Liberal* Democracy Index — two instruments read
  as one series. India showed as 0.71 → 0.26; like-for-like on the Liberal Democracy
  Index it is **0.488 → 0.260**. All five countries are now on one index for both years.
  India's proportional fall drops from −63.4% to −46.7%; Turkey's is now steeper; India
  retains the **largest absolute fall** in the cohort (−0.228).
- **Mislabelled chart.** `democraticDeclineChart` plotted four countries under the title
  "DQI: Multi-Country Decline". The DQI is constructed for India alone and cannot be
  computed for the others. Retitled to "V-Dem Liberal Democracy Index" and repopulated
  from the published series.
- Propagated to: `data.json`, the inline `FALLBACK_DATA`, `eraHistory`, the paper
  (§6.6, §6.8, §6.9, §7, §8.2, Appendix B), `downloads/technical-appendix.html` (A4 table
  regenerated), `downloads/executive-summary.html`, `data/features.json`,
  `data/walkthrough.json`, and the shareable `downloads/three-indices.png`.
- New paper section **9.9** documents both errors, on the same principle as 9.8.

### Added
- `tools/check_vdem_basis.py`, wired into CI. Fails the build unless the international
  table and the DQI component table report the **same** V-Dem figure for India — which
  they can only do if both are on the same V-Dem index. `check_docs_consistency.py`
  could not have caught this: it compares documents against `data.json`, and both wrong
  figures were *in* `data.json`.

### Fixed — the page could fail silently
- **Double initialisation.** Alpine calls a component's `init()` automatically when the
  `x-data` object defines one; `<body>` also carried `x-init="init()"`. The whole boot
  sequence ran twice: two `data.json` requests, two sets of listeners, two chart
  initialisations. Because `dataLoadError` latched once set, **one flaky request out of
  the two was enough to raise the "using bundled fallback" banner on a page whose data
  had loaded**. Verified by request count: 2 → 1.
- **No recovery from a transient failure.** `loadData()` now retries three times with
  backoff, validates the payload shape before assigning it, and clears `dataLoadError`
  if a retry succeeds. The banner carries a working retry button.
- **Silent blanks on a truncated transfer.** `index.html` is a single ~420KB file. If the
  transfer is cut inside the inline application script, `siteApp` is never defined; Alpine
  then fails every expression on the page. The observable result is a page that looks
  almost normal with computed slots empty — an empty scorecard `<tbody>`, a sentence
  reading "On &nbsp; cross-era measures" — and no indication anything went wrong.
  Reproduced under Playwright by truncating the response. A boot watchdog now sets
  `window.__spBooted` from `init()` and, if the flag is still unset after 8s, shows a
  fixed banner naming the failure with a reload button.

### Fixed — figures that had drifted between sections
- SSI shown as **8.2** (a 2023 value) in the hero index cards and the scenario lab against
  **6.4** in the index detail card; FCI as **0.80** against 0.68; DQI as **0.40** (a 2020
  value) against 0.29, with a 2014 baseline given as **0.71** (which is not a DQI value at
  all — it was the old V-Dem number); graduate unemployment as **27%** in the hero and
  **28.5%** in the gig-economy narrative against a dataset value of **26.5%**; top 1% as
  22.8% against 23.0%; bottom 50% as 13% against 12.9%.
- All of these now read from the dataset at render time via two new helpers,
  `currentIndex(key, dp)` and `idxRange(key, dp)`, so they cannot drift again.

### Fixed — "why is SSI zero?"
- The animated timeline opened at `timelineIndex: 0` — 2014, where the SSI is **0.0** — so
  the first thing the panel showed was "SSI Score: 0", which reads as a broken figure
  rather than a result. It now opens on the latest observed year, states which year it is
  showing, formats SSI/DQI to fixed precision, and carries a note explaining that the
  index counts documented suppression episodes and none had begun by 2014 (and that the
  zero is the most contestable number in the project, argued out in the paper).

## [2.37.0] - 2026-08-15

### Fixed — analytical framing
- **The inflation result was being read too generously**, in a way that amounted to
  crediting the government for it. Previous wording called it "the single most
  defensible economic achievement of the period" and attributed it to "an institution
  that was *strengthened*, with measurable benefit." That does not survive scrutiny and
  is now replaced throughout the paper, the conclusion, the abstract and the walkthrough:
  - The era comparison **straddles a global commodity cycle.** Brent fell from ~$115/bbl
    (June 2014) to under $30 (January 2016), ~75%, on US shale supply and OPEC's
    market-share decision, in an economy importing ~86% of its crude. An exogenous shock
    that size landing exactly at the era boundary is a more parsimonious explanation for
    the gap than any change of government.
  - Insofar as domestic policy contributed, the channel was **inflation targeting — a
    constraint on executive discretion.** If that is the mechanism, it supports the
    paper's thesis rather than qualifying it.
  - The 2026 figure sits on the **reweighted CPI basket** (food 45.86% → 36.75%), so it
    prints lower for identical underlying price movements.

### Added
- `downloads/three-indices.png` — a shareable 2400x1350 chart of SSI, FCI and DQI across
  2004–2026, rendered from `data.json`. Series direction is labelled on the legend
  (▲ worse / ▼ worse), since two of the three indices are "higher is worse" and one is
  "higher is better" on a shared axis.

## [2.36.1] - 2026-08-15

### Fixed
- **Duplicate footer resources.** The Resources list had been appended to across three
  releases without ever being restructured, and had grown to 15 entries containing two
  genuine collisions: "Research package (ZIP)" against "Research Package" (the ZIP file
  versus its own landing page, under nearly the same name), and the paper listed twice
  as separate rows for HTML and PDF. Now 13 entries in four labelled groups — Start
  here / The research / Summaries / Data & changes — with the paper and the feed as
  secondary links on their parent rows. Verified: no duplicate hrefs, no duplicate
  labels.
- **Stale data-vintage claims.** Seven statements still said "through June 2026",
  including the footer copyright line, the FAQ structured data, the CSV export header
  and the journalist role description. All now say August 2026. The citizen primer's
  publication date (16 June 2026) is a real date and is unchanged.

## [2.36.0] - 2026-08-15

### Fixed — accessibility
  Closes the two gaps reported as known issues in v2.34.0.
- **~40 distinct sub-44x44 tap targets on mobile, now 0 non-exempt.** The worst were
  the chart download button and theme toggles (28x28, 51 instances across tabs),
  footer nav links (14px tall, 18 of them), filter chips (27-28px), tab buttons (40px),
  selects and text inputs (38-40px), checkboxes (13px) and — worst of all — the
  trajectory range sliders, whose touch box was **4px tall**. `.traj-weight` carried
  its own `height: 4px` at higher specificity, so the override had to match it.
- **All text below 12px raised to a 12px floor on phones.** Was 9px at worst
  (`text-[9px]` badges), plus 17 `text-[10px]` micro-labels and the `kicker`/`src-key`
  classes at 10.88-11px. Now zero elements render below 12px at 390px.

### Changed
- The whole block is scoped to `(pointer: coarse), (max-width: 640px)`. **Desktop
  density is deliberately unchanged** — verified: footer links stay 16px with a mouse
  and become 44px on touch. Inflating targets for a mouse would cost information per
  screen for no benefit.

### Deliberately not changed
- **Links inside a sentence** (e.g. "Licensed under *CC BY 4.0*.") and the dotted
  **glossary term buttons** remain at text size. WCAG 2.5.5 exempts targets whose
  position is determined by the flow of text, and padding them to 44px would break
  the leading of every paragraph containing one.
- The **skip link** is 1x1 until focused, which is correct.

## [2.35.0] - 2026-08-15

### Added
- **Paper §2.4, "Where this sits in the literature, and what it adds."** This content
  existed only inside `economy-presentation.html` and would have been destroyed by
  deleting it. Comparing headings, **71 of 78 in the two decks appeared nowhere else on
  the site.** Harvested into the paper: the refinement of modernisation theory (growth
  can *legitimise* erosion rather than only produce democracy); the extension of
  Levitsky & Way (2010) toward incremental, legal, cumulative erosion — which is also the
  justification for the SSI's graded-with-persistence design; and the proposed concept of
  **fiscal authoritarianism**, the use of federal fiscal architecture to centralise power
  while leaving the constitution formally intact, which is what the FCI measures.
- **Paper §10.6, a research agenda** — state-level variation as the closest thing to a
  natural experiment here, sectoral analysis, caste/religion/gender disaggregation,
  district-level indices, media-ownership concentration, and the observation that
  measures independent of the national statistical apparatus (satellite, private, third
  party) are worth more here than their usual accuracy warrants.
- The policy section now carries the full immediate/structural split.
- Levitsky & Way (2010) added to references.

### Changed
- **The two presentation documents are retired.** They were hand-maintained, stamped
  May 2026, and one carried the top 1% error fixed in v2.33.0. Their unique content is
  now in the paper; their presentation role is served by `/walkthrough/`. Rather than
  404, each URL is a redirect stub — `research-presentation` → the paper,
  `economy-presentation` → the walkthrough — with a note pointing at §2.4. Both are
  excluded from the sitemap and from the research package via a `RETIRED` set in
  `tools/build_site.py`. All four inbound links in `index.html` and both in
  `research-package.html` now point at the live destinations.

## [2.34.0] - 2026-08-15

### Added
- **Guided walkthrough at `/walkthrough/`** — 17 slides with 7 live charts, taking a
  reader from the question through the evidence to what follows. Keyboard, swipe and
  click navigation, per-slide deep links, a progress bar, and reduced-motion support.
  Copy lives in `data/walkthrough.json`; **figures are `{{token}}`s resolved against
  `data.json` in the browser at load time**, so the deck cannot drift from the dataset
  the way the two hand-maintained presentation documents did. Both of those remain in
  place for now and are candidates for retirement.

### Fixed — responsive
  The site was audited at 320/360/390/414/768/1024/1280/1920 across every page type.
  Four defects were found and fixed; **every page is now clean at every width tested.**
- **Tables in the downloadable documents had no scroll affordance**, so on a phone they
  pushed the whole page sideways — `technical-appendix` by 424px at 390, `media-kit` by
  214px, `executive-summary` by 95px. Tables are now wrapped in constrained scroll
  containers (`max-width:100%; min-width:0` — without the min-width the wrapper inherits
  the same min-content trap that stretched `<main>` in v2.31.0).
- **`media-kit` infographics** were fixed horizontal rows that spilled ~200px regardless
  of the tables; the timeline and card rows now wrap, and the bar chart scrolls.
- **The Economic Trajectory weight sliders** had a fixed 120px width that overflowed at
  320 and 360px. The row's flex children can now shrink.
- **The paper's long code tokens and table cells** overflowed by 7px at 320px; they wrap.

### Known gaps (not fixed)
- **Tap targets.** The main app has ~40 distinct interactive elements below 44x44 at
  mobile widths — mostly icon buttons and inline controls. This is a WCAG 2.5.5 gap and
  wants a considered design pass rather than a blanket size bump. The generated pages
  and the walkthrough are clean.
- **Small text.** 7-17 elements per tab render below 12px. Same reasoning.

## [2.33.0] - 2026-08-15

### Added
- **The research paper now exists.** *Growth Without Accountability: Measuring
  India's Institutional and Distributional Transformation, 2004–2026* — a 15,000-word
  working paper in `paper/paper.md`, rendered to `downloads/paper.html` and a 43-page
  `downloads/paper.pdf`. It sets out the measurement problem, documents all six SSI
  streams individually, specifies the three index constructions, reports results
  including structural composition and the external position, validates the governance
  finding against Grier & Grier's synthetic control, and states limitations at length —
  including the pandemic confound and the non-independence of the three indices.
  Every figure was verified programmatically against `data.json`.
- **`tools/build_paper.py`** — Markdown → HTML → PDF. The Markdown parser handles the
  document's subset directly rather than pulling a dependency; the PDF is printed via
  the headless Chromium already present, and is skipped gracefully where unavailable.
  The paper's source and PDF are now included in the research-package ZIP.

### Fixed
- **The 2014 top 1% income share error is resolved**, not merely acknowledged. Five
  places across four documents stated it as 15% — which is the 2014 *bottom 50%* figure —
  making inequality read as +7.6pp instead of +1.3pp. WID's published series, which
  `data.json` follows, has 21.3%. Corrected in `executive-summary`, `media-kit`,
  `technical-appendix` and `research-presentation`, with the surrounding framing rewritten
  onto the two claims that are actually true and stronger: the *level* is the highest
  since 1922, and the bottom half lost roughly an eighth of its income share. The
  acknowledged-discrepancy exemption in `check_docs_consistency.py` is removed, so CI
  now enforces this.
- Heading ids in the generated paper are prefixed so they remain valid CSS selectors;
  `#6-9-…` is legal HTML but throws in `querySelector`.
- The generated paper uses one `<h1>` (the title) with sections demoted accordingly,
  rather than 18 competing `<h1>`s.

### CI
- `build_paper.py --check` runs before `build_site.py --check`, since the research
  package ZIP contains the paper's build output and would otherwise be stale.

## [2.32.0] - 2026-08-15

### Added
- **Analysis library at `/analysis/`.** The 36 rotating findings were previously
  inline in `index.html` with no addressable URL — unlinkable, unshareable, and
  invisible to search. They now live in `data/features.json` and are generated as
  one permalinked page each, plus a categorised index, with `Article` structured
  data and prev/next navigation. "Today's Analysis" gained a Permalink link.
  Deliberately **not** presented as a dated blog: these carry no publication date
  and none was invented for them. They are standing readings of the dataset,
  stamped with the data vintage and rebuilt on every refresh.
- **Updates page at `/updates.html`** with an **RSS feed at `/feed.xml`**, driven
  by `data/updates.json`. This is where the real chronology lives — data
  refreshes and corrections in plain language, dated, one entry per release.
  Corrections are stated as corrections rather than quietly folded into a refresh.
- **`tools/build_site.py`** generates all of the above plus `sitemap.xml` and the
  dataset exports. Output is byte-deterministic (zip containers are written with a
  fixed timestamp, which they otherwise would not be) so the CI drift guard works.
- **The downloads that were promised now exist**: `downloads/dataset.csv`,
  `downloads/dataset.xlsx` (minimal OOXML, written directly — no spreadsheet
  dependency is available in this toolchain) and
  `downloads/someperspective-research-package.zip` containing every document,
  the dataset, the replication code and the licence.

### Fixed
- **Three dead GitHub links** across `research-package`, `methodology`,
  `technical-appendix` and `economy-presentation` pointed at
  `github.com/someperspective/{india-economy,workshop}`, which return 404. The
  repository is `Varnasr/someperspective`. On the research-package page these were
  the only routes to the code, so every exit from it was broken.
- **Ten "Coming soon" buttons and two dead `href='#'` buttons** on the
  research-package page. Six now resolve to files that exist (dataset, replication
  code, presentation, media kit, package). The Research Paper does **not** exist:
  rather than keep advertising it, that card now says it is in preparation, drops
  the invented "95 pages / 45 figures / 12 tables" specification, and points at the
  methodology and technical appendix instead.
- `media-kit.html` labelled press-freedom rank 161 as 2024; 161 is the 2023 value
  (2024 is 159).

### Changed
- `index.html` is ~21 KB smaller: the inline `dailyFeatures` array is replaced by a
  two-entry fallback, with the full set fetched from `data/features.json` after
  first paint. The generated pages and the on-site list now share one source and
  cannot drift apart.

### Known issue
- **The 2014 top 1% income share is stated as 15% in three documents**
  (`executive-summary`, `media-kit`, `technical-appendix`), which makes the rise to
  2023 read as +7.6pp. `data.json` — the stated source of record — has **21.3%**
  for 2014, which would make it +1.3pp. 15.0% is exactly the 2014 *bottom 50%*
  share in the same dataset, so the two series appear to have been crossed.
  Correcting it changes a headline inequality claim in public-facing documents, so
  it is recorded in `tools/check_docs_consistency.py` as an acknowledged
  discrepancy awaiting an author decision rather than silently rewritten.

### CI
- `build_site.py --check` fails the build if any generated artifact is stale.
- `check_docs_consistency.py` compares year-labelled figures in `downloads/`
  against `data.json` and fails on a contradiction. The documents are snapshots and
  are *not* forced to the latest year — only to internal agreement with the dataset
  for the year each one cites.

## [2.31.0] - 2026-08-15

### Added
- **Independent corroboration section** (Methodology tab, `#independent-check`).
  Grier & Grier (2026), *"Promises, Promises"* — a synthetic-control study that
  reaches this project's governance conclusion by an entirely different route:
  a "Synthetic India" counterfactual fitted over 1984–2013, rather than composite
  indices built from observed series. New `syntheticControl` block in `data.json`
  (mirrored into `PRIMER_FALLBACK`), two charts (`grierGovChart` — all ten V-Dem
  gaps; `grierDonorChart` — the income donor pool), an agreement table against
  this project's own DQI/V-Dem/RSF figures, and an explicit statement of where
  the two projects diverge. All figures are transcribed from the authors'
  published summary; nothing is recomputed here.
- Glossary entries: *Synthetic control*, *Donor pool*, *RMSPE*, *Placebo test*.

### Fixed
- **Era Comparison detail chart rendered with no data line at all.** Its
  `visualMap` piecewise split matched none of the series points, so every point
  took the default `outOfRange` colour `rgba(0,0,0,0)` — fully transparent. The
  NDA-II `markLine` then had no resolvable point and threw
  `Cannot read properties of undefined (reading 'coord')` on every render.
  Replaced with two explicitly-coloured series (NDA-I 2014–18, NDA-II 2019–26)
  that share the join point. The chart now draws, and the tab is free of console
  errors for the first time.
- **Whole site zoomed out on mobile.** `<main>` is a flex item, so it was sized
  to its widest descendant's min-content width — the policy-timeline card strip
  stretched it to ~1280px inside a 390px viewport and Chrome scaled the page down
  to compensate, instead of letting the inner `overflow-x-auto` containers scroll.
  Capped with `max-w-[min(80rem,100%)]`; the trajectory gauge card additionally
  needed `grid-cols-1` + `min-w-0`. All 14 tabs now fit a 390px viewport exactly
  (verified in headless Chromium; previously 8 of 14 overflowed, up to 1280px).
- **Interactive Data era shading and policy-event markers never drew.** On a
  category axis ECharts reads a numeric `markLine`/`markArea` `xAxis` as a
  category *index*, so `{ xAxis: 2014 }` resolved to index 2014. Axis categories
  are now strings and the marks reference them by value.
- **Broken-link CI check false-positived on Alpine bindings.** `:href="expr"`
  matched the `href="…"` regex and was tested as a file path; a negative
  lookbehind now skips `:href` / `x-bind:href`.

### Changed
- **Data refreshed** to the latest public releases as of 15 Aug 2026:
  - `cpiInflation[2026]`: 3.93 → **4.45** (MoSPI CPI July 2026; June 4.38%,
    food 5.52%).
  - `sources.unemployment` re-cited to the PLFS Monthly Bulletin **June 2026**
    (5.5% overall — unchanged — with rural 5.0%, urban 6.6%, LFPR 54.4%).
  - Inline `FALLBACK_DATA` mirrored; the data-parity guard passes.
- **CPI basis break recorded, not silently spliced.** From the January 2026
  print MoSPI replaced CPI 2012=100 with **2024=100**, reweighted on HCES
  2023-24 and reclassified to COICOP 2018. The 2026 figure is therefore not on
  the same basis as 2014–2025, and `sources.cpiInflation` plus `meta.notes` now
  say so outright. The `cpiBasket` primer block was still describing the retired
  2012 basket and has been rebuilt on the new series — most importantly food's
  weight, which fell from **45.86% to 36.75%**, so headline CPI now responds
  markedly less to a food-price shock than the pre-2026 series did.
- **Dependencies.** Alpine 3.14.1 → **3.16.1**, ECharts 5.5.0 → **5.6.0**, both
  now carrying **subresource-integrity hashes** — the CSP trusts all of
  cdn.jsdelivr.net, so without SRI any substituted file on that host would have
  executed. Tailwind stays on 3.4.19 (latest 3.x); v4 is a config rewrite and is
  deliberately left as a considered migration.
- **Dependabot now watches npm**, not just github-actions — the Tailwind build
  toolchain was previously unwatched entirely. Tailwind majors are ignored.
- **`tailwind.config.js` comment corrected**: it claimed the Pages deploy
  recompiles `styles.css`, but `static.yml` is a pure static upload. The
  committed `styles.css` is what ships.

## [2.30.1] - 2026-07-07

### Changed
- **Data refreshed** with public releases since the previous cut:
  - `unemployment[2026]`: 5.1 → **5.5** (PLFS Monthly Bulletin May 2026; rural 5.1, urban 6.4).
  - `cpiInflation[2026]`: 3.9 → **3.93** (MoSPI CPI May 2026; fifth straight monthly rise).
  - `meta.updated` set to `2026-07-07`; `sources.unemployment` and
    `sources.cpiInflation` updated to cite the new prints.
  - Inline `FALLBACK_DATA` in `index.html` mirrored; data-parity guard passes.
- **Version meta.** `index.html`'s `<meta name="version">` was still at `2.29.0`
  after v2.30.0 shipped; bumped to `2.30.1` so the `data.json?v=…` cache-buster
  reflects the current shipping build.
- **CI stale-date regex widened.** `validate.yml` now rejects any
  `\b<Month> 2025\b` string (was hard-coded to August/September/October
  only), and `actions/checkout` is pinned to `@v4` across both `static.yml`
  and `validate.yml` (was `@v6` on the deploy workflow).
- **`article:modified_time`** OG tag added; `article:published_time` preserved
  as the original launch date.
- **CHANGELOG.** The `[3.0.0]` block is relabelled `[3.0.0 — ROLLED BACK]`
  with an inline caution so first-time readers don't mistake it for the
  shipping line.
- **ROADMAP.md** rewritten to reflect the actual v2.30.x state (was headed
  "Current Release v2.4.x", 26 versions behind).

## [2.30.0] - 2026-06-18

### Changed
- **Tailwind CSS is now precompiled** instead of loaded at runtime from
  `cdn.tailwindcss.com`. A purged, minified `styles.css` (~43 KB) is built from
  `index.html` and linked directly. This removes the production CDN-Tailwind
  console warning, eliminates the runtime CSS compile (and its flash of
  unstyled content), and drops the CDN `<script>` plus its `script-src` CSP
  allowance for `cdn.tailwindcss.com`. The rendered page is unchanged — every
  class in use (including Alpine `:class` ternaries and JS-assigned strings) is
  a literal token the purge scanner detects.

### Added
- **Build pipeline** for the single-file site: `package.json` (Tailwind
  devDependency + `npm run build:css`), `tailwind.config.js` (content scoped to
  `index.html`, `darkMode: 'class'`, custom colours, JS-only classes safelisted),
  and `src/input.css`. The committed `styles.css` is what the Pages deploy
  (`static.yml`) ships, keeping the deploy a pure static upload with no build
  dependencies; `validate.yml` rebuilds and fails if the committed `styles.css`
  is stale — the same drift guard the data-parity check applies to `data.json`.
  Edit `index.html` as before; run `npm run build:css` and commit `styles.css`
  when classes change.

## [2.29.0] - 2026-06-18

### Added
- **Data-parity guard** (`tools/check_data_parity.py`): fails loudly if the inline
  `FALLBACK_DATA` in index.html ever drifts from `data.json`, or if either drifts
  from the canonical index engine (`data/compute_indices.py`). Wired into CI
  (`validate.yml`) and a `SessionStart` hook so the two data copies can never
  silently diverge — the safe alternative to a build-step de-duplication on a
  no-build single-file site.

### Changed
- **Nav: split the 6-item "Explore" dropdown into "Data" (Interactive Data,
  Correlation Explorer, Three Indices) and "Read" (Reading the Economy, Era
  Comparison, Human Stories)** for a shorter menu. Now 5 grouped dropdowns +
  the featured Economic Trajectory tab.

## [2.28.0] - 2026-06-18

### Changed
- **Index rebuild v2 (SSI/FCI/DQI) — more complete, steeper, still defensible.**
  Added documented dimensions the first cut missed and let the numbers fall where
  they fall (no tuning to a target). All from one engine, `data/compute_indices.py`:
  - **SSI** now a graded-severity weighted sum (not binary) with a persistence/scar
    term, over six streams — adding the **COVID mortality undercount** (official
    ~0.5M vs 3-5M excess), the permanent **NSSO->NSO merger**, and the shelved GDP
    back-series. Peaks **9.0** (2021-22) and sits at **6.4** (2026), vs the old 4.5.
  - **FCI** adds **GST** as the structural centralisation component (states' 2017
    loss of independent indirect taxation, full once compensation ended mid-2022).
    Six components; recent value 0.62 -> **0.68**; UPA 0.09 vs NDA 0.57.
  - **DQI** adds the **V-Dem Civil Society Index** (collapsed 0.87 -> 0.31), which
    separates the eras far better than press-freedom rank alone. UPA ~0.59 ->
    NDA 0.41; 2026 = 0.29.
- Propagated to every surface: data.json (both eras) + inline fallback, the
  technical appendix (A2/A3/A4 rebuilt for the new component structures, master
  table, summary, robustness), methodology page + data/METHODOLOGY.md (which now
  labels which inputs are published series vs author-coded severities),
  data_dictionary.md, README, executive-summary / presentation downloads, and the
  Python + R replication code.
- a11y + hardening: honor prefers-reduced-motion (CSS + ECharts), pin Alpine to 3.14.1.
- Verdict unchanged: NDA worse on 8 of 9 measures (inflation the exception).

## [2.27.0] - 2026-06-18

### Changed
- **Removed the 2027 placeholder column from every economic series.** The
  dataset previously ran to 2027 as a flat, `*`-flagged "continuation" across
  all ~20 economic arrays. Those are now truncated to end at the last observed
  year, **2026**: `data.json` and the inline fallback both go from length 14 to
  13, the `projection` block (`startYear: 2027`) is deleted, and the data
  `notes` updated. Scenario projections (2027–2030) are unaffected — the
  forecast engine builds its own path forward from `baseYear: 2026` and never
  read the 2027 column.
- Updated the now-obsolete `*`-flag prose (data explorer intro, table note, CSV
  export header) to state that all indicator values are observed (2014–2026)
  and projections live in the Economic Trajectory tab. `PROJECTION_START_INDEX`
  comment clarified (kept ≥ array length so `latestObservedIndex()` still
  resolves to 2026).

## [2.26.0] - 2026-06-18

### Changed
- **Recomputed the three novel indices (SSI, FCI, DQI) from scratch, one
  methodology, both eras.** Previously the indices existed in three
  inconsistent forms (data.json, the inline fallback, and the technical
  appendix disagreed; the UPA-era series was a hand-entered back-cast). They
  are now produced by a single deterministic script, `data/compute_indices.py`,
  applied identically to 2004–2026:
  - **SSI** (0–10 weighted count of datable suppression events): 0 across the
    UPA decade, peak **7.0** in 2020, sustained **4.5** thereafter — replacing
    the old monotonic "2.3 → 8.2" series, which overstated recent suppression.
  - **FCI** (mean of 5 min-max-normalised components, relative 0–1): UPA avg
    **0.11** vs NDA avg **0.55**; rose 0.23 (2014) → 0.62 (2026), peak 0.94 (2020).
  - **DQI** (geometric mean of V-Dem × FH/100 × (180−RSF)/180): corrected the
    appendix arithmetic; falls from a UPA-era ~0.52 to **0.28** by 2026.
- Propagated the recomputed values to every surface: `data.json` (both eras),
  the inline fallback data, the technical appendix tables (A2/A3/A4 + master
  results + summary + robustness), the methodology page, `data_dictionary.md`,
  `README.md`, and the executive-summary / presentation downloads.
- Ported the canonical logic into `replication_code.py` (now delegates to
  `data/compute_indices.py`) and `replication_code.R`.
- The live-computed "8 of 9" verdict is unchanged: NDA is still worse on every
  measure except inflation, now from rigorously reproducible indices.

## [2.10.0] - 2026-06-17

### Added
- **Download every chart with citation.** Each chart now carries a ⤓ button
  (desktop and mobile) that exports a PNG with the chart title, its data
  source, and the full citation (author, URL, CC BY 4.0, retrieval date)
  baked into a footer.
- **Cite & download panel** on the Methodology tab: one-click CSV of all
  indicators (with a citation header), plus `data.json`, the R/Python
  replication code, and a copy-to-clipboard BibTeX citation.

### Fixed
- Mobile polish (v2.9.2–2.9.3): horizontal-overflow guard, stat numbers no
  longer spilling out of tight grids, pump-price bar labels, the trajectory
  gauge value moved below the dial, shorter verdict words, and the
  "Index (0-100)" axis label no longer colliding with the chart legend.

## [2.9.1] - 2026-06-17

### Changed
- **Reading the Economy rebuilt as the deck's full 11 sections (A–K)** with
  section navigation, instead of one flat tab. Adds the substance that was
  missing: A — what an index is, GDP's three doors, the MCA21 dispute;
  C — jobs-per-rupee, the stagnant-wages chart, the "four unemployment
  numbers"; E — the CPI basket and the monsoon transmission chain; F — the
  corporate/individual tax reversal, the abolished wealth tax, how GST works;
  G — BE/RE/Actuals shrinkage, unmet health/education targets, KMUT cash
  transfers; H — deficit financing, delimitation's seat shifts; I — the petrol
  pump-price build-up and the May 2026 "seven asks"; J — the three contested
  poverty lines, bodies-and-classrooms outcomes; K — the back-series, missing
  surveys, late census, and a "how to read any official number" checklist.
- New structured datasets in `data.json` backing the above; two new charts
  (rural-income index, CPI-vs-RBI-band).

## [2.9.0] - 2026-06-17

### Added
- **Economic Trajectory tab (forecast).** New featured section that projects
  eight indicators (GDP growth, formal employment, unemployment, top-1% share,
  CPI inflation, fiscal deficit, the rupee, and the DQI) from 2026 to **2030**.
  - Per-indicator **fan charts**: observed history + central projection +
    uncertainty band that widens with the square root of the horizon.
  - A composite **India Trajectory Index (0–100)** with a gauge and an
    Improving / Flat / Deteriorating verdict.
  - **Three scenarios** (Reform push / Current trajectory / Stress) and four
    "what would change this" **policy levers**, all computed client-side.
  - Method (OLS recent-trend + explicit scenario adjustment) and scenario
    parameters are documented in `data.json` → `forecast` and editable.
- **Reading the Economy tab (citizen primer).** Folds in the "Reading the
  Indian Economy" lecture (16 June 2026): the big-picture five numbers, the
  India–China divergence since 1991, the output-vs-jobs mismatch, the ₹100
  tax-take and spend-split breakdowns, rich-states-finance-poor devolution
  returns, the "your real inflation" thali index, the middle-class income
  ladder, and the external sector.
- **Three new indicator series** in `data.json` and the Interactive Data /
  Correlation explorers: fiscal deficit (% GDP), CPI inflation, and the rupee.

### Changed
- **Bold visual redesign.** New editorial identity: warm "paper" canvas with a
  faint dotted texture, **Fraunces** serif display type paired with Inter, a
  burnt-amber + deep-teal accent system driven by CSS custom properties
  (full light/dark token sets), a brand accent strip, refined cards, nav, and
  hero. `theme-color` and the PWA manifest updated to match.
- Data refreshed through **June 2026**; date references updated site-wide.

## [3.0.0 — ROLLED BACK] - 2026-05-27

> **This release was rolled back.** The service-worker cache trapped browsers on
> the broken monolith→split build; live traffic never landed on `3.0.0`. The
> shipping line continued at `2.x` (see `[2.8.1]` and later for the fixes). The
> entry is kept below for the historical record — do not treat any of the
> "BREAKING" items as active.

### Changed (BREAKING)
- **Tailwind CSS pre-compiled.** The `cdn.tailwindcss.com` script is
  removed entirely. Tailwind 3.x is now compiled at build time into a
  static `styles.css` (~42KB minified). Removes the render-blocking
  CDN script and allows `'unsafe-eval'` to be dropped from CSP.
- **Monolith split.** `index.html` reduced from 205KB to 126KB:
  - `app.js` (~75KB) — Alpine app, chart logic, helpers, fallback data
  - `styles.css` (~42KB) — compiled Tailwind + inline styles
  - Each is independently cacheable.
- CSP tightened: `'unsafe-eval'` and `cdn.tailwindcss.com` removed from
  `script-src`. Only `'unsafe-inline'` remains (needed for Alpine and
  the inline Tailwind config shim, which can be eliminated in a future
  pass with CSP nonces).

### Added
- **PWA manifest** (`manifest.json`) — installable as a home-screen
  app on mobile; specifies theme color, display mode, and SVG icon.
- **Service worker** (`sw.js`) — network-first with cache fallback,
  caches the app shell (HTML, JS, CSS, data.json). Old caches purged
  on version bump. Enables offline access to previously viewed data.
- **CI workflow** (`.github/workflows/validate.yml`) — runs on push/PR
  to main; validates JSON, checks internal links, detects stale date
  references, validates sitemap XML, and verifies JS brace balance.
- Build tooling: `tailwind.config.js`, `src/input.css`, `package.json`
  with Tailwind 3 as a dev dependency. Run `npx tailwindcss -i
  src/input.css -o styles.css --minify` to rebuild.

## [2.8.1] - 2026-05-29

### Changed
- **Today's Highlight rewritten as substantive daily analysis.** Each of
  the 36 entries now consists of:
  - An analytical headline (the finding itself, not a CTA)
  - A 2-3 sentence explanation with specific numbers and context
  - A chart visualising the underlying data
  - A **Key takeaway** callout — one bold sentence crystallising what
    to remember
  - A small "Source data in [Tab] →" link, demoted from a CTA button
- Removed the promotional framing ("Export CSV", "Try this!",
  "Browse charts!"). The card now reads like a daily research note,
  not a tour of site features.
- Card visual updated to match: neutral slate gradient, "Today's
  analysis" pill, indigo accent on the takeaway block.

## [2.8.0] - 2026-05-29

### Changed
- **Today's Highlight** now shows an **interactive ECharts chart**
  alongside the text, drawn from the relevant data series.
- Expanded daily feature set from **14 → 36 entries** (over a month
  of distinct daily highlights before any repeat).
- Each chart adapts to the highlight's content — single line, paired
  series, multi-series (with optional normalisation), inverted bar
  for rank metrics (lower = better), CSV-sourced lines, and
  international bar comparisons (2014 vs 2026).
- Coverage now spans: every economic indicator, all five hidden CSV
  series (communal incidents, opposition incarceration, education
  events, sanitation, cess share), international peers (V-Dem, RSF),
  and all three constructed indices (SSI, FCI, DQI).

## [2.7.0] - 2026-05-27

### Added
- **Today's Highlight** panel at the top of the "What is This?" tab.
  A deterministic daily-rotating card surfaces one of 14 curated
  insights pulled from the existing dataset and analyses.
- Same day = same highlight for every visitor globally (rotation is
  driven by `Math.floor(Date.now() / 86400000) % features.length`).
- Each highlight has a category badge, headline, narrative, and a
  "Jump to" CTA that navigates to the relevant tab (Deep Analysis,
  Scenario Lab, Human Stories, etc.).
- Categories cover: headline numbers, regime comparison, latest
  releases, decoupling, methodology, hidden series, peer trajectories,
  and policy next steps.

## [2.6.0] - 2026-05-27

### Added
- **5 supplementary CSV data series** surfaced as interactive charts
  in the Deep Analysis tab:
  - Communal incidents (2004-2025) — line chart with confidence band
  - Opposition incarceration cases — bar chart
  - Education exam disruption events — bar chart
  - ODF (sanitation) adoption curve — area chart with logistic curve
  - State cess/surcharge share of gross tax revenue — line chart
- **Per-chart "Export CSV" buttons** on each supplementary chart —
  one-click download of the raw CSV data for that indicator
- CSV parsing engine: loads `data/*.csv` on demand when the Deep
  Analysis tab is opened (lazy, not at page load)
- Each chart shows estimate + lo/hi confidence interval as a shaded
  band; tooltip shows the exact range on hover

## [2.5.0] - 2026-05-27

### Added
- **og:image and twitter:image** social preview card (1200x630 PNG with
  headline stats), served from `/og-preview.png`
- **Favicon** — inline SVG data URI in `<link rel="icon">`
- **Skip-to-content** link for keyboard/screen-reader users
- `loading="lazy"` on all 32 Sargam icon `<img>` tags
- **ROADMAP.md** with Current / Next / Future milestones
- **og-preview.svg** source file alongside the rasterised PNG

### Changed
- All 8 download pages: "September 2025" updated to "May 2026" (14 replacements)
- `research-package.html`: 10 `onclick="alert(...)"` stubs replaced with
  disabled "Coming soon" buttons (no fake JS alerts)
- `CONTRIBUTING.md`: `[your-email@domain.com]` placeholder replaced with
  `research@someperspective.info`
- `<main>` element now has `id="main-content"` for the skip link target

## [2.4.1] - 2026-05-09
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.4.1] - 2026-05-09

### Fixed
- **Dropdowns appeared empty.** Root cause: the outer nav container
  used `overflow-x-auto`, which (per CSS spec) forces the perpendicular
  axis to clip — so the dropdowns expanded below the nav and got
  clipped to nothing visible. Replaced with `flex-wrap`; the four
  group buttons + featured tab fit on one line on most viewports and
  wrap cleanly on narrow ones.
- **Language switcher icon looked like a Chinese/Japanese character.**
  It was the Material Design "translate" glyph (literally a CJK
  character + Latin "A"). Replaced with **अ / A** — Devanagari letter
  *a* paired with Latin "A", explicitly conveying Indian-script ↔ Latin
  translation. Devanagari rendered with Noto Sans Devanagari fallback.

## [2.4.0] - 2026-05-09

### Changed
- **Tab navigation restructured into grouped dropdowns** plus a featured
  standalone tab. The flat 13-tab strip overflowed on every viewport
  and clipped labels like "Implications".
  - **Overview** ▾ → What is This?, Executive Summary, Key Findings
  - **Explore** ▾ → Interactive Data, Correlation Explorer, Three Indices, Era Comparison, Human Stories
  - **Methods** ▾ → Methodology, Scenario Lab
  - **Action** ▾ → Implications, What Next?
  - **Deep Analysis** (featured, separator before, "New" pip) — pinned at the very end
- A group's button highlights when its current tab is selected, so it's
  always clear which group the active page lives in.
- Click-outside collapses any open dropdown.
- `tabs` is now a derived flat list (groups + featured), so URL-hash
  routing and any other code expecting an array keeps working.
- Removed the right-edge fade overlay (no longer needed; the new nav
  fits in the viewport on all reasonable screen widths).

## [2.3.1] - 2026-05-09

### Changed
- **Deep Analysis** moved to position 3 in the tab nav (right after
  Executive Summary). Previously it was the 12th tab and only visible
  by scrolling the nav horizontally on desktop.
- Added a green **New** pip on the Deep Analysis tab for discovery.
- Added a right-edge fade indicator on the tab nav so users notice it
  scrolls horizontally on narrow viewports.
- **Audience role** selector now does substantive work: each role
  (Researcher / Policy Maker / Journalist / Citizen) gets a tailored
  intro, a one-line CTA, and a row of "Jump to" buttons that navigate
  directly to the four most relevant tabs for that role. Previously
  only the intro paragraph changed.
- `audienceNotes` retained as a backwards-compat getter that derives
  from the new `roleConfig`, so any external code or markup that
  depended on the old shape keeps working.

## [2.3.0] - 2026-05-09

### Changed
- Replaced both radar charts with **Sankey diagrams**:
  - **SSI Component Sankey** (Methodology) — bands flow from each
    component (Suppression, Delays, Capture, Methods, Access) into the
    aggregate SSI score, band width = severity × weight
  - **Scenario Sankey** (Scenario Lab) — bands flow from the four
    levers (Formal Employment, Press Freedom, Cess Share, Statistical
    Output) into the three indices (SSI, FCI, DQI). Band widths track
    the actual contribution model in `updateScenario()`, so the chart
    reflects the real influence of each slider.
- `version` meta bumped to `2.3.0` so previously cached HTML revalidates
  on next visit and the new Deep Analysis tab + Sankey diagrams become
  visible without a manual hard refresh.

## [2.2.0] - 2026-05-09

### Added
- New **Deep Analysis** tab containing four computed views:
  - **UPA vs NDA scorecard** — averages over each regime period for nine indicators with directional colour-coding
  - **Decoupling chart** — cumulative GDP since 2014 plotted against formal employment share, with observed and projected segments visually distinguished (solid vs dashed)
  - **Peer trajectories table** — V-Dem and RSF deltas (2014→2026) for India alongside Brazil, Turkey, Hungary, South Africa
  - **Year-over-year delta strip** — compact "what moved in the latest observed year" panel
- `data.json` now carries a `sources` block attributing every indicator to its public source, and a `projection` block describing the 2027 series
- Linear/constant 2027 projections appended to every series, clearly labelled `2027*` and rendered as dashed lines in the new decoupling chart
- Scenario radar's "Current" preset and slider hint now read from `economicData` instead of being hard-coded — they will refresh whenever `data.json` is updated
- `regimes` block in `data.json` (UPA / NDA period boundaries)

### Changed
- **Press freedom rank** updated to **157** (RSF 2026 Index, released 30 April 2026; was 162 placeholder); peer values for Turkey/Hungary/South Africa also refreshed
- **GDP growth FY 2025-26** updated to **7.4%** (MOSPI First Advance Estimates, 2011-12 base)
- **Unemployment** for the latest observed year updated to **5.1%** (PLFS Monthly Bulletin, March 2026)
- UPA-vs-NDA radar's NDA values now computed live from `economicData` rather than hard-coded
- Twitter card description refreshed to 7.4% GDP / RSF rank 157

## [2.1.0] - 2026-05-09

### Added
- `Content-Security-Policy` meta tag covering Tailwind, Alpine, ECharts, Google Fonts, Translate, and jsDelivr (Sargam icons)
- ECharts `aria.enabled` and `role="img"` on chart containers (screen-reader support)
- Visible banner when `data.json` fetch fails (replaces silent fallback)
- `.nojekyll` so GitHub Pages skips Jekyll
- `git config core.hooksPath .githooks` documented in `CONTRIBUTING.md`
- [Sargam Icons](https://sargamicons.com/) (MIT) replace all emojis across `index.html`
  and `downloads/*.html` (126 instances total). Icons are loaded as inline SVG `<img>`
  tags from `cdn.jsdelivr.net/npm/sargam-icons` and inherit text size; on dark mode
  they invert via Tailwind's `dark:invert`.

### Changed
- Migrated charts from Chart.js to ECharts; deleted dead `additional_charts.js`
- Schema/JSON-LD license corrected from MIT to CC BY 4.0 (matches `LICENSE`)
- Dataset schema `temporalCoverage` and name corrected to 2014-2026
- Press freedom rank corrected from 160 to 162 across UI (matches `data.json`)
- Sitemap `lastmod` refreshed to 2026-05-09
- README structure section rewritten to match the actual flat layout
- `CITATION.cff`: real author and v2.1.0 metadata (was placeholders)
- Replication code header dates synced to May 2026

### Removed
- `Backups/` directory (~236KB of committed full-page snapshots)
- README references to non-existent files (`sources.bib`, `documentation/*.md`, `analysis/*.R`)
- Footer "Code: MIT License" claim (only CC BY 4.0 is in `LICENSE`)
- README `[number]` and `[email]` placeholders

## [2.0.0] - 2025-09-01

### Added
- Interactive website deployed at someperspective.info
- Comprehensive README.md for GitHub repository
- CITATION.cff for proper research attribution
- CONTRIBUTING.md with contribution guidelines
- Data dictionary with detailed variable definitions
- Three novel indices: SSI, FCI, DQI
- Robustness checks for all major findings
- Extended data coverage through August 2025

### Changed
- Refined methodology for Statistical Suppression Index
- Updated inequality estimates with latest WID.world data
- Improved visualization design for better accessibility
- Reorganized repository structure for better clarity

### Fixed
- Corrected GDP growth rate for 2019 (was 6.1%, now 5.2%)
- Fixed employment elasticity calculation for 2020-2021 COVID period
- Resolved inconsistencies in fiscal devolution data

## [1.5.0] - 2024-09-01

### Added
- Extended data coverage through June 2024
- Additional robustness checks for employment elasticity
- State-level fiscal data (preliminary)
- Cross-validation with CMIE employment data

### Changed
- Updated press freedom rankings through 2024
- Revised inequality projections for 2023-2024
- Enhanced documentation of data sources

### Fixed
- Corrected formal employment share calculation
- Fixed date formatting in JSON data file

## [1.0.0] - 2024-03-01

### Added
- Initial release of complete dataset (2004-2023)
- Full academic paper in Markdown format
- Core analysis scripts for replication
- Basic visualizations (static charts)
- Statistical Suppression Index (initial version)
- Fiscal Centralization Index
- Democratic Quality Index

### Data Coverage
- Economic indicators: 2004-2023
- Employment data: 2004-2023 (with breaks in series)
- Inequality metrics: 2004-2022 (limited post-2017)
- Fiscal indicators: 2004-2023
- Democracy indices: 2004-2023

## Format

Each version follows this structure:

### Added
- New features, data, or analysis methods

### Changed
- Updates to existing features or data
- Methodology refinements
- Documentation improvements

### Deprecated
- Features or data sources being phased out

### Removed
- Deleted features or deprecated data

### Fixed
- Bug fixes
- Data corrections
- Error resolution

### Security
- Security-related updates (if applicable)

---

**Version Numbering:**
- Major (X.0.0): Significant methodology changes, major new features
- Minor (0.X.0): New data, extended coverage, refined indices
- Patch (0.0.X): Bug fixes, small corrections, documentation updates
