# SEC Form D: new operating-company filings from EDGAR

A worked example for the SEC Form D starter templates in this repository. It reads the latest
Form D and Form D/A filings from SEC EDGAR, separates operating companies from pooled investment
funds, keeps only new Form D notices from operating companies, and sorts them by the amount sold.
The result is a short list of companies that recently reported a private securities offering.

**Snapshot:** 2026-12-28T03:54:56+00:00 (UTC). Filing dates in the feed: 2026-12-22, 2026-12-23.
The feed is the SEC "latest filings" list, so it covers the most recent filing day available, not a fixed number of days.

## Why this is not an Actor run

The filings were read from the official SEC EDGAR "latest filings" Atom feeds and from each filing's
`primary_doc.xml`. No Apify token and no paid Actor run were used. The
[SEC Form D Startup Funding Monitor](https://apify.com/hakuitachi/sec-form-d-funding-monitor) Actor returns
the same issuer-level fields through the templates in this repository and can be scheduled. Actor runs are pay-per-event.

## Steps

1. Read the latest Form D feed and the latest Form D/A feed.
2. Open each filing's `primary_doc.xml`.
3. Mark a filing as a pooled fund when its industry group is "Pooled Investment Fund".
4. Keep operating-company filings whose form type is `D`. A `D/A` is an amendment to an earlier notice, not a new offering.
5. Sort by `totalAmountSold`, largest first.

| Step | Filings |
| --- | --- |
| Form D and Form D/A filings in the two feeds, unique accession numbers | 138 |
| Parsed from `primary_doc.xml` | 138 |
| Pooled investment funds, set aside | 88 |
| Operating companies | 50 |
| Operating-company amendments (D/A), set aside | 27 |
| New operating-company Form D filings | 23 |

Of the 23 new operating-company filings, 8 list the industry group "Other Technology".

## New operating-company Form D filings

Amounts are in USD as reported by the issuer. "Sold" is the amount sold so far in the offering, which can
cover sales made before the filing date. A blank first-sale date means the issuer did not report one.
Issuer names are legal entities. Related-person names, street addresses and phone numbers in the filing are not copied.

| Accession | Issuer | Industry group | City, state | Offering amount | Sold | Investors | First sale |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [0002171694-26-000001](https://www.sec.gov/Archives/edgar/data/2171694/000217169426000001/0002171694-26-000001-index.html) | EVPWR Bplus LLC | Other | SCOTTSDALE, AZ | 6,930,000 | 6,930,000 | 31 | 2026-01-31 |
| [0002171369-26-000001](https://www.sec.gov/Archives/edgar/data/2171369/000217136926000001/0002171369-26-000001-index.html) | NZE, LLC | Manufacturing | SCOTTSDALE, AZ | 3,000,000 | 2,800,000 | 17 | 2025-07-17 |
| [0002170408-26-000001](https://www.sec.gov/Archives/edgar/data/2170408/000217040826000001/0002170408-26-000001-index.html) | NP Northland Investors LLC | Residential | BLOOMFIELD HILLS, MI | not disclosed | 2,181,525 | 71 | 2026-10-27 |
| [0002057250-26-000003](https://www.sec.gov/Archives/edgar/data/2057250/000205725026000003/0002057250-26-000003-index.html) | Cowrie Pro, Inc. | Other Technology | CHEYENNE, WY | 2,000,000 | 2,000,000 | 1 | 2025-12-19 |
| [0002171684-26-000007](https://www.sec.gov/Archives/edgar/data/2171684/000217168426000007/0002171684-26-000007-index.html) | BindNow PF Holdco LLC | Other Banking and Financial Services | West Palm Beach, FL | not disclosed | 1,550,000 | 4 | 2026-12-04 |
| [0002171696-26-000001](https://www.sec.gov/Archives/edgar/data/2171696/000217169626000001/0002171696-26-000001-index.html) | Banner Etiwan Investor, LLC | Residential | CHARLOTTE, NC | 1,375,000 | 1,375,000 | 5 | 2026-12-08 |
| [0002171066-26-000001](https://www.sec.gov/Archives/edgar/data/2171066/000217106626000001/0002171066-26-000001-index.html) | Northpark Indsutrial, LLC | Commercial | COLORADO SPRINGS, CO | 1,355,000 | 1,355,000 | 13 | 2026-12-21 |
| [0001792516-26-000004](https://www.sec.gov/Archives/edgar/data/1792516/000179251626000004/0001792516-26-000004-index.html) | Recess Digital, Inc. | Other Technology | LOS ANGELES, CA | 1,500,000 | 718,815 | 20 | 2025-12-17 |
| [0002170451-26-000001](https://www.sec.gov/Archives/edgar/data/2170451/000217045126000001/0002170451-26-000001-index.html) | Cuanto AI Inc | Other Technology | WILMINGTON, DE | 600,000 | 600,000 | 1 | 2026-11-24 |
| [0002171751-26-000001](https://www.sec.gov/Archives/edgar/data/2171751/000217175126000001/0002171751-26-000001-index.html) | Imagen Wilmot Support Services, LLC | Other Health Care | SCOTTSDALE, AZ | 593,771 | 593,771 | 1 | 2026-12-18 |
| [0002168988-26-000001](https://www.sec.gov/Archives/edgar/data/2168988/000216898826000001/0002168988-26-000001-index.html) | Yong Partners Fund I, LLC | Investing | ROWLAND HEIGHTS, CA | not disclosed | 499,500 | 4 | 2026-12-09 |
| [0002171993-26-000001](https://www.sec.gov/Archives/edgar/data/2171993/000217199326000001/0002171993-26-000001-index.html) | Go Vitalize Inc. | Other Health Care | New York, NY | 1,500,000 | 300,000 | 3 | 2026-12-08 |
| [0002170934-26-000001](https://www.sec.gov/Archives/edgar/data/2170934/000217093426000001/0002170934-26-000001-index.html) | Key Ortho, Inc. | Other Technology | CHELSEA, NY | 300,000 | 300,000 | 2 | 2026-12-10 |
| [0000914062-26-000063](https://www.sec.gov/Archives/edgar/data/2171076/000091406226000063/0000914062-26-000063-index.html) | 1881 Primary Bridge, LLC | Other | ATLANTA, GA | 850,000 | 228,638 | 6 | 2026-12-10 |
| [0002171424-26-000001](https://www.sec.gov/Archives/edgar/data/2171424/000217142426000001/0002171424-26-000001-index.html) | Seniors Housing Debt Fund DI BC REIT LLC | REITS and Finance | Toledo, OH | 500,000 | 216,000 | 54 | 2026-12-18 |
| [0002057524-26-000004](https://www.sec.gov/Archives/edgar/data/2057524/000205752426000004/0002057524-26-000004-index.html) | CleanHaus, Inc. | Other Technology | PORTLAND, OR | 350,000 | 200,000 | 3 | 2026-12-17 |
| [0001932687-26-000007](https://www.sec.gov/Archives/edgar/data/1932687/000193268726000007/0001932687-26-000007-index.html) | Tribexa Inc. | Other Technology | LEWES, DE | 2,000,000 | 200,000 | 2 | 2026-12-10 |
| [0002170185-26-000001](https://www.sec.gov/Archives/edgar/data/2170185/000217018526000001/0002170185-26-000001-index.html) | VectLoad Inc. | Other | Jersey City, NJ | 400,000 | 200,000 | 1 | 2026-12-18 |
| [0002172039-26-000001](https://www.sec.gov/Archives/edgar/data/2172039/000217203926000001/0002172039-26-000001-index.html) | Henosis Technologies LLC | Other Technology | GRAND PRAIRIE, TX | 500,000 | 175,000 | 3 | 2026-12-08 |
| [0002169115-26-000001](https://www.sec.gov/Archives/edgar/data/2169115/000216911526000001/0002169115-26-000001-index.html) | BBs Broome Street LLC | Other | DEMAREST, NJ | 750,000 | 137,500 | 7 | 2026-08-05 |
| [0000914062-26-000064](https://www.sec.gov/Archives/edgar/data/2170210/000091406226000064/0000914062-26-000064-index.html) | OC Xcimer B Partners, LLC | Other | ALPHARETTA, GA | 4,000,000 | 100,000 | 2 | 2026-11-24 |
| [0002171946-26-000001](https://www.sec.gov/Archives/edgar/data/2171946/000217194626000001/0002171946-26-000001-index.html) | Wise Sovereign Technologies LLC | Other Technology | LONGVIEW, TX | 200,000 | 80,000 | 8 | 2026-12-04 |
| [0002168416-26-000001](https://www.sec.gov/Archives/edgar/data/2168416/000216841626000001/0002168416-26-000001-index.html) | RCK Equity I, LLC | Residential | LINCOLN, NE | 20,000,000 | 0 | 0 |  |

Industry groups are the issuer's own selection. Some issuers outside the pooled-fund group are still
investment vehicles, for example real-estate LLCs or entities with "Fund" or "Investor" in the name.
Check the filing before treating a row as an operating startup.

## Reproduce

```bash
python3 examples/sec-form-d-operating-companies/formd_recent.py
```

Python 3 standard library only. The script declares a User-Agent, as SEC asks automated clients to do,
and stays well under the SEC request rate limit. It writes `formd_filings.json` with all parsed filings.
The feed changes as new filings arrive, so a later run returns a different set.

## Use the starter templates instead

The Python starter uses this input, which already leaves out pooled funds and includes amendments:

```json
{
  "mode": "search",
  "excludeFunds": true,
  "includeAmendments": true,
  "maxResults": 50
}
```

```bash
cd python
export APIFY_TOKEN=...
python3 run_actor.py sec-form-d-funding-monitor --input examples/sec-form-d-funding-monitor.json --output items.json
```

Set `includeAmendments` to `false` if you only want new Form D notices. The same input works in the
[n8n](../n8n/sec-form-d-funding-monitor.json) and [Make](../make/sec-form-d-funding-monitor.json) templates.

## Daily brief without running a script

If a sales, recruiting or investment team would rather receive these filings by email,
[FormD Pulse](https://formd-pulse-daily.vercel.app/?utm_source=github&utm_campaign=apify-b2b-mcp-n8n-starters-formd-example)
sends a workday brief at 7:30 AM ET from official SEC EDGAR data, with operating companies separated from
pooled funds. It offers a 7-day free trial with no credit card required. Paid plans are listed on that page.
FormD Pulse is published by Draft & Ledger, the same publisher as this repository's maintainer.

Related guides:

- [Form D vs Form D/A, operating companies vs funds](https://formd-pulse-daily.vercel.app/guides/form-d-vs-form-d-a-operating-companies-vs-funds/)
- [Tracking SEC Form D filings without PitchBook](https://formd-pulse-daily.vercel.app/guides/track-sec-form-d-without-pitchbook/)
