# PolicyDhara

Shared engineering standard: @.claude/engineering-standards.md. It applies to all work in this repository. This file adds what is specific to the project, and wins where the two disagree.

Indian government scheme tracker. Astro, static output, about 2,000 pages (the count follows the size of the archive), with a Pagefind search index built after the pages.

## Commands

```bash
npm ci
npm run build           # astro build, then pagefind --site dist
npm run fetch           # python3 scripts/fetch_all.py
npm run update          # fetch, then build
npm audit               # load-bearing here, see below
```

## The build has two halves and the second is easy to lose

`npm run build` is `astro build && pagefind --site dist --output-subdir _pagefind`.
Pagefind indexes the **built output**, so anything that changes what Astro emits
changes what is searchable. After a build, `dist/_pagefind` should hold about
sixteen files; an empty or missing one means the site ships with a search box
that finds nothing, and nothing errors.

Check both numbers after any build that matters: the page count (2,049 on
25 December 2026; it follows the size of the archive), and the presence of the index.

## The September 2026 dependency upgrade

Astro went 7.2.0 to 7.3.3 because `npm audit` reported **5 vulnerabilities, one
critical**, and none of them was fixable below 7.2.7:

- critical: remote code execution through AVIF image optimisation
  (GHSA-26w7-cxv4-gfx2)
- high: `sharp` inheriting libvips CVE-2026-33327/33328/35590/35591 and the
  libheif advisories
- high: `js-yaml`, where `maxTotalMergeKeys` does not bound CPU use
- high and moderate: `svgo` 4.0.0 to 4.0.2, whose `removeScripts` lets
  executable links through namespace and control-character bypasses

Verified before and after on the same machine: 2,424 pages both times (before the Evidence pages), the
Pagefind index built both times, and `npm audit` from 5 vulnerabilities to 0.

`sharp` is at 0.35.5 (from 0.35.4 on 2026-10-19, for the librsvg advisory), `svgo` at 4.1.0, `js-yaml` at 4.3.2.

## Watch out for

- **`npm audit` matters more here than in most repositories**, because Astro
  ships the whole rendering path and this site has about 2,000 pages of it. Read the
  advisory rather than the count: a critical that only affects server-rendered
  output matters less on a prerendered site than a high that affects the build,
  which is why the AVIF one was the reason to move.
- **`scripts/fetch_all.py` is a separate, manual step.** `npm run build` does not
  refresh the data, so a build can succeed and still ship yesterday's figures.
  Use `npm run update` when the point is fresh data.
- **This repository supersedes PolicyStack**, which carries a Retired badge. Work
  belongs here.

## The Evidence pages

`/evidence/` lists Indian interventions with a published evaluation, from
`data/evidence.json` (34 cases on 27 October 2026). Each case carries its study
design, sample, effects, a short quotation for every figure, caveats and the
sources opened. `python3 scripts/check_evidence.py` refuses a case without an
https source, a quotation that contains the figure beside it, or a
verification date, and applies the house writing rules to our own prose
(quotations and citations are printed as the source wrote them).
`tests/test_evidence.py` injects the faults.

**Verdicts follow one rule, shown on the page.** Worked: a significant
improvement in the outcome the intervention targeted. Did not work: no
significant improvement in it, or harm. Mixed: improvement on some targeted
outcomes and not others, or the effect depends on conditions. Janani Suraksha
Yojana is mixed because the Lancet matching result and a replication using
district differences in differences disagree on mortality.

**Add a case only from a source you opened.** All 34 were checked by
downloading the paper or its abstract and matching each quotation to its text. Several rest on something short of the journal
text, and each case names its version in the citation: the working paper for
Balsakhi, Surat, Rajasthan police reform, women's police stations, the Debt
Recovery Tribunals, Gujarat audits, Bihar e-FMS, Hyderabad microfinance and
teacher performance pay; the publisher page for the midday meals quotations;
the Lancet abstract for Janani Suraksha Yojana (the 3ie replication reproduces
the table with unlabelled units, so those figures are not printed; the
facility-birth and neonatal results come from the open first version of
Powell-Jackson, Mazumdar and Mills, 2011). The Chennai
property tax paper (November 2025) is unpublished. The BMJ 2014 paper
evaluates Karnataka's Vajpayee Arogyashree, not Andhra Pradesh's Aarogyasri,
and is filed under that scheme. The health cases added the same day (IMNCI,
ASHA women's groups, IGMSY, PM-JAY, Vajpayee Arogyashree, Chiranjeevi, Kilkari,
Bihar frontline incentives, Mission Indradhanush) were each matched quote by
quote to the opened text. Balsakhi year-two effect is
0.27 SD in the 2005 draft and 0.28 in the published paper. The Surat 20 to 30
percent range includes imputed estimates; without imputation it is about 18
percent. The BMJ immunisation abstract swaps the two cost figures; the Results
section is followed. A verdict for the Jaunpur committees (mixed) and the
Chennai paper (worked) are judgement calls: reading the targeted outcome as
school-level involvement makes the first "did not work", and reading the
question as "does outsourcing work" makes the second weaker.

## Auto-update, and what it cannot cover

The policy feed refreshes every six hours (`update-policies.yml`: fetch, test,
build, a pull request that merges itself, deploy). The weekly source-health PR
used to wait for a person and the board showed a probe 36 days old; it merges
itself now. `freshness.yml` runs weekly, opens or updates one issue labelled
`freshness` when `scripts/check_freshness.py` finds data past its limit (policy
feed 2 days, source health 10, committee reports 14, Parliament sessions 120,
Budget year, hand-curated notes 365, evidence checks 365), and checks every
evidence source link (`scripts/check_evidence_links.py`; only 404 and 410 fail,
because publishers block robots). The Parliament, Budget, impact and state
datasets and the evidence cases are curated by hand because an unattended
script would publish unchecked figures; the freshness issue says when each is
due. `tests/test_claims.py` fails when a count of sources in the documents
differs from `feeds.json`; the About page and the page descriptions compute
their counts from the data.

## Browse reads every document

`/policies/` renders 30 cards and loads `/api/browse.json` (every document,
compact fields, in the default order) so kind, type, sector, source, date,
order, search and the CSV and JSON exports cover the whole archive. Before
2026-10-27 the page held only the newest 1,050 documents, so a sector or date
filter silently ignored the rest, and the export said it covered "all matches"
and did not. Client-drawn cards mirror `PolicyCard.astro`; change one and
change the other. The bookmark handler in `Base.astro` binds the buttons present
at load, so the Browse page binds its own by delegation.

## Policy first, news opt-in

On 27 October 2026 the newest 500 records were 464 news and 5 instruments, because
news feeds out-produce official sources. `/policies/` now opens on a "Policy"
tab (every kind except news); News and "All, with news" are separate tabs, and
`?kind=all` still works. The main RSS feed, the sector feeds and the embed feed use
`getPolicyItems()`, which leaves media out. `MEDIA_CAP_FRACTION` in
`scripts/fetch_all.py` fell from 0.4 to 0.15, so the next fetch holds news to about
a sixth of the archive. Instruments are still thin (SEBI, RBI and the archive
supply nearly all 345): adding official sources and per-scheme pages is the
remaining work.

**Why bills never appeared.** The 1,200 official slots were filled by date, and
four chatty sources (SEBI, RBI, IBEF, TRAI: 771 of 1,089 non-news records) took
every slot from 11 September onward. PRS bills are dated 1 June, so all 42 were
cut on every run although the fetch itself works (CI log, 27 October). The cap now
holds each source's releases and analysis to `OFFICIAL_PER_SOURCE_CAP` (100) and
never caps instruments or process items. Only 34 of 353 sources contribute any
record; 254 return nothing in CI, so most of the gap is scrapers that need work
site by site. HT, NDTV, Deccan Chronicle and India Today were removed from
`feeds.json` on the owner's instruction; LiveLaw and Bar & Bench stay.
`scrape_irdai` in `scripts/fetch_scrape.py` reads IRDAI's circulars, notifications and
press-release tables (dates are day-first; the listing's type is put into the
description so the classifier sees it). The health board used to count a source as "Working" when it returned any item. 143 such
sources contribute no record, because the generic scraper returns titles like "Download" and
"PDF (9.34 MB)" with no date (GST Council, NHRC, Delhi HC, Law Commission and others), and
undated items sort last and are cut. The probe now reports "No dates" (`UNDATED`) for a
source with no item that has a date and a 20-character title; the board changes at the next
probe. `scrape_dated_table` reads any listing table whose header names a date and a title column
(IBBI, the Law Commission and Ladakh's orders now use it, and `scrape_dated_links` does the
same for pages that list a link with its date beside it: PFRDA, CIC, the GST Council and the
Shipping Ministry. It takes a link only when its list item holds exactly one date and one long
link, skips tenders and recruitment, and drops future dates. Delhi High Court's judgment list
is deliberately not ingested: it is individual bail and writ cases with party names, not policy; dates are day first and rows with no
readable date are skipped). Run against the other 183 undated scrape sources it found no
further table it could read, so each of those needs its own scraper. CERC's draft-regulation page carries no dates at all, so it is not scraped. The gazette (`egazette.gov.in` fails on its
certificate chain), CCI, CERC and the other regulators still need a scraper each.

**SEBI's circulars, master circulars and regulations** come from `scrape_sebi_listing`
(`sebi_circulars`, `sebi_master_circulars`, `sebi_regulations`; `sebi_ssid` 7, 6, 3 in
`feeds.json`). The page is built by JavaScript from an AJAX endpoint that answers only a
request whose Referer is the listing page; without it the reply is "Unauthorized Activity Has
Been Detected". The first 25 rows of each are read. SEBI's RSS carries almost only enforcement
orders and the 30 newest items, which is why these were missing.

**Orders about named people and firms are not kept.** SEBI's feed carries every recovery,
release, prohibitory and adjudication order, some with the person's PAN, and the classifier
read "order" in a regulator's title as a notification. `is_case_specific` in
`scripts/fetch_all.py` drops them at fetch and from the stored archive (180 of 2,000 on
27 October: 135 SEBI, 42 TRAI consumer workshops run by telecom firms, 3 IRDAI orders on
named insurers). SEBI regulations, circulars and master circulars stay. Instruments are not
subject to the per-source cap, so a filter like this is what keeps a chatty feed from filling
the archive. After a change that makes many old records new, run the refresh by hand with
`quiet` on so the alert steps stay silent.

**Office business is not kept (25 December 2026).** Official pages list tenders, vacancies,
staff transfers, seniority lists, money-market auctions, greeting banners and, twice, a defaced
page ("Hacked by ..."). `is_housekeeping` in `scripts/housekeeping.py` drops them at fetch and
from the stored archive, 346 of 1,700 official records on the day it was written, and every one of
those titles was read. It is applied to official sources only. The old word list in
`scrape_dated_links` covered four sources; every feed and scraper passes through this one.
Staff words (recruitment, appointment, promotion) do not drop a title that names a rule, scheme, draft
or amendment, because recruitment rules are an instrument. Read every title it removes before
widening it: `tests/test_housekeeping.py` holds the cases on both sides. The archive shrinks by more
than the filter removes, because news is capped at a share of the total. Later the same day the filter was
extended to results of prize and book-writing schemes, quizzes with cash prizes, public holiday orders,
official day celebrations and staff achievements: 15 more records, every title read.

## Writing check

`scripts/check_copy.py` is a ratchet over the prose a reader sees (pages,
posts, string literals in `src/lib`, the root documents): no em dash, no
banned word, no "not X but Y", no emoji. The baseline is empty. The page formerly named
"Policy Landscape" is "Policy Map" (the owner's choice, 27 October 2026); its URL
is still `/landscape/` so links keep working. A count that rises or falls fails; `--update` lowers it and
refuses to raise it. Policy records are not ours and are not read.

## The top bar and the look come from ImpactMojo

Since 25 December 2026 the page opens with the ImpactMojo top bar. It fills
`<div class="im-bar-slot" data-im-bar data-theme-key="pd-theme">`; without
JavaScript the slot shows one link to impactmojo.in. `public/site-chrome/` is a copy.
Edit the originals in the ImpactMojo repository, run
`python3 scripts/sync-guest-chrome.py` there, and commit the result here.

- The bar owns the theme and the reading font. It keeps `light`, `dark` or
  `system` under `pd-theme`, sets `data-theme` on `<html>` and sends `im:theme`.
  A script in `<head>` that sets the theme before first paint must treat
  `system` as no choice.
- Log in always looks signed out here, because the session belongs to
  www.impactmojo.in.
- The slot carries `transition:persist="im-bar"`, because the site changes pages
  without a reload and the bar must not be built twice. The site keeps its own
  header and menu under it, and the D key presses the bar's theme button.
- The look is the one the other ImpactMojo data sites share: a paper ground,
  Source Serif 4 headings, Inter for controls, a 2px rule over a section,
  hairlines inside it, no shadows and no rounded corners. The values in
  `src/styles/global.css` repeat `css/data-site.css` in the ImpactMojo
  repository. Fonts are served from `public/site-chrome/fonts`, and the site
  icon is ImpactMojo's, copied by the same script.
- `tests/test_shared_bar.py` fails if the slot, a file or the theme key
  goes missing. It was fault-injected.

## Colour: ink and fill are different tokens

`--color-accent` is a link colour in the light theme and a pale blue in the
dark one, so white text on it measured 2.14:1. A filled control is always
`--color-accent-fill` with `--color-on-fill`; both flip with the theme (ink on
paper, then paper on ink), so never write white on the fill. `--ink-good`, `--ink-bad`,
`--ink-warn`, `--ink-slate` and `--ink-teal` are the text colours for
status words and flip with the theme; `--type-*` are fills and tints, and a
badge's text is `color-mix` of the type colour into `--color-text`. Heat-map
cells use `src/lib/heat.ts`, opaque fills in two bands (dark text on a tint,
white on a deep blue), measured at 6.7:1 or better in both themes. An axe run
over 34 page types at 390x844 and 1280x900 in both themes found 157 distinct
failing selectors at the start of the 27 October 2026 pass. The last full run
showed one (a link in the sources page explainer); it was fixed and the pages
that share the rule were rechecked clean, but no full run followed it. The
audit script lived in the session scratchpad, so rerun axe over a changed page
rather than trusting this paragraph.

## Parliament notices, the year in review, and the build-time override

`data/parliament_sessions.json` carries two notice blocks the Parliament page prints above its statistics:
`current_sitting` (the special sitting of 30 November to 3 December 2026, now a concluded record) and
`winter_session` (21 to 30 December 2026, from the PIB note of 20 December). Each has its own `kicker`, `status`,
`summary`, `items` and `sources`, and the page prints whatever is there. They are deliberately not entries in
`sessions[]`: the headline "Scheduled Time Used" reads the last entry's `productivity_pct`, and a sitting still in
progress has none. A notice goes stale without any commit, and the 1 December version of the special sitting said
"no Winter Session has been announced" three weeks before a Winter Session began, so re-read both blocks against
PIB and PRS after every sitting and bump `metadata.last_updated`. Bills that have become Acts leave
`key_pending_bills`, as the page's own attribution line says. A vote count or an assent date goes in only when a
primary source (PIB, the Gazette, a PRS bill page) or a named newspaper states it; an aggregator's figure does not.

`/year-in-review/` computes its Parliament, Budget, evidence and tracker figures from the data files. The delimitation timeline and the Winter Session line are hand-written from PIB, The Hindu and PRS, with the sources printed beside them. Its tracker section starts at the earliest
dated 2026 record in `policies.json`, because that archive is a rolling window of 2,000 records (it began on
8 September 2026 when the page was written) and a count of it describes the window and not the year. Parliament,
the Budget and the evidence file cover the whole year. Change the `YEAR` constant, and re-read the hand-written
delimitation timeline against its sources, when the next year's version is made.

`package.json` carries `overrides` for `css-select`, `css-what` and `domutils`. Astro 7.5.3 pins svgo 4.1.0, which
pulls versions of those three that `npm audit` rates high (denial of service on deeply nested documents). The fix npm
offers is a downgrade to Astro 5. The override takes css-select 7, css-what 8.1 and domutils 4.1, and svgo's
optimisation was run against a test SVG afterwards. Remove the override when a release of svgo depends on the patched
versions.

The `Tests` workflow fails with no jobs on every pull request opened by the update workflow, and has done since at
least 25 November 2026. It passes on pushes and on Dependabot pull requests. The cause was not established: the
update workflow merges and deletes the branch within seconds, which may leave the run with nothing to check out. The
gate that matters is `pytest tests/` inside `update-policies.yml`, which runs before the merge.

## One row, one footer and full width across the ImpactMojo sites (25 December 2026)

The ten sites listed on impactmojo.in/live-projects.html share the ImpactMojo
bar, the row under it (mark, name, this site's pages) and the footer, at the
owner's request. The row and footer rules are `.sr-row` and `.sr-foot`, from
`css/site-row.css` in the ImpactMojo repository, which `sync-guest-chrome.py`
adds to the end of the copied `site-chrome.css`. Change them there.
- This site keeps its own header in `Base.astro` for the Explore menu, set to the same height, mark and name.
- Everything runs the width of the window with `--im-edge` at each side, so the
  bar, the row, the page and the footer line up. Do not bring back a centred
  container. Introductions and notes stop at 72rem.
- The device, light and dark buttons are always visible in the bar, except
  under 380px where one button steps through them. The bar's menu folds at 1220px.
- The list of sister sites in the footer is filled by the bar's script into
  `[data-im-family]`; without JavaScript it is one link to the list.
