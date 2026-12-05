# Kenya virtual assets × Circle — $UM-Radar node pack (2026-12-04)

Additive OSINT pack built from the National Treasury's own post about the 4 December 2026 meeting
between Cabinet Secretary John Mbadi and Circle CEO Jeremy Allaire in Nairobi.

**Status: DRAFT — committed locally, not deployed. `publish_x=false`. No X post sent.**

| | |
|---|---|
| Event | `kenya-treasury-circle-usdc-2026` — The National Treasury, Treasury Building, Harambee Avenue, Nairobi · Fri 4 Dec 2026 |
| People | 7 — `john-mbadi`, `jeremy-allaire`, `saeeda-jaffar`, `nima-elmi`, `daniel-mainda`, `philip-thigo`, `allan-kakai` |
| Organisations | 5 — `circle`, `national-treasury-kenya`, `nifca`, `nairobi-securities-exchange`, `virtual-assets-chamber` |
| Currency order | KES first, then USD / EUR / USDC, then regional codes |
| Languages | in-page EN + a Kiswahili block (`descSw`) on each person dossier; Kiswahili line on the event page |

## Primary sources

1. `https://x.com/KeTreasury/status/2128879833937580150` — the Treasury's post, 4 Dec 2026 15:51 GMT.
   Names the six attendees, the VASP Act, and the stated aims (investment, cheaper cross-border
   payments, consumer protection, financial stability). Reproduced verbatim in `sources.md`.
2. `https://x.com/jerallaire/status/2129050699870949619` — Allaire, 5 Dec 2026 03:10 GMT, on the same meeting.
3. `https://www.circle.com/pressroom/nairobi-securities-exchange-and-circle-collaborate-to-explore-onchain-infrastructure-for-capital-markets-in-kenya` — NSE × Circle MOU, Nairobi dateline 3 Dec 2026, quote from NSE CEO Frank Mwiti.
4. `https://www.circle.com/pressroom/luno-partners-with-circle-to-explore-the-next-generation-of-finance-in-africa` — Luno MOU, 1 Dec 2026 (South Africa, Nigeria, Kenya).
5. `https://www.treasury.go.ke/fcpa-hon-john-mbadi-ngongo-egh-cabinet-secretary-national-treasury-and-economic-planning` and `https://www.pfmr.go.ke/about/leadership/hon-fcpa-john-mbadi-ng-ongo-egh` — Mbadi's official bios.
6. `https://www.afis.africa/en/sb_speaker/saeeda-jaffar`, `https://executive-moves.com/profile/saeeda-jaffar` — Jaffar.
7. `https://www.weforum.org/people/nima-elmi-6d57618d11`, `https://theorg.com/org/circle/org-chart/nima-elmi` — Elmi.
8. `https://nifca.go.ke/our-team`, `https://nifca.go.ke/press-releases/5` — Mainda / NIFCA.
9. `https://techenvoy.go.ke`, `https://www.weforum.org/people/philip-thigo` — Thigo.
10. `https://www.virtualassetchamber.com`, `https://ict.go.ke/ps-tanui-hosts-virtual-asset-chamber-and-binance-delegation` — Kakai / VAC.
11. `https://www.spencer-west.com/news/kenyas-virtual-asset-service-providers-regulations-2026-regulatory-framework-now-operational`, `https://www.pwc.com/ke/en/assets/pdf/legal-alert-virtual-assets-service-providers-2026.pdf` — VASP Act 2025 + VASP Regulations 2026 (gazetted 22 Jul 2026, Legal Notice No. 134; joint CBK/CMA notice 13 Nov 2026).

## Verification

| Entity | Claim used | Sources | Confidence | Label |
|---|---|---|---|---|
| John Mbadi | CS, National Treasury & Economic Planning since 8 Aug 2024; ex-ODM chair, MP Gwassi/Suba/Suba South, Leader of Minority, PAC chair | treasury.go.ke, pfmr.go.ke, Wikipedia | 95 | VERIFIED |
| Jeremy Allaire | Co-founder/chairman/CEO Circle (NYSE: CRCL); in Nairobi 4 Dec; own post 5 Dec | KeTreasury post, @jerallaire, circle.com | 98 | VERIFIED |
| Saeeda Jaffar | MD Middle East & Africa, Circle; ex-Visa SVP GCC | AFIS, Executive Moves, LiquidityFinder | 92 | VERIFIED |
| Nima Elmi | VP Strategy & Policy EMEA, Circle since Jul 2024; WEF YGL 2016 | WEF, The Org, Innovate Finance | 92 | VERIFIED |
| Daniel Mainda | First substantive CEO, NIFCA, appointed Dec 2024; ex-SBM Bank Kenya | nifca.go.ke, LinkedIn, Africa Tech Summit | 95 | VERIFIED |
| Philip Thigo | Special Envoy on Technology, Office of the President; MBS 12 Dec 2023 | techenvoy.go.ke, WEF, LinkedIn | 96 | VERIFIED |
| Allan Kakai | Founding director, Virtual Assets Chamber of Commerce; Legal Chief, Steakhouse Financial | ict.go.ke, TechCabal, Daily Nation, theflipside | 85 | VERIFIED |
| NSE | Principal securities exchange; MOU with Circle 3 Dec 2026 to explore USDC/Arc | Circle pressroom, nse.co.ke, TechTrendsKE | 96 | VERIFIED |
| VASP framework | VASP Act 2025; Regulations 2026 gazetted 22 Jul 2026; CBK/CMA notice 13 Nov 2026 | Spencer West, PwC KE, Afriwise | 88 | VERIFIED |

No net worth, valuation, funding, volume or deal size is asserted for any person or organisation in this pack.

## Corrections and carve-outs against the brief

- **Act name.** The brief says "Virtual Asset Service Providers Act — enacted". Precise form used on the
  pages: **VASP Act, 2025**, operationalised by the **VASP Regulations, 2026** (gazetted 22 July 2026,
  Legal Notice No. 134), with the joint CBK/CMA public notice of 13 November 2026 directing providers to
  apply. Dual regulator: CBK for payments/custody/stablecoin issuance, CMA for exchanges/tokenisation.
- **Kakai's body.** The brief's "Virtual Assets Chamber (VAC/VACC)" resolves to the **Virtual Assets
  Chamber of Commerce** (virtualassetchamber.com, HTTP 200); he is described in government releases as a
  director and by the press as "founding director".
- **Swahili is not a site locale.** The worker ships 21 locales (en, zh, ja, hi, ar, es, pt, ru, ko, id,
  tr, vi, th, it, nl, pl, he, kk, de, fr, sv) — no `sw` route. Adding `sw` to a node's `languages` array
  would emit dead `/<lang>/radar/…` chips, so Kiswahili is delivered as an **in-page block** instead:
  a new optional `descSw` field rendered under "🇰🇪 Kwa Kiswahili" on every person dossier, plus one
  Kiswahili sentence in the event `sub`. A real `/sw/` locale would be a separate i18n project.
- **Images.** Nothing is re-hosted. The Treasury's three photographs sit in the source post but rights and
  attribution are unconfirmed, so `photos: []` and `photoQaa: NONE_SHIPPED`; person pages fall back to
  initials avatars. Pins are real coordinates, no diffusion geography.
- **No homepage change.** No rail, no counter change — the homepage was left untouched.

## How it was built

```
scripts/patch-kenya-virtual-assets-20261205.py     # idempotent, additive, own BEGIN/END block
  → Object.assign(RADAR_ENTITIES, {...})           # 12 nodes
  → Object.assign(CORE_EVENTS, {...})              # 1 event
  → Object.assign(UM_DFM_PIN_ALLOW, {...})         # 7 person pins
um-radar-seo-worker.js                             # + swBlock (descSw) in radarNodeHTML
```

Local verification (wrangler dev, `--local`, port 8799):

| Route | Result |
|---|---|
| `/person/john-mbadi` | 200 · 49,613 B · canonical `/person/john-mbadi` · KES chips · Kiswahili block |
| `/person/jeremy-allaire` | 200 · canonical set · Kiswahili block |
| `/company/circle` | 200 · canonical set |
| `/company/nifca` | 200 · 42,817 B · canonical set |
| `/radar/kenya-treasury-circle-usdc-2026` | 200 · 24,998 B · 12 hreflang entries · Kiswahili line |
| `/api/radar/geojson.json` | 1,600 features (+5: 4 person/location pins, event) |

Zero `zo.space` links on any new page.

## Deploy (only on your word)

```
cd /home/workspace/unicornsmap-com
node --check um-radar-seo-worker.js
bash scripts/deploy-worker.sh
```
The standing `event-photo-assets-qaa` gate prints FAIL (hero-less nodes, pre-existing debt) and does not abort.

## Ecosystem entry points (the "accelerator" ask)

The brief asked for accelerators / related orgs in a GitHub dataset. No accelerator appears in the Treasury's
post, Circle's releases or the VASP instruments, so none is invented. What the source material does support,
and what is carried in `kenya-virtual-assets-2026.nodes.json`:

| Body | Function a founder/investor actually uses | Node |
|---|---|---|
| NIFCA | Certification into the NIFC framework — the state's on-ramp for financial firms, funds and fintechs | `nifca` |
| Virtual Assets Chamber of Commerce | Industry body that carried the VASP consultation; the lobbying front door | `virtual-assets-chamber` |
| NSE | Listing and now an onchain-settlement MOU with Circle | `nairobi-securities-exchange` |
| National Treasury | The licensing authority's parent ministry; publishes the regulations | `national-treasury-kenya` |

Repo: `github.com/alexdolbun/kenya-virtual-assets-circle-2026-osint-um-radar` (public, pushed 2026-12-05).

## Full route sweep (local, wrangler dev --local, port 8798)

13/13 routes HTTP 200 — 7 `/person/*` (47,954–49,705 B, each with the Kiswahili block), 5 `/company/*`
(41,966–44,917 B), 1 `/radar/kenya-treasury-circle-usdc-2026` (25,184 B, Kiswahili line). Zero `zo.space`
links on any of them. `/api/radar/geojson.json` = 1,600 features.
