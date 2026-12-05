#!/usr/bin/env python3
"""Additive, idempotent Kenya virtual-assets pack (2026-12-05).

7 people, 5 organisations and 1 meeting node from the National Treasury / Circle
meeting of 4 December 2026 (source: @KeTreasury status 2128879833937580150).

Writes:
  src/data/kenya-virtual-assets-2026.nodes.json   (entities, for reuse / GitHub)
  src/data/kenya-virtual-assets-2026.event.json   (meeting node)

And inserts ONE block into um-radar-seo-worker.js between
KENYA-VIRTUAL-ASSETS-20261205-BEGIN / -END, re-generated on every run:
  Object.assign(RADAR_ENTITIES, {...});
  Object.assign(CORE_EVENTS, {...});
  Object.assign(UM_DFM_PIN_ALLOW, {...});

It never edits or removes an existing node: any slug already declared outside
its own block is skipped with a warning.

Usage: python3 scripts/patch-kenya-virtual-assets-20261205.py [--dry-run]
"""
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKER = ROOT / "um-radar-seo-worker.js"
BEGIN = "// KENYA-VIRTUAL-ASSETS-20261205-BEGIN"
END = "// KENYA-VIRTUAL-ASSETS-20261205-END"

SRC_TREASURY_X = "https://x.com/KeTreasury/status/2128879833937580150"
SRC_ALLAIRE_X = "https://x.com/jerallaire/status/2129050699870949619"
SRC_CIRCLE_NSE = "https://www.circle.com/pressroom/nairobi-securities-exchange-and-circle-collaborate-to-explore-onchain-infrastructure-for-capital-markets-in-kenya"
SRC_CIRCLE_LUNO = "https://www.circle.com/pressroom/luno-partners-with-circle-to-explore-the-next-generation-of-finance-in-africa"
SRC_MBADI_TREASURY = "https://www.treasury.go.ke/fcpa-hon-john-mbadi-ngongo-egh-cabinet-secretary-national-treasury-and-economic-planning"
SRC_MBADI_PFMR = "https://www.pfmr.go.ke/about/leadership/hon-fcpa-john-mbadi-ng-ongo-egh"
SRC_JAFFAR = "https://www.afis.africa/en/sb_speaker/saeeda-jaffar"
SRC_JAFFAR_MOVES = "https://executive-moves.com/profile/saeeda-jaffar"
SRC_ELMI_WEF = "https://www.weforum.org/people/nima-elmi-6d57618d11"
SRC_ELMI_ORG = "https://theorg.com/org/circle/org-chart/nima-elmi"
SRC_NIFCA_TEAM = "https://nifca.go.ke/our-team"
SRC_NIFCA_PR = "https://nifca.go.ke/press-releases/5"
SRC_THIGO_OSET = "https://techenvoy.go.ke"
SRC_THIGO_WEF = "https://www.weforum.org/people/philip-thigo"
SRC_VAC = "https://www.virtualassetchamber.com"
SRC_VAC_MOICT = "https://ict.go.ke/ps-tanui-hosts-virtual-asset-chamber-and-binance-delegation"
SRC_VASP_REGS = "https://www.spencer-west.com/news/kenyas-virtual-asset-service-providers-regulations-2026-regulatory-framework-now-operational"
SRC_VASP_PWC = "https://www.pwc.com/ke/en/assets/pdf/legal-alert-virtual-assets-service-providers-2026.pdf"
SRC_NSE = "https://www.nse.co.ke"
SRC_NSE_NEWS = "https://techtrendske.co.ke/2026/12/03/nse-and-circle-explore-using-usdc-for-kenyas-capital-markets"
SRC_CIRCLE_HOME = "https://www.circle.com"

KES_CCY = ["KES", "EUR", "USD", "USDC", "GBP", "JPY", "CNY", "AED", "INR"]
LANGS = ["en", "fr", "ar", "pt", "zh", "ru", "hi", "de", "es"]

ATTRIB = "Mapped by Aleksei Dolgikh @alexdolbun — public OSINT only, verified 2026-12-05."


def org(slug, name, title, desc, city, lat, lng, relations, sources, extra=None):
    n = {
        "type": "organization",
        "slug": slug,
        "name": name,
        "title": title,
        "desc": desc,
        "confidence": "HIGH",
        "status": "VERIFIED",
        "pin_type": "city_centroid",
        "city": city,
        "lat": lat,
        "lng": lng,
        "relations": relations,
        "currencies": KES_CCY,
        "languages": LANGS,
        "sources": sources,
        "attribution": ATTRIB,
        "suppressAutoLinks": True,
        "crossSiteLinks": True,
        "x402Price": 4.99,
        "affiliateCode": "RN982CZZ-BNKR",
    }
    if extra:
        n.update(extra)
    return n


ENTITIES = {}

# ---------------------------------------------------------------- people
ENTITIES["john-mbadi"] = {
    "type": "person",
    "slug": "john-mbadi",
    "name": "John Mbadi Ng'ongo",
    "handle": "JohnMbadiN",
    "honorific": "Hon. FCPA",
    "pin_type": "city_centroid",
    "title": "Cabinet Secretary, The National Treasury and Economic Planning, Republic of Kenya",
    "confidence": "HIGH",
    "status": "PUBLIC",
    "ogLocale": "en_KE",
    "img": "",
    "city": "Nairobi, Kenya",
    "lat": -1.2893,
    "lng": 36.8247,
    "desc": "Hon. FCPA John Mbadi Ng'ongo, EGH, is Kenya's Cabinet Secretary for The National Treasury and Economic Planning — the office that carries the VASP Act and its 2026 regulations. Appointed on 8 August 2024 in the broad-based government formed after the June 2024 Finance Bill protests, he came from the opposition benches: ODM national chairman, MP for Gwassi, then Suba and Suba South, Leader of Minority in the National Assembly, and chair of the Public Accounts Committee as a nominated MP before the cabinet post. Accountant by training (BCom and MBA, University of Nairobi; ICPAK member; formerly senior accountant at the University of Nairobi), with 28 years of finance experience, and a member of the taskforce that drafted the Public Finance Management Act, 2012. On 4 December 2026 he received Circle CEO Jeremy Allaire at the Treasury to discuss Kenya's virtual assets framework and digital-finance opportunities; the Treasury's own post is the source for the meeting and for the government's stated aims — attract investment, cheaper cross-border payments, consumer protection and financial stability. Public OSINT only; no figure is attributed to him here.",
    "descSw": "Mhe. John Mbadi Ng'ongo, EGH, ni Waziri wa Hazina na Mipango ya Uchumi wa Kenya — ofisi inayosimamia Sheria ya Watoa Huduma za Mali Pepe (VASP Act) na kanuni zake za 2026. Aliteuliwa tarehe 8 Agosti 2024. Aliwahi kuwa mbunge wa Gwassi, Suba na Suba Kusini, Kiongozi wa Walio Wachache Bungeni, na mwenyekiti wa Kamati ya Hesabu za Umma. Ni mhasibu aliyesajiliwa (ICPAK). Tarehe 4 Desemba 2026 alikutana na Mkurugenzi Mtendaji wa Circle, Jeremy Allaire, kujadili mfumo wa sheria wa mali pepe na fursa za fedha za kidijitali nchini Kenya.",
    "locations": [
        {"label": "The National Treasury — Treasury Building", "city": "Nairobi", "country": "Kenya", "type": "Government office", "lat": -1.2893038, "lng": 36.8247008, "desc": "Harambee Avenue, Nairobi CBD. OpenStreetMap way 106296560. Building-level pin; no suite asserted."}
    ],
    "opco": [
        {"name": "The National Treasury and Economic Planning", "type": "Cabinet ministry", "desc": "Fiscal policy, public finance and the VASP licensing framework; hosts NIFCA as a state corporation."},
        {"name": "Orange Democratic Movement (ODM)", "type": "Political party", "desc": "National chairman until his 2024 cabinet appointment."}
    ],
    "relations": [
        {"name": "The National Treasury and Economic Planning (Kenya)", "slug": "national-treasury-kenya", "href": "/company/national-treasury-kenya", "relation": "Cabinet Secretary", "type": "org"},
        {"name": "Nairobi International Financial Centre Authority", "slug": "nifca", "href": "/company/nifca", "relation": "Parent ministry — NIFCA is a state corporation under the Treasury", "type": "org"},
        {"name": "Jeremy Allaire", "slug": "jeremy-allaire", "href": "/person/jeremy-allaire", "relation": "Received Circle's CEO at the Treasury, 4 December 2026", "type": "person"},
        {"name": "Kenya National Treasury x Circle — virtual assets meeting", "slug": "kenya-treasury-circle-usdc-2026", "href": "/radar/kenya-treasury-circle-usdc-2026", "relation": "Host of the meeting", "type": "event"}
    ],
    "currencies": KES_CCY,
    "languages": LANGS,
    "alphaWatchlist": [
        {"h": "VASP licensing", "text": "Whether CBK and CMA issue the first tranche of VASP licences in 2027 — and whether a stablecoin-issuance licence goes to an offshore issuer operating into Kenya rather than a local one."},
        {"h": "Treasury stance", "text": "What the Treasury does next on the 3% digital-asset tax line and on the local-presence rule, the two provisions industry has lobbied hardest against."}
    ],
    "links": [
        {"label": "X — @JohnMbadiN", "href": "https://x.com/JohnMbadiN"},
        {"label": "National Treasury — CS profile", "href": SRC_MBADI_TREASURY},
        {"label": "PFMR — leadership profile", "href": SRC_MBADI_PFMR}
    ],
    "sources": [SRC_TREASURY_X, SRC_MBADI_TREASURY, SRC_MBADI_PFMR, "https://en.wikipedia.org/wiki/John_Mbadi"],
    "sameAs": ["https://x.com/JohnMbadiN", "https://en.wikipedia.org/wiki/John_Mbadi"],
    "attribution": ATTRIB,
    "suppressAutoLinks": True,
    "crossSiteLinks": True,
    "x402Price": 4.99,
    "affiliateCode": "RN982CZZ-BNKR",
}

ENTITIES["jeremy-allaire"] = {
    "type": "person",
    "slug": "jeremy-allaire",
    "name": "Jeremy Allaire",
    "handle": "jerallaire",
    "honorific": "",
    "pin_type": "city_centroid",
    "title": "Co-Founder, Chairman and CEO, Circle Internet Group (NYSE: CRCL) — issuer of USDC",
    "confidence": "HIGH",
    "status": "PUBLIC",
    "ogLocale": "en_US",
    "img": "",
    "city": "New York, United States",
    "lat": 40.7128,
    "lng": -74.006,
    "desc": "Co-founder, chairman and CEO of Circle Internet Group, the New York-listed issuer of USDC (NYSE: CRCL) and the company behind the Arc Layer-1. Circle was founded in 2013 on the thesis that money should move the way the internet moves; USDC is a fully reserved payment stablecoin redeemable 1:1 for US dollars through Circle's regulated affiliates, and the Treasury's own post describes it as the world's second-largest stablecoin. Allaire's Africa push in the first week of December 2026 was a sequence, not a single meeting: an MOU with Luno covering South Africa, Nigeria and Kenya (1 Dec), an MOU with the Nairobi Securities Exchange to explore USDC and Arc for cross-border investment flows, settlement and dividend distribution into and out of Kenya's capital markets (3 Dec, with NSE CEO Frank Mwiti), then the National Treasury meeting with CS John Mbadi (4 Dec). His own post the next morning described the Treasury discussion on stablecoins and 'the role that Kenya can play in driving adoption and change across Africa'. No product launch, volume or revenue figure is asserted here.",
    "descSw": "Jeremy Allaire ni mwanzilishi mwenza, mwenyekiti na Mkurugenzi Mtendaji wa Circle Internet Group (NYSE: CRCL), kampuni inayotoa USDC. Circle ilianzishwa 2013. Wiki ya kwanza ya Desemba 2026 alifanya mfululizo wa mikutano Afrika: makubaliano na Luno (Afrika Kusini, Nigeria, Kenya), makubaliano na Soko la Hisa la Nairobi kuhusu USDC na Arc, na mkutano na Waziri wa Hazina John Mbadi tarehe 4 Desemba 2026. Hakuna tangazo la bidhaa mpya wala takwimu za mapato zinazodaiwa hapa.",
    "locations": [
        {"label": "Circle — New York", "city": "New York", "country": "United States", "type": "HQ", "lat": 40.7128, "lng": -74.006, "desc": "City-centroid pin. Circle is NYSE-listed (CRCL); no street address asserted."}
    ],
    "opco": [
        {"name": "Circle Internet Group", "type": "Listed company — NYSE: CRCL", "desc": "USDC and EURC issuance through regulated affiliates, Circle Payments Network, Arc Layer-1."},
        {"name": "Arc", "type": "Layer-1 blockchain", "desc": "Circle's open Layer-1, described by the company as an 'economic OS for the internet'; the subject of the NSE MOU alongside USDC."}
    ],
    "relations": [
        {"name": "Circle Internet Group", "slug": "circle", "href": "/company/circle", "relation": "Co-founder, Chairman and CEO", "type": "org"},
        {"name": "Nairobi Securities Exchange", "slug": "nairobi-securities-exchange", "href": "/company/nairobi-securities-exchange", "relation": "Signed the USDC / Arc exploration MOU, 3 December 2026", "type": "org"},
        {"name": "John Mbadi Ng'ongo", "slug": "john-mbadi", "href": "/person/john-mbadi", "relation": "Meeting at the National Treasury, 4 December 2026", "type": "person"},
        {"name": "Nima Elmi", "slug": "nima-elmi", "href": "/person/nima-elmi", "relation": "Circle VP Strategy & Policy EMEA, present at the Treasury meeting", "type": "person"}
    ],
    "currencies": ["KES", "USD", "EUR", "USDC", "GBP", "JPY", "CNY", "AED", "INR"],
    "languages": LANGS,
    "alphaWatchlist": [
        {"h": "2027", "text": "Whether the NSE MOU converts into a live settlement or dividend-distribution pilot — the press release explicitly announces no timelines."},
        {"h": "2027", "text": "Whether Circle applies for a Kenyan stablecoin-issuance or payment licence under the VASP Regulations 2026, or serves Kenya from an offshore regulated affiliate."}
    ],
    "links": [
        {"label": "X — @jerallaire", "href": "https://x.com/jerallaire"},
        {"label": "Circle — NSE collaboration release", "href": SRC_CIRCLE_NSE},
        {"label": "Circle — Luno MOU", "href": SRC_CIRCLE_LUNO}
    ],
    "sources": [SRC_TREASURY_X, SRC_ALLAIRE_X, SRC_CIRCLE_NSE, SRC_CIRCLE_LUNO, SRC_CIRCLE_HOME],
    "sameAs": ["https://x.com/jerallaire", SRC_CIRCLE_HOME],
    "attribution": ATTRIB,
    "suppressAutoLinks": True,
    "crossSiteLinks": True,
    "x402Price": 4.99,
    "affiliateCode": "RN982CZZ-BNKR",
}

ENTITIES["saeeda-jaffar"] = {
    "type": "person",
    "slug": "saeeda-jaffar",
    "name": "Saeeda Jaffar",
    "handle": "",
    "honorific": "Dr.",
    "pin_type": "city_centroid",
    "title": "Managing Director, Middle East & Africa, Circle Internet Group",
    "confidence": "HIGH",
    "status": "PUBLIC",
    "ogLocale": "en_AE",
    "img": "",
    "city": "Dubai, United Arab Emirates",
    "lat": 25.2048,
    "lng": 55.2708,
    "desc": "Managing Director for Middle East & Africa at Circle, appointed alongside Circle's ADGM Financial Services Permission from the FSRA in Abu Dhabi — the licence that lets Circle provide regulated payment and settlement services from the UAE. Before Circle she was Senior Vice President and Group Country Manager for the GCC at Visa, and before that held leadership roles at McKinsey & Company, Bain & Company and Alvarez & Marsal; the public bios give her more than twenty years across the Middle East, Europe and the United States in financial services, strategy, M&A and performance improvement. Sits on the Board of Trustees of Kuwait University, advises the Sharjah Entrepreneurship Center (Sheraa) and the Dubai International Chamber's Advisory Council, and previously served as a non-executive board member of United Arab Bank; named to Forbes Middle East's 100 Most Powerful Women in 2023, 2024 and 2025. Her mandate is to broaden Circle's partnerships with financial institutions, fintechs and regulators across the UAE and wider MEA, which is the mandate she was carrying into Nairobi on 4 December 2026.",
    "descSw": "Dk. Saeeda Jaffar ni Mkurugenzi Mtendaji wa Circle kwa Mashariki ya Kati na Afrika. Aliteuliwa wakati Circle ilipopata leseni ya FSRA ya ADGM. Kabla ya hapo alikuwa Makamu wa Rais Mkuu na Meneja wa Nchi wa Kundi la Visa kwa Ghuba, na alifanya kazi McKinsey, Bain na Alvarez & Marsal. Alikuwa miongoni mwa wanawake 100 wenye nguvu zaidi wa Forbes Middle East (2023–2025). Kazi yake ni kupanua ushirikiano wa Circle na taasisi za fedha na wadhibiti kanda ya Mashariki ya Kati na Afrika; alikuwa Nairobi tarehe 4 Desemba 2026.",
    "locations": [
        {"label": "Circle MEA — Dubai", "city": "Dubai", "country": "United Arab Emirates", "type": "Regional office", "lat": 25.2048, "lng": 55.2708, "desc": "City-centroid pin. Circle serves the region under its ADGM FSP licence; no DIFC/ADGM suite asserted."}
    ],
    "opco": [
        {"name": "Circle Internet Group — MEA", "type": "Regional leadership", "desc": "Managing Director, Middle East & Africa: financial institutions, fintechs, enterprises and regulators."}
    ],
    "relations": [
        {"name": "Circle Internet Group", "slug": "circle", "href": "/company/circle", "relation": "Managing Director, Middle East & Africa", "type": "org"},
        {"name": "Jeremy Allaire", "slug": "jeremy-allaire", "href": "/person/jeremy-allaire", "relation": "Circle CEO, present at the Treasury meeting", "type": "person"},
        {"name": "Kenya National Treasury x Circle — virtual assets meeting", "slug": "kenya-treasury-circle-usdc-2026", "href": "/radar/kenya-treasury-circle-usdc-2026", "relation": "Present, per the Treasury's post", "type": "event"}
    ],
    "currencies": ["KES", "AED", "USD", "EUR", "USDC", "GBP", "SAR", "JPY"],
    "languages": ["en", "ar", "fr", "pt", "zh", "ru", "hi", "de", "es"],
    "alphaWatchlist": [
        {"h": "2027", "text": "Whether Circle's MEA book adds a Kenya-licensed entity or serves Kenya from the ADGM permission, and which local banks or fintechs it onboards first."}
    ],
    "links": [
        {"label": "AFIS — speaker profile", "href": SRC_JAFFAR},
        {"label": "Executive Moves — career profile", "href": SRC_JAFFAR_MOVES}
    ],
    "sources": [SRC_TREASURY_X, SRC_JAFFAR, SRC_JAFFAR_MOVES, "https://executive-moves.com/uncategorized/circle-secures-adgm-license-appoints-dr-saeeda-jaffar-as-regional-md-for-middle-east-africa"],
    "sameAs": [SRC_JAFFAR],
    "attribution": ATTRIB,
    "suppressAutoLinks": True,
    "crossSiteLinks": True,
    "x402Price": 4.99,
    "affiliateCode": "RN982CZZ-BNKR",
}

ENTITIES["nima-elmi"] = {
    "type": "person",
    "slug": "nima-elmi",
    "name": "Nima Elmi",
    "handle": "",
    "honorific": "",
    "pin_type": "city_centroid",
    "title": "Vice President, Strategy & Policy, EMEA, Circle Internet Group",
    "confidence": "HIGH",
    "status": "PUBLIC",
    "ogLocale": "en_GB",
    "img": "",
    "city": "London, United Kingdom",
    "lat": 51.5074,
    "lng": -0.1278,
    "desc": "Circle's Vice President for Strategy & Policy across Europe, the Middle East and Africa since July 2024, running regulatory strategy and market-entry policy for the region. The Africa half of that job is not incidental: she co-founded The Africa Dialogues, sits on the Africa Digital Assets Policy & Strategy working group of the Regulatory Futures Index, and her earlier career ran through East African government — Chief of Staff at Somaliland's Ministry of Foreign Affairs & International Cooperation, Special Adviser to the African Union Peace Fund, CEO and co-founder of Africa House — plus Head of Public Policy at Bumble, an associate at Allen & Overy and a research fellowship at Harvard Law School. Harvard LLM, Oxford Legal Practice Course, King's College London LLB. Selected as a World Economic Forum Young Global Leader in 2016 and a UK Powerlist Rising Star; a B20 South Africa 2025 digital-transformation member. She is the policy counterpart in the room whenever Circle's Africa memoranda need a regulator-facing architect — including the Treasury meeting of 4 December 2026.",
    "descSw": "Nima Elmi ni Makamu wa Rais wa Mkakati na Sera (EMEA) katika Circle tangu Julai 2024, akiongoza mikakati ya udhibiti kwa Ulaya, Mashariki ya Kati na Afrika. Alianzisha The Africa Dialogues na amefanya kazi katika serikali ya Afrika Mashariki — Mkuu wa Wafanyakazi katika Wizara ya Mambo ya Nje ya Somaliland, mshauri maalum wa Mfuko wa Amani wa Umoja wa Afrika. Alikuwa miongoni mwa vijana wa dunia wa WEF (2016). Alikuwa Nairobi tarehe 4 Desemba 2026.",
    "locations": [
        {"label": "Circle EMEA — London base", "city": "London", "country": "United Kingdom", "type": "Office", "lat": 51.5074, "lng": -0.1278, "desc": "City-centroid pin; public profiles list London as her base. No street address asserted."}
    ],
    "opco": [
        {"name": "Circle Internet Group — EMEA policy", "type": "Regulatory strategy", "desc": "VP Strategy & Policy EMEA: licensing strategy, regulatory engagement, market entry."},
        {"name": "The Africa Dialogues", "type": "Community / platform", "desc": "Co-founder; a forum on Africa's digital revolution."}
    ],
    "relations": [
        {"name": "Circle Internet Group", "slug": "circle", "href": "/company/circle", "relation": "VP, Strategy & Policy, EMEA", "type": "org"},
        {"name": "Jeremy Allaire", "slug": "jeremy-allaire", "href": "/person/jeremy-allaire", "relation": "Circle CEO, present at the Treasury meeting", "type": "person"},
        {"name": "Kenya National Treasury x Circle — virtual assets meeting", "slug": "kenya-treasury-circle-usdc-2026", "href": "/radar/kenya-treasury-circle-usdc-2026", "relation": "Present, per the Treasury's post", "type": "event"}
    ],
    "currencies": ["KES", "EUR", "GBP", "USD", "USDC", "AED", "ZAR"],
    "languages": ["en", "fr", "ar", "pt", "zh", "ru", "hi", "de", "es"],
    "alphaWatchlist": [
        {"h": "2026-27", "text": "Which African jurisdiction Circle's policy team treats as the model file — Kenya's dual CBK/CMA regime, Nigeria's SEC route, or South Africa's FSCA licensing — since the Luno MOU names all three."}
    ],
    "links": [
        {"label": "WEF — Young Global Leader profile", "href": SRC_ELMI_WEF},
        {"label": "The Org — Circle org chart", "href": SRC_ELMI_ORG},
        {"label": "Regulatory Futures Index — working group", "href": "https://regulatoryfuturesindex.org/nima-elmi"}
    ],
    "sources": [SRC_TREASURY_X, SRC_ELMI_WEF, SRC_ELMI_ORG, "https://regulatoryfuturesindex.org/nima-elmi"],
    "sameAs": [SRC_ELMI_WEF],
    "attribution": ATTRIB,
    "suppressAutoLinks": True,
    "crossSiteLinks": True,
    "x402Price": 4.99,
    "affiliateCode": "RN982CZZ-BNKR",
}

ENTITIES["daniel-mainda"] = {
    "type": "person",
    "slug": "daniel-mainda",
    "name": "Daniel Mainda",
    "handle": "",
    "honorific": "",
    "pin_type": "city_centroid",
    "title": "Chief Executive Officer, Nairobi International Financial Centre Authority (NIFCA)",
    "confidence": "HIGH",
    "status": "PUBLIC",
    "ogLocale": "en_KE",
    "img": "",
    "city": "Nairobi, Kenya",
    "lat": -1.2893,
    "lng": 36.8247,
    "desc": "First substantive CEO of the Nairobi International Financial Centre Authority, appointed December 2024 — the state corporation under the National Treasury that certifies financial-services firms into the NIFC framework and sells Nairobi as the jurisdiction where capital is structured for Africa. Before NIFCA he spent nearly eight years at SBM Bank Kenya, latterly as Head of Global Banking & Group Collaboration, having helped establish the Kenyan subsidiary and run its global corporates and international banking division; earlier postings at State Bank of Mauritius, Insta Products and Conros Corporation. MBA in Finance and BBA in International Business (United States), with advanced training in strategic management, governance and leadership. Publicly associated with the NIFC's certification pipeline into private equity, venture capital, fund domiciliation, fintech and tokenised securities, with cooperation agreements signed with the Qatar Financial Centre, Astana International Financial Centre and Casablanca Finance City. At the Treasury on 4 December 2026 he was in the room as the institution the government names alongside the Treasury for the virtual-assets and digital-finance pitch.",
    "descSw": "Daniel Mainda ni Mkurugenzi Mtendaji wa kwanza wa Mamlaka ya Kituo cha Fedha cha Kimataifa cha Nairobi (NIFCA), aliteuliwa Desemba 2024. NIFCA ni shirika la serikali chini ya Hazina linalothibitisha makampuni ya huduma za fedha na kuuza Nairobi kama lango la mtaji Afrika. Kabla ya hapo alifanya kazi SBM Bank Kenya kama Mkuu wa Benki ya Kimataifa. Alikuwa kwenye mkutano wa Hazina na Circle tarehe 4 Desemba 2026.",
    "locations": [
        {"label": "NIFCA — Nairobi", "city": "Nairobi", "country": "Kenya", "type": "State corporation", "lat": -1.2893, "lng": 36.8247, "desc": "City-centroid pin over the Nairobi CBD/Treasury cluster; NIFCA publishes no single public street address for this office."}
    ],
    "opco": [
        {"name": "Nairobi International Financial Centre Authority (NIFCA)", "type": "State corporation", "desc": "Established under the NIFC Act; certifies financial-services firms and positions Nairobi as an international financial centre."}
    ],
    "relations": [
        {"name": "Nairobi International Financial Centre Authority", "slug": "nifca", "href": "/company/nifca", "relation": "Chief Executive Officer", "type": "org"},
        {"name": "The National Treasury and Economic Planning (Kenya)", "slug": "national-treasury-kenya", "href": "/company/national-treasury-kenya", "relation": "Parent ministry", "type": "org"},
        {"name": "Kenya National Treasury x Circle — virtual assets meeting", "slug": "kenya-treasury-circle-usdc-2026", "href": "/radar/kenya-treasury-circle-usdc-2026", "relation": "Present, per the Treasury's post", "type": "event"}
    ],
    "currencies": KES_CCY,
    "languages": ["en", "fr", "ar", "pt", "zh", "ru", "hi", "de", "es"],
    "alphaWatchlist": [
        {"h": "2027", "text": "Whether NIFC certification becomes the practical route for a stablecoin or tokenisation entity to hold a Kenyan legal presence — the VASP Regulations require a local office, local management and a Kenyan bank account."},
        {"h": "2027", "text": "Which of the signed IFC cooperation agreements (QFC, AIFC, Casablanca Finance City) produces a first cross-domiciliation of a fund or fintech into Nairobi."}
    ],
    "links": [
        {"label": "NIFC — Our team", "href": SRC_NIFCA_TEAM},
        {"label": "NIFC — press release", "href": SRC_NIFCA_PR},
        {"label": "LinkedIn — Daniel Mainda", "href": "https://www.linkedin.com/in/daniel-mainda-08b616b"}
    ],
    "sources": [SRC_TREASURY_X, SRC_NIFCA_TEAM, SRC_NIFCA_PR, "https://www.africatechsummit.com/nairobi/cth_speaker/daniel-mainda"],
    "sameAs": ["https://www.linkedin.com/in/daniel-mainda-08b616b"],
    "attribution": ATTRIB,
    "suppressAutoLinks": True,
    "crossSiteLinks": True,
    "x402Price": 4.99,
    "affiliateCode": "RN982CZZ-BNKR",
}

ENTITIES["philip-thigo"] = {
    "type": "person",
    "slug": "philip-thigo",
    "name": "Philip Thigo",
    "handle": "pthigo",
    "honorific": "Amb.",
    "pin_type": "city_centroid",
    "title": "Special Envoy on Technology, Office of the President, Republic of Kenya",
    "confidence": "HIGH",
    "status": "PUBLIC",
    "ogLocale": "en_KE",
    "img": "",
    "city": "Nairobi, Kenya",
    "lat": -1.2893,
    "lng": 36.8247,
    "desc": "Kenya's Special Envoy on Technology in the Office of the President — the first appointment of its kind in Africa — running the Office of the Special Envoy on Technology (OSET) and the country's technology-diplomacy and AI-governance agenda. Appointed by President William Ruto; member of the UN Secretary-General's High-Level Advisory Body on Artificial Intelligence since October 2023; awarded the Moran of the Order of the Burning Spear (MBS) on 12 December 2023, Kenya's 60th Independence Day. Before government: founding Africa director and later Executive Director for Africa at Thunderbird School of Global Management (Arizona State University), and a civic-tech builder — Uchaguzi and the Budget Tracking Tool among the landmarks. Apolitical named him among the world's 100 most influential people in digital government (2018) and among its 2025 leaders on AI in government; Mozilla RISE25 in August 2024. His presence at the Treasury on 4 December 2026 puts the technology-policy layer, not only the financial regulator, inside the stablecoin conversation — the same office shaping Kenya's national AI strategy.",
    "descSw": "Balozi Philip Thigo, MBS, ni Mjumbe Maalum wa Rais wa Kenya kuhusu Teknolojia — wa kwanza wa aina hiyo Afrika. Ni mwanachama wa Baraza la Ushauri la Ngazi ya Juu la Umoja wa Mataifa kuhusu Akili Bandia tangu Oktoba 2023. Kabla ya serikali alikuwa Mkurugenzi Mtendaji wa Afrika katika Thunderbird School of Global Management, na alijenga zana za kidijitali za ufuatiliaji wa bajeti. Alihudhuria mkutano wa Hazina na Circle tarehe 4 Desemba 2026, akiwakilisha safu ya sera za teknolojia.",
    "locations": [
        {"label": "Office of the Special Envoy on Technology", "city": "Nairobi", "country": "Kenya", "type": "Government office", "lat": -1.2893, "lng": 36.8247, "desc": "City-centroid pin; the Office publishes no street address."}
    ],
    "opco": [
        {"name": "Office of the Special Envoy on Technology (OSET)", "type": "Government office", "desc": "Technology diplomacy, AI governance and digital-transformation policy inside the Office of the President."}
    ],
    "relations": [
        {"name": "Jeremy Allaire", "slug": "jeremy-allaire", "href": "/person/jeremy-allaire", "relation": "Present in the same Treasury meeting, 4 December 2026", "type": "person"},
        {"name": "John Mbadi Ng'ongo", "slug": "john-mbadi", "href": "/person/john-mbadi", "relation": "Host, Cabinet Secretary for the National Treasury", "type": "person"},
        {"name": "Kenya National Treasury x Circle — virtual assets meeting", "slug": "kenya-treasury-circle-usdc-2026", "href": "/radar/kenya-treasury-circle-usdc-2026", "relation": "Present, per the Treasury's post", "type": "event"}
    ],
    "currencies": KES_CCY,
    "languages": ["en", "fr", "ar", "pt", "zh", "ru", "hi", "de", "es"],
    "alphaWatchlist": [
        {"h": "2027", "text": "Whether the OSET's AI-governance track and the CBK/CMA virtual-asset licensing track converge into one digital-assets policy office — the meeting put both in one room."}
    ],
    "links": [
        {"label": "OSET — official site", "href": SRC_THIGO_OSET},
        {"label": "WEF — profile", "href": SRC_THIGO_WEF},
        {"label": "X — @pthigo", "href": "https://x.com/pthigo"}
    ],
    "sources": [SRC_TREASURY_X, SRC_THIGO_OSET, SRC_THIGO_WEF, "https://www.diplomacy.edu/updates/philip-thigo-named-kenyas-special-envoy-for-technology"],
    "sameAs": ["https://x.com/pthigo", SRC_THIGO_OSET],
    "attribution": ATTRIB,
    "suppressAutoLinks": True,
    "crossSiteLinks": True,
    "x402Price": 4.99,
    "affiliateCode": "RN982CZZ-BNKR",
}

ENTITIES["allan-kakai"] = {
    "type": "person",
    "slug": "allan-kakai",
    "name": "Allan Kakai",
    "handle": "",
    "honorific": "",
    "pin_type": "city_centroid",
    "title": "Founding Director, Virtual Assets Chamber of Commerce (Kenya) | Legal Chief, Steakhouse Financial",
    "confidence": "HIGH",
    "status": "PUBLIC",
    "ogLocale": "en_KE",
    "img": "",
    "city": "Nairobi, Kenya",
    "lat": -1.2893,
    "lng": 36.8247,
    "desc": "Founding director of the Virtual Assets Chamber of Commerce, the Kenyan industry body that carried the sector's position through the drafting of the VASP Bill, and Legal Chief at Steakhouse Financial. He is the most-quoted Kenyan industry voice on the framework's tax architecture — the asset/event/taxpayer distinction that he says confuses users — and on the argument that licensing pulls 'blue-chip institutional players' into a market that previously ran in a grey area, with stablecoin settlement making importer payments effectively instant. Appears alongside Binance's Africa legal lead in the Chamber's press conferences and in the Chamber delegations received at the Ministry of Information, Communications and the Digital Economy. At the Treasury on 4 December 2026 the industry body was seated at the same table as the CS, the NIFC and Circle — which is the detail worth noting: Kenya's stablecoin conversation is running through a licensed-industry channel, not around it.",
    "descSw": "Allan Kakai ni mwanzilishi mwenza wa Baraza la Biashara la Mali Pepe (Virtual Assets Chamber of Commerce) nchini Kenya, na Mkuu wa Sheria katika Steakhouse Financial. Ni sauti inayojulikana zaidi ya sekta kuhusu ushuru wa mali pepe na umuhimu wa leseni kwa wawekezaji wakubwa. Alikuwa kwenye mkutano wa Hazina na Circle tarehe 4 Desemba 2026 — ishara kwamba mazungumzo ya stablecoin yanapita kupitia sekta iliyosajiliwa.",
    "locations": [
        {"label": "Virtual Assets Chamber — Nairobi", "city": "Nairobi", "country": "Kenya", "type": "Industry body", "lat": -1.2893, "lng": 36.8247, "desc": "City-centroid pin; the Chamber publishes no street address."}
    ],
    "opco": [
        {"name": "Virtual Assets Chamber of Commerce", "type": "Industry association", "desc": "Founding director; Kenyan VASP advocacy body."},
        {"name": "Steakhouse Financial", "type": "Company", "desc": "Legal Chief."}
    ],
    "relations": [
        {"name": "Virtual Assets Chamber of Commerce", "slug": "virtual-assets-chamber", "href": "/company/virtual-assets-chamber", "relation": "Founding Director", "type": "org"},
        {"name": "Kenya National Treasury x Circle — virtual assets meeting", "slug": "kenya-treasury-circle-usdc-2026", "href": "/radar/kenya-treasury-circle-usdc-2026", "relation": "Present, per the Treasury's post", "type": "event"}
    ],
    "currencies": KES_CCY,
    "languages": ["en", "fr", "ar", "pt", "zh", "ru", "hi", "de", "es"],
    "alphaWatchlist": [
        {"h": "2027", "text": "Whether the Chamber's tax argument (asset / event / taxpayer) survives the first CBK and KRA implementation guidance — the point where licensing cost meets effective tax rate."}
    ],
    "links": [
        {"label": "Virtual Assets Chamber of Commerce", "href": SRC_VAC},
        {"label": "Ministry of ICT — Chamber delegation", "href": SRC_VAC_MOICT}
    ],
    "sources": [SRC_TREASURY_X, SRC_VAC, SRC_VAC_MOICT, "https://techcabal.com/2025/06/12/kenya-crypto-laws-want-taxes-but-offers-few-answers-in-return/"],
    "sameAs": [SRC_VAC],
    "attribution": ATTRIB,
    "suppressAutoLinks": True,
    "crossSiteLinks": True,
    "x402Price": 4.99,
    "affiliateCode": "RN982CZZ-BNKR",
}

# ---------------------------------------------------------------- organisations
ENTITIES["circle"] = org(
    "circle",
    "Circle Internet Group",
    "Circle (NYSE: CRCL) — USDC and EURC issuer, Arc Layer-1; Kenya and Africa expansion, December 2026",
    "Circle Internet Group is the New York-listed (NYSE: CRCL) internet-financial-platform company behind USDC, a fully reserved payment stablecoin redeemable 1:1 for US dollars through its regulated affiliates, plus EURC, the Circle Payments Network and Arc, its open Layer-1 positioned as an 'economic OS for the internet'. Its Africa push in the first week of December 2026 ran as a sequence: a memorandum with Luno on 1 December covering South Africa, Nigeria and Kenya; a memorandum with the Nairobi Securities Exchange on 3 December to explore USDC and Arc for cross-border investment flows, settlement and the distribution of dividends and proceeds to eligible international investors; and a National Treasury meeting with CS John Mbadi on 4 December, alongside NIFCA, the Special Envoy on Technology and the Virtual Assets Chamber. Circle stated in the NSE release that specific initiatives remain subject to further evaluation, agreement and regulatory requirements and that no product launch or commercial deployment timeline is being announced — so this node carries the memoranda, not a live product. The Treasury's post describes USDC as the world's second-largest stablecoin; that characterisation is the government's, not a figure computed here.",
    "Nairobi, Kenya",
    -1.2893,
    36.8247,
    [
        {"name": "Jeremy Allaire", "slug": "jeremy-allaire", "href": "/person/jeremy-allaire", "relation": "Co-founder, Chairman and CEO", "type": "person"},
        {"name": "Saeeda Jaffar", "slug": "saeeda-jaffar", "href": "/person/saeeda-jaffar", "relation": "Managing Director, Middle East & Africa", "type": "person"},
        {"name": "Nima Elmi", "slug": "nima-elmi", "href": "/person/nima-elmi", "relation": "VP, Strategy & Policy, EMEA", "type": "person"},
        {"name": "Nairobi Securities Exchange", "slug": "nairobi-securities-exchange", "href": "/company/nairobi-securities-exchange", "relation": "USDC / Arc exploration MOU, 3 December 2026", "type": "org"},
        {"name": "Kenya National Treasury x Circle — virtual assets meeting", "slug": "kenya-treasury-circle-usdc-2026", "href": "/radar/kenya-treasury-circle-usdc-2026", "relation": "Meeting with the National Treasury, 4 December 2026", "type": "event"}
    ],
    [SRC_CIRCLE_NSE, SRC_CIRCLE_LUNO, SRC_TREASURY_X, SRC_CIRCLE_HOME],
    extra={
        "locations": [
            {"label": "Circle — New York HQ", "city": "New York", "country": "United States", "type": "HQ", "lat": 40.7128, "lng": -74.006, "desc": "City-centroid pin for the New York base of the NYSE-listed parent."},
            {"label": "Circle MEA — UAE (ADGM FSP)", "city": "Dubai", "country": "United Arab Emirates", "type": "Regional hub", "lat": 25.2048, "lng": 55.2708, "desc": "Circle holds a Financial Services Permission from ADGM's FSRA as a money services provider; this is the licensed base serving the Middle East and Africa."}
        ],
        "links": [
            {"label": "Circle — official site", "href": SRC_CIRCLE_HOME},
            {"label": "Circle — NSE collaboration", "href": SRC_CIRCLE_NSE},
            {"label": "Circle — Luno MOU", "href": SRC_CIRCLE_LUNO}
        ],
        "alphaWatchlist": [
            {"h": "2027", "text": "Whether Circle converts any African memorandum into a licensed local entity — the VASP Regulations 2026 require a Kenyan office, locally based management and a CBK-licensed bank account."}
        ],
    },
)

ENTITIES["national-treasury-kenya"] = org(
    "national-treasury-kenya",
    "The National Treasury and Economic Planning (Kenya)",
    "Kenya's National Treasury — VASP Act 2025, VASP Regulations 2026, and the Circle meeting of 4 December 2026",
    "The National Treasury and Economic Planning is the Kenyan cabinet ministry that holds fiscal policy, the budget and the country's virtual-assets framework. Its legislative sequence is now complete on paper: the Virtual Asset Service Providers Act, 2025 established mandatory licensing and a dual supervisory architecture — the Central Bank of Kenya for payment, custody, fiat-conversion and stablecoin-issuance activity, the Capital Markets Authority for exchanges, brokerage, tokenisation and investment products — and the Virtual Asset Service Providers Regulations, 2026 were gazetted by the Cabinet Secretary on 22 July 2026 as Legal Notice No. 134, with a joint CBK/CMA notice on operationalisation following on 13 November 2026. The regulations require a real Kenyan presence: a local office, locally based management and a banking relationship with a Kenyan institution, and they reach offshore providers that target Kenyan users. On 4 December 2026 the Treasury hosted Circle CEO Jeremy Allaire and stated the government's aims in its own words: attract investment, enable more efficient cross-border payments, lower transaction costs, and a secure, predictable and competitive regulatory environment that protects consumers and safeguards financial stability. No licensing decision, fee schedule or applicant is asserted here.",
    "Nairobi, Kenya",
    -1.2893,
    36.8247,
    [
        {"name": "John Mbadi Ng'ongo", "slug": "john-mbadi", "href": "/person/john-mbadi", "relation": "Cabinet Secretary", "type": "person"},
        {"name": "Nairobi International Financial Centre Authority", "slug": "nifca", "href": "/company/nifca", "relation": "State corporation under the Treasury", "type": "org"},
        {"name": "Circle Internet Group", "slug": "circle", "href": "/company/circle", "relation": "Hosted Circle's delegation, 4 December 2026", "type": "org"},
        {"name": "Kenya National Treasury x Circle — virtual assets meeting", "slug": "kenya-treasury-circle-usdc-2026", "href": "/radar/kenya-treasury-circle-usdc-2026", "relation": "Meeting host", "type": "event"}
    ],
    [SRC_TREASURY_X, SRC_MBADI_TREASURY, SRC_VASP_REGS, SRC_VASP_PWC],
    extra={
        "locations": [
            {"label": "Treasury Building", "city": "Nairobi", "country": "Kenya", "type": "Ministry HQ", "lat": -1.2893038, "lng": 36.8247008, "desc": "Harambee Avenue, Nairobi CBD. OpenStreetMap way 106296560 — building precision."}
        ],
        "links": [
            {"label": "The National Treasury — official site", "href": "https://www.treasury.go.ke"},
            {"label": "CS profile", "href": SRC_MBADI_TREASURY},
            {"label": "VASP Regulations 2026 — legal analysis", "href": SRC_VASP_REGS}
        ],
        "alphaWatchlist": [
            {"h": "2027", "text": "The first licence grants under the VASP Regulations 2026, and whether the local-presence and capital thresholds are applied as written to offshore stablecoin issuers."}
        ],
    },
)

ENTITIES["nifca"] = org(
    "nifca",
    "Nairobi International Financial Centre Authority (NIFCA)",
    "NIFCA — Kenya's state corporation positioning Nairobi as an international financial centre and African capital-formation gateway",
    "The Nairobi International Financial Centre Authority is a state corporation under the National Treasury, established under the Nairobi International Financial Centre Act, mandated to make Nairobi the jurisdiction where capital is structured for Africa — fund domiciliation, private capital, regional headquarters, financial innovation and internationally competitive financial services. It runs a certification regime for financial-services firms rather than a licensing regime: firms are certified into the NIFC framework, and NIFCA has signed cooperation agreements with the Qatar Financial Centre, the Astana International Financial Centre and Casablanca Finance City to link domiciliation routes. Its CEO Daniel Mainda was appointed as the first substantive chief executive in December 2024 and was named in the Treasury's own account of the 4 December 2026 Circle meeting, which explicitly pairs the Treasury and NIFCA as the two institutions carrying the government's regulatory-environment pitch. The centre's public framing is 'Africa's Capital of Capital' and a gateway to a continental market; no AUM or investment figure is asserted here.",
    "Nairobi, Kenya",
    -1.2893,
    36.8247,
    [
        {"name": "Daniel Mainda", "slug": "daniel-mainda", "href": "/person/daniel-mainda", "relation": "Chief Executive Officer", "type": "person"},
        {"name": "The National Treasury and Economic Planning (Kenya)", "slug": "national-treasury-kenya", "href": "/company/national-treasury-kenya", "relation": "Parent ministry", "type": "org"},
        {"name": "Kenya National Treasury x Circle — virtual assets meeting", "slug": "kenya-treasury-circle-usdc-2026", "href": "/radar/kenya-treasury-circle-usdc-2026", "relation": "Named in the Treasury's account of the meeting", "type": "event"}
    ],
    [SRC_NIFCA_TEAM, SRC_NIFCA_PR, SRC_TREASURY_X],
    extra={
        "links": [
            {"label": "NIFC — official site", "href": "https://nifca.go.ke"},
            {"label": "NIFC — our team", "href": SRC_NIFCA_TEAM},
            {"label": "NIFC — press releases", "href": SRC_NIFCA_PR}
        ],
        "alphaWatchlist": [
            {"h": "2027", "text": "Whether NIFC certification becomes the practical Kenyan-presence vehicle for tokenisation or stablecoin entities that the VASP Regulations require to hold a local office and local management."}
        ],
    },
)

ENTITIES["nairobi-securities-exchange"] = org(
    "nairobi-securities-exchange",
    "Nairobi Securities Exchange (NSE)",
    "NSE — Kenya's principal securities exchange; USDC and Arc exploration MOU with Circle, 3 December 2026",
    "The Nairobi Securities Exchange PLC is Kenya's principal securities exchange, operating under the regulatory oversight of the Capital Markets Authority, a founding member of the African Securities Exchanges Association and the East African Securities Exchanges Association, a full member of the World Federation of Exchanges and a Partner Exchange of the UN Sustainable Stock Exchanges Initiative. On 3 December 2026 it announced a collaboration with Circle Internet Group to explore how USDC and Arc could make cross-border investment flows into and out of Kenya's capital markets more efficient — from funding investments to settlement and the distribution of dividends and other proceeds to eligible international investors, subject to applicable regulatory requirements. CEO Frank Mwiti framed it inside the exchange's 2025-2029 strategy; Circle stated that specific initiatives remain subject to further evaluation, agreement and regulatory requirements, with no product launch or deployment timeline announced. This node carries the memorandum as announced, not a live market product.",
    "Nairobi, Kenya",
    -1.2688893,
    36.806374,
    [
        {"name": "Circle Internet Group", "slug": "circle", "href": "/company/circle", "relation": "MOU to explore USDC and Arc for capital-markets infrastructure, 3 December 2026", "type": "org"},
        {"name": "Jeremy Allaire", "slug": "jeremy-allaire", "href": "/person/jeremy-allaire", "relation": "Circle CEO, signatory side of the MOU", "type": "person"}
    ],
    [SRC_CIRCLE_NSE, SRC_NSE, "https://techtrendske.co.ke/2026/12/03/nse-and-circle-explore-using-usdc-for-kenyas-capital-markets"],
    extra={
        "locations": [
            {"label": "NSE — Exchange Square", "city": "Nairobi", "country": "Kenya", "type": "Exchange", "lat": -1.2688893, "lng": 36.806374, "desc": "OpenStreetMap node 5339443902 tagged 'Nairobi securities Exchange PLC'. Node-level pin; Trading floor location not re-verified street-side."}
        ],
        "links": [
            {"label": "NSE — official site", "href": SRC_NSE},
            {"label": "Circle — NSE collaboration release", "href": SRC_CIRCLE_NSE}
        ],
        "alphaWatchlist": [
            {"h": "2027", "text": "Whether the NSE MOU produces a sandbox, a settlement pilot or a dividend-distribution proof of concept — the exchange's own strategy document puts technology transformation at the centre of its 2025-2029 plan."}
        ],
    },
)

ENTITIES["virtual-assets-chamber"] = org(
    "virtual-assets-chamber",
    "Virtual Assets Chamber of Commerce (Kenya)",
    "VAC — Kenya's virtual-assets industry body; founding director Allan Kakai at the Treasury meeting, 4 December 2026",
    "The Virtual Assets Chamber of Commerce is the Kenyan industry association for virtual-asset businesses, formed around the drafting and passage of the Virtual Asset Service Providers legislation and publicly arguing for a licensing framework that pulls institutional players into the market rather than pushing activity offshore. Its founding directors — Allan Kakai, Bill Okello and Gilbert Ogolla — have appeared in Chamber delegations received at Kenya's Ministry of Information, Communications and the Digital Economy and alongside Binance's Africa legal lead at press conferences on the VASP Bill. The Chamber's public position is that clear rules build confidence, that the tax architecture (taxable asset, taxable event, taxpayer) needs to be unambiguous for exchanges to comply, and that licensing expands access to banking and to institutional counterparties. Its founding director Allan Kakai was named in the National Treasury's own post as present at the 4 December 2026 meeting with Circle. Industry body, not a regulator: nothing on this node should be read as a government position.",
    "Nairobi, Kenya",
    -1.2893,
    36.8247,
    [
        {"name": "Allan Kakai", "slug": "allan-kakai", "href": "/person/allan-kakai", "relation": "Founding Director", "type": "person"},
        {"name": "Kenya National Treasury x Circle — virtual assets meeting", "slug": "kenya-treasury-circle-usdc-2026", "href": "/radar/kenya-treasury-circle-usdc-2026", "relation": "Industry body represented at the meeting", "type": "event"}
    ],
    [SRC_VAC, SRC_VAC_MOICT, SRC_TREASURY_X],
    extra={
        "links": [
            {"label": "Virtual Assets Chamber — official site", "href": SRC_VAC},
            {"label": "Ministry of ICT — Chamber delegation", "href": SRC_VAC_MOICT}
        ],
    },
)

# ---------------------------------------------------------------- event
EVENT = {
    "type": "event",
    "slug": "kenya-treasury-circle-usdc-2026",
    "name": "Kenya National Treasury x Circle — virtual assets, USDC and the VASP framework",
    "title": "Kenya National Treasury x Circle, 4 December 2026 — CS John Mbadi with Jeremy Allaire on the VASP Act, USDC and digital finance",
    "sub": "Friday 4 December 2026 · The National Treasury, Nairobi · Cabinet Secretary John Mbadi receives Circle CEO Jeremy Allaire, with NIFCA, the Special Envoy on Technology and the Virtual Assets Chamber in the room · KES local-first, x402 · Kwa Kiswahili: Waziri John Mbadi na Jeremy Allaire wa Circle walikutana Nairobi tarehe 4 Desemba 2026 kujadili VASP Act 2025, Kanuni za 2026 na fursa za USDC katika masoko ya mitaji.",
    "desc": "A working meeting at Kenya's National Treasury on 4 December 2026, reported by the Treasury itself: Cabinet Secretary John Mbadi held discussions with Jeremy Allaire, co-founder and CEO of Circle, on Kenya's evolving virtual-assets regulatory framework and opportunities in digital finance, with Saeeda Jaffar (Circle MD, Middle East & Africa), Nima Elmi (Circle VP, Strategy & Policy), Daniel Mainda (CEO, NIFCA), Ambassador Philip Thigo (Special Envoy on Technology) and Allan Kakai (Director, Virtual Assets Chamber) also present. The Treasury's stated framing: after enactment of the Virtual Asset Service Providers Act, Kenya is positioning itself to attract investment, enable more efficient cross-border payments and lower transaction costs, and through the Treasury and NIFCA is committing to a secure, predictable and competitive regulatory environment that supports innovation, protects consumers and safeguards financial stability. The statutory detail behind that sentence: the VASP Act, 2025 creates mandatory licensing with a dual supervisor — CBK for payment, custody, fiat conversion and stablecoin issuance; CMA for exchanges, brokerage, tokenisation and investment products — and the VASP Regulations, 2026 were gazetted on 22 July 2026 as Legal Notice No. 134, with CBK/CMA operationalisation notice on 13 November 2026 and a requirement for a real Kenyan presence (local office, local management, Kenyan bank relationship). The meeting sat inside a wider Circle week in Africa: an MOU with Luno covering South Africa, Nigeria and Kenya on 1 December, and an MOU with the Nairobi Securities Exchange on 3 December to explore USDC and Arc for cross-border investment flows, settlement and dividend distribution. NO OUTCOME IS CLAIMED: the Treasury announced no licence, no timeline and no programme; Circle's own releases state that specific initiatives remain subject to further evaluation, agreement and regulatory requirements. BILINGUAL RECORD: a Kiswahili summary follows, because this is a Kenyan policy event and Swahili is a working language of the audience it affects. KWA KISWAHILI: Tarehe 4 Desemba 2026, Waziri wa Hazina John Mbadi alikutana na Mkurugenzi Mtendaji wa Circle, Jeremy Allaire, katika ofisi za Hazina jijini Nairobi, kujadili mfumo wa sheria wa mali pepe (VASP Act 2025 na Kanuni za 2026) na fursa za fedha za kidijitali. Walikuwepo pia Saeeda Jaffar na Nima Elmi wa Circle, Daniel Mainda wa NIFCA, Balozi Philip Thigo (Mjumbe Maalum wa Teknolojia) na Allan Kakai wa Baraza la Mali Pepe. Serikali ilisema lengo ni kuvutia uwekezaji, kupunguza gharama za malipo ya kimataifa na kulinda watumiaji. Hakuna leseni wala mpango mpya uliotangazwa. Public OSINT only; not investment advice; publish_x=false pending human review.",
    "descSw": "Tarehe 4 Desemba 2026: Waziri wa Hazina ya Kitaifa, Mhe. John Mbadi, alikutana na mwanzilishi na Mkurugenzi Mtendaji wa Circle, Jeremy Allaire, jijini Nairobi kujadili mfumo wa Kenya wa rasilimali pepe (Virtual Asset Service Providers Act, 2025) na fursa za fedha kidijitali. Walihudhuria pia Saeeda Jaffar na Nima Elmi wa Circle, Daniel Mainda (Mkurugenzi Mtendaji wa NIFCA), Balozi Philip Thigo (Mwakilishi Maalum wa Teknolojia wa Rais) na Allan Kakai (Virtual Assets Chamber). Chanzo: chapisho rasmi la Hazina, @KeTreasury, 4 Desemba 2026.",
    "city": "Nairobi",
    "country": "Kenya",
    "iso2": "KE",
    "tz": "Africa/Nairobi",
    "date": "Friday 4 December 2026 (Africa/Nairobi, GMT+3) — held",
    "startDate": "2026-12-04T00:00:00+03:00",
    "venue": "The National Treasury, Treasury Building, Harambee Avenue, Nairobi, Kenya",
    "venue_disclosed": False,
    "lat": -1.2893038,
    "lng": 36.8247008,
    "pin_type": "org_hq",
    "precision": "org_hq",
    "pinSource": "OpenStreetMap way 106296560, 'Treasury Building', Harambee Avenue, Nairobi CBD — -1.2893038 / 36.8247008 (Nominatim, read 2026-12-05). No AI or diffusion geography.",
    "pinNote": "The Treasury's post does not state a venue. This pin is the National Treasury headquarters, i.e. where the host institution sits — not a confirmed meeting room. Read it as an institutional pin, not a venue claim.",
    "organizer": "The National Treasury and Economic Planning, Republic of Kenya",
    "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
    "theme": "Virtual-assets regulation, stablecoin rails, cross-border payments and Nairobi as a capital-formation gateway",
    "host": "Hon. FCPA John Mbadi Ng'ongo, Cabinet Secretary, The National Treasury and Economic Planning",
    "dateConfidence": "high",
    "confidence": "HIGH on the meeting, the participants and the Treasury's stated framing (the Treasury's own post); HIGH on the statutory sequence (VASP Act 2025, Regulations gazetted 22 July 2026, CBK/CMA notice 13 November 2026)",
    "status": "HELD 4 December 2026. Records the meeting and the memoranda around it; asserts no licence, programme or timeline. Draft; publish_x=false pending human review.",
    "currencies": KES_CCY,
    "languages": LANGS,
    "publish_x": False,
    "relations": [
        {"name": "John Mbadi Ng'ongo", "slug": "john-mbadi", "href": "/person/john-mbadi", "relation": "Host — Cabinet Secretary, National Treasury", "type": "person"},
        {"name": "Jeremy Allaire", "slug": "jeremy-allaire", "href": "/person/jeremy-allaire", "relation": "Circle CEO, led the Circle delegation", "type": "person"},
        {"name": "Saeeda Jaffar", "slug": "saeeda-jaffar", "href": "/person/saeeda-jaffar", "relation": "Present — Circle MD, Middle East & Africa", "type": "person"},
        {"name": "Nima Elmi", "slug": "nima-elmi", "href": "/person/nima-elmi", "relation": "Present — Circle VP, Strategy & Policy", "type": "person"},
        {"name": "Daniel Mainda", "slug": "daniel-mainda", "href": "/person/daniel-mainda", "relation": "Present — CEO, NIFCA", "type": "person"},
        {"name": "Philip Thigo", "slug": "philip-thigo", "href": "/person/philip-thigo", "relation": "Present — Special Envoy on Technology", "type": "person"},
        {"name": "Allan Kakai", "slug": "allan-kakai", "href": "/person/allan-kakai", "relation": "Present — Director, Virtual Assets Chamber", "type": "person"},
        {"name": "Circle Internet Group", "slug": "circle", "href": "/company/circle", "relation": "Delegation", "type": "org"},
        {"name": "The National Treasury and Economic Planning (Kenya)", "slug": "national-treasury-kenya", "href": "/company/national-treasury-kenya", "relation": "Host institution", "type": "org"},
        {"name": "Nairobi International Financial Centre Authority", "slug": "nifca", "href": "/company/nifca", "relation": "Named in the Treasury's account", "type": "org"},
        {"name": "Virtual Assets Chamber of Commerce", "slug": "virtual-assets-chamber", "href": "/company/virtual-assets-chamber", "relation": "Industry body represented", "type": "org"}
    ],
    "photos": [],
    "photoQaa": "NONE SHIPPED. The Treasury post carries three official photographs of the meeting; they are cited as sources, not re-hosted — organiser rights and the absence of a per-person caption check mean no frame is used as a hero. No AI imagery, no stock substitute.",
    "links": [
        {"label": "X — @KeTreasury post (source)", "href": SRC_TREASURY_X},
        {"label": "X — @jerallaire follow-up", "href": SRC_ALLAIRE_X},
        {"label": "Circle — NSE collaboration", "href": SRC_CIRCLE_NSE},
        {"label": "Circle — Luno MOU", "href": SRC_CIRCLE_LUNO}
    ],
    "sources": [SRC_TREASURY_X, SRC_ALLAIRE_X, SRC_CIRCLE_NSE, SRC_CIRCLE_LUNO, SRC_VASP_REGS, SRC_VASP_PWC],
    "attribution": ATTRIB,
    "suppressAutoLinks": True,
    "crossSiteLinks": True,
    "alphaWatchlist": [
        {"h": "2027", "text": "First licence grants under the VASP Regulations 2026 — and whether an offshore stablecoin issuer is licensed, refused, or served from a regulated affiliate outside Kenya."},
        {"h": "2027", "text": "Whether the NSE-Circle MOU produces a settlement or dividend-distribution pilot, which would be the first concrete Kenyan capital-markets use of USDC."},
        {"h": "2026-27", "text": "How the Treasury resolves the digital-asset tax line that industry says is ambiguous (taxable asset vs taxable event vs taxpayer)."}
    ],
}


def main() -> int:
    dry = "--dry-run" in sys.argv[1:]
    js_path = WORKER
    js = io.open(js_path, encoding="utf-8").read()

    if BEGIN in js and END in js:
        own = js.split(BEGIN, 1)[1].split(END, 1)[0]
        outside = js.replace(BEGIN + own + END, "")
    else:
        own = ""
        outside = js

    blocked = []
    for slug in list(ENTITIES) + [EVENT["slug"]]:
        if re.search(r'["\']%s["\']\s*:\s*\{' % re.escape(slug), outside):
            blocked.append(slug)
    if blocked:
        print("REFUSING — already declared outside this pack:", ", ".join(blocked))
        return 1

    ents = {k: v for k, v in ENTITIES.items()}
    pins = {k: 1 for k, v in ENTITIES.items() if v.get("type") == "person"}

    block = "\n".join([
        BEGIN,
        "Object.assign(RADAR_ENTITIES, " + json.dumps(ents, ensure_ascii=True) + ");",
        "Object.assign(CORE_EVENTS, " + json.dumps({EVENT["slug"]: EVENT}, ensure_ascii=True) + ");",
        "Object.assign(UM_DFM_PIN_ALLOW, " + json.dumps(pins, ensure_ascii=True) + ");",
        END,
    ])

    if own:
        new_js = js.replace(BEGIN + own + END, block)
    else:
        new_js = js.rstrip("\n") + "\n\n" + block + "\n"

    data_dir = ROOT / "src" / "data"
    (data_dir / "kenya-virtual-assets-2026.nodes.json").write_text(
        json.dumps(ents, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (data_dir / "kenya-virtual-assets-2026.event.json").write_text(
        json.dumps({EVENT["slug"]: EVENT}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    if dry:
        print("DRY RUN — would write %d entities + 1 event; block %d bytes" % (len(ents), len(block)))
        print("slugs:", ", ".join(list(ents) + [EVENT["slug"]]))
        return 0

    io.open(js_path, "w", encoding="utf-8").write(new_js)
    print("patched %s — %d entities, 1 event, %d person pins" % (js_path.name, len(ents), len(pins)))
    print("data: src/data/kenya-virtual-assets-2026.nodes.json / .event.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
