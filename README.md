![Apify B2B MCP & n8n Starters](assets/starter-kit-banner.png)

# Apify B2B Starter Templates: n8n, Make, MCP, Python and Node.js

Ready-to-use templates for pay-per-event Apify Actors that turn official public records into structured JSON: EU and UK public tenders, SEC Form D funding filings, French BODACC company events, academic papers from OpenAlex, PubMed and arXiv, and US federal contracts.

Each template calls the Actor through the Apify API with your own Apify API token. No other API key is needed.

## Quick start

| Actor | What you get | Pay-per-event prices (USD) |
| --- | --- | --- |
| [EU TED Tender Alerts & Deadline Change Monitor](https://apify.com/hakuitachi/eu-ted-tender-change-monitor) | EU public tenders on TED by keyword, CPV code and buyer country, plus deadline, value, corrigendum and award changes. | Actor start 0.005; tender notice 0.004; change event 0.010 |
| UK Tender & Contract Award Alerts: Find a Tender + Contracts Finder *(unlisted)* | New and changed UK tenders and contract awards from both UK feeds, deduplicated by OCID. | Actor start 0.005; tender notice 0.005; change event 0.010 |
| [SEC Form D Startup Funding Leads & New Raise Monitor](https://apify.com/hakuitachi/sec-form-d-funding-monitor) | Company-level funding events from SEC Form D and Form D/A filings, filterable by industry, state and amount sold. | Actor start 0.005; Form D filing 0.005; Form D/A amendment 0.008 |
| French Company Insolvency & BODACC Legal Events Monitor *(unlisted)* | BODACC creations, changes, insolvencies, liquidations and accounts filings for legal entities, with optional company profiles. | Actor start 0.005; company event 0.005; insolvency event 0.008; company enrichment 0.008 |
| [Academic Paper Search MCP: OpenAlex, PubMed & arXiv](https://apify.com/hakuitachi/academic-literature-mcp) | One deduplicated paper list with DOI, citation counts and open-access links. | Actor start 0.00005; tool call 0.015; literature report 0.05 (no result, no charge) |
| [US Federal Contracts & SAM.gov Opportunities Monitor](https://apify.com/hakuitachi/us-federal-contracts-monitor) | Awarded US federal contracts from USAspending.gov with no key, and active SAM.gov opportunities when you supply your own free SAM.gov key. | Actor start 0.0005; contract record 0.002; change event 0.005; award detail enrichment 0.003 (no results, no charge) |

Related Actor: [USPTO Patent Grants, Applications & Trademark Status Monitor](https://apify.com/hakuitachi/uspto-patent-trademark-monitor?utm_source=github&utm_medium=referral&utm_campaign=apify-b2b-mcp-n8n-starters) — monitor weekly USPTO patent grants by technology classification, patent owner or keyword without an API key. Examples: [uspto-patent-monitor-examples](https://github.com/hakuitachi/uspto-patent-monitor-examples).

More developer and research tools: [LabBench Index](https://labbench-index.vercel.app). All Actors by this developer: [apify.com/hakuitachi](https://apify.com/hakuitachi).

## Runnable example repositories

- [USPTO patent monitor examples](https://github.com/hakuitachi/uspto-patent-monitor-examples) — Python, Node.js and curl for newly granted USPTO patents.
- [US federal contracts monitor examples](https://github.com/hakuitachi/us-federal-contracts-monitor-examples) — Python, Node.js and curl for US federal contract awards.
- [EU TED tender monitor examples](https://github.com/hakuitachi/eu-ted-tender-monitor-examples) — Python, Node.js and curl for EU public tenders.

### Get an Apify API token

1. Sign in to Apify Console and open **Settings > API & Integrations**.
2. Copy your API token and keep it in an environment variable. Do not commit it.

```bash
cp .env.example .env
# edit .env and set APIFY_TOKEN, then load it into your shell:
export APIFY_TOKEN=...
```

Every run is billed to the Apify account that owns the token, at the pay-per-event prices above.

## Default inputs

Each template ships with the example input below. Edit the JSON to change filters.

| Actor | Default input | What it returns |
| --- | --- | --- |
| `eu-ted-tender-change-monitor` | [`python/examples/eu-ted-tender-change-monitor.json`](python/examples/eu-ted-tender-change-monitor.json) | EU software contract notices (CPV 72000000) published in the last 7 days by buyers in Germany, France and the Netherlands. |
| `uk-tenders-change-monitor` | [`python/examples/uk-tenders-change-monitor.json`](python/examples/uk-tenders-change-monitor.json) | Newest UK software tender and award notices from Find a Tender Service and Contracts Finder. |
| `sec-form-d-funding-monitor` | [`python/examples/sec-form-d-funding-monitor.json`](python/examples/sec-form-d-funding-monitor.json) | Recent SEC Form D and Form D/A funding events, leaving out pooled investment funds. |
| `france-company-events-monitor` | [`python/examples/france-company-events-monitor.json`](python/examples/france-company-events-monitor.json) | Recent BODACC legal events for legal entities in Paris (department 75), with company profiles and public financials. |
| `academic-literature-mcp` | [`python/examples/academic-literature-mcp.json`](python/examples/academic-literature-mcp.json) | CRISPR gene editing papers from OpenAlex, PubMed and arXiv, merged into one list. |

EU TED example:

```json
{
  "keywords": ["software"],
  "cpvCodes": ["72000000"],
  "countries": ["DEU", "FRA", "NLD"],
  "noticeTypes": ["contract notice"],
  "publishedSinceDays": 7,
  "maxItems": 50,
  "trackChanges": false
}
```

## n8n

Files: [`n8n/`](n8n/), one workflow per Actor.

1. In n8n, open **Workflows > Import from File** and choose a file such as `n8n/eu-ted-tender-change-monitor.json`.
2. Make `APIFY_TOKEN` available to the n8n process, for example in the environment of the n8n container or service, then restart n8n.
3. Click **Execute workflow** to run it once from the **Manual Trigger**. The **Daily Schedule** trigger runs it every day at 07:00 in the workflow time zone once you activate the workflow.
4. The **HTTP Request** node sends `POST https://api.apify.com/v2/acts/hakuitachi~<actor>/run-sync-get-dataset-items` with the header `Authorization: Bearer {{ $env.APIFY_TOKEN }}`. The response is the list of dataset items, one n8n item per record.

The imported workflow is inactive. Notes:

- If n8n blocks access to environment variables from expressions, allow it in the n8n configuration, or replace the header value with your token stored in an n8n credential.
- The synchronous endpoint waits up to 300 seconds for the run to finish. The node timeout is set to 300 seconds.

## Make

Guide: [`make/README.md`](make/README.md). Payload files: [`make/`](make/), one per Actor.

Each file contains the input body for the Apify app module **Run an Actor**, and the same body plus URL and headers for the **HTTP** module **Make a request**.

## Cursor and Claude Desktop (MCP)

Guide: [`mcp/README.md`](mcp/README.md).

- Claude Desktop: [`mcp/claude-desktop-mcp.json`](mcp/claude-desktop-mcp.json)
- Cursor: [`mcp/cursor-mcp.json`](mcp/cursor-mcp.json)

Both point to Apify's hosted MCP server at `https://mcp.apify.com`, limited to these five Actors. Each Actor becomes one tool named `hakuitachi--<actor>`.

## Python

```bash
cd python
python3 -m pip install -r requirements.txt
export APIFY_TOKEN=...
python3 run_actor.py --list
python3 run_actor.py eu-ted-tender-change-monitor
python3 run_actor.py sec-form-d-funding-monitor --input examples/sec-form-d-funding-monitor.json --output items.json
python3 run_actor.py academic-literature-mcp --dry-run   # show the request without calling Apify
```

## Node.js

Requires Node.js 18 or newer. No npm install is needed.

```bash
cd node
export APIFY_TOKEN=...
node run-actor.mjs --list
node run-actor.mjs uk-tenders-change-monitor
node run-actor.mjs france-company-events-monitor --output items.json
node run-actor.mjs academic-literature-mcp --dry-run
```

## Output fields

| Actor | Main dataset fields |
| --- | --- |
| EU TED | `record_type`, `publication_number`, `title`, `buyer_name`, `buyer_country`, `cpv_codes`, `notice_type`, `publication_date`, `submission_deadline`, `estimated_value`, `currency`, `ted_notice_url`; change records add `change_type`, `previous_submission_deadline`, `previous_estimated_value`, `deadline_extended` |
| UK tenders | `source`, `ocid`, `releaseId`, `releaseDate`, `tags`, `changeType`, `changedFields`, `title`, `buyerName`, `cpvCodes`, `valueAmount`, `currency`, `tenderStatus`, `deadline`, `awardDate`, `suppliers`, `noticeUrl` |
| SEC Form D | `accessionNumber`, `cik`, `issuerName`, `formType`, `isAmendment`, `filingDate`, `industryGroup`, `isPooledFund`, `city`, `state`, `totalOfferingAmount`, `totalAmountSold`, `totalInvestors`, `federalExemptions`, `filingUrl`, `changeType` |
| France BODACC | `eventId`, `eventType`, `publicationDate`, `department`, `court`, `siren`, `companyName`, `legalForm`, `activity`, `city`, `judgment`, `accounts`, `enrichment` |
| Academic papers | `title`, `authors`, `year`, `publication_date`, `doi`, `pmid`, `arxiv_id`, `openalex_id`, `citation_count`, `open_access`, `open_access_pdf_url`, `venue`, `work_type`, `sources_found` |

Full input and output documentation is on each Actor's Store page.

## Cost examples

Calculated from the pay-per-event prices above.

| Actor | Scenario | Calculation | Total (USD) |
| --- | --- | --- | ---: |
| EU TED | Light daily check: 20 notices, change tracking off | 1 x 0.005 + 20 x 0.004 | 0.085 |
| EU TED | 30 days of daily monitoring: 50 notices and 5 change events per day | 30 x (0.005 + 50 x 0.004 + 5 x 0.010) | 7.650 |
| UK tenders | Light daily search: 20 notices | 1 x 0.005 + 20 x 0.005 | 0.105 |
| UK tenders | 30 days of daily monitoring: 10 new or changed notices per day | 30 x (0.005 + 10 x 0.010) | 3.150 |
| SEC Form D | Light daily check: 20 original filings | 1 x 0.005 + 20 x 0.005 | 0.105 |
| SEC Form D | 30 days of daily monitoring: 15 filings and 5 amendments per day | 30 x (0.005 + 15 x 0.005 + 5 x 0.008) | 3.600 |
| France BODACC | Light daily check: 20 events, no enrichment | 1 x 0.005 + 20 x 0.005 | 0.105 |
| France BODACC | Medium enriched batch: 50 events, 10 insolvency or liquidation, all enriched | 0.005 + 50 x 0.005 + 10 x 0.008 + 50 x 0.008 | 0.735 |
| Academic papers | 100 one-shot runs, each with one tool call that returns results | 100 x (0.00005 + 0.015) | 1.505 |
| US federal contracts | 100 awarded-contract records, one run, no enrichment | 0.0005 + 100 x 0.002 | 0.2005 |

You can cap spending per run with the Apify maximum charge limit.

## Worked examples

- [SEC Form D: new operating-company filings from EDGAR](examples/sec-form-d-operating-companies.md): the latest Form D and Form D/A filings, with pooled funds and amendments set aside, sorted by amount sold. Built from official SEC EDGAR feeds without an Actor run.
- [EU software tender shortlist from TED](https://github.com/hakuitachi/gov-finance-agent-skills/blob/main/examples/eu-software-tender-shortlist.md): one week of CPV 722* contract notices cleaned to IT-only notices with open deadlines.
- [Literature-review seed search](https://github.com/hakuitachi/gov-finance-agent-skills/blob/main/examples/literature-review-search.md): one review question searched in PubMed, arXiv and Crossref, deduplicated and screened into a reading list.
- [Literature review matrix from the screened list](https://github.com/hakuitachi/gov-finance-agent-skills/blob/main/examples/literature-review-matrix.md): the 22 screened papers as matrix rows, with a downloadable CSV and blank extraction columns.

## Data sources and limits

- Sources are official public records and open academic APIs: TED, Find a Tender Service, Contracts Finder, SEC EDGAR, BODACC and the French company register, OpenAlex, PubMed and arXiv.
- The tender, funding and company-event Actors leave out personal contact details. The France Actor returns legal entities only.
- Data is provided as published by the source. Check the official notice or filing before acting on it.

## License

[MIT](LICENSE)

## Hosted tender alerts

If a bid team wants a ready-made daily email of EU software and IT tenders instead of running an Actor, [EuroBid Radar](https://eurobid-radar.vercel.app/?utm_source=github&utm_campaign=apify-b2b-mcp-n8n-starters) sends a workday digest with a 7-day free trial.

## Hosted SEC Form D brief

If a sales, recruiting or investment team wants a ready-made daily email of SEC Form D filings instead of running an Actor, [FormD Pulse](https://formd-pulse-daily.vercel.app/?utm_source=github&utm_campaign=apify-b2b-mcp-n8n-starters) sends a workday brief with operating companies separated from pooled funds, and offers a 7-day free trial.

## Literature review spreadsheet

If you want a ready-made spreadsheet for turning a reading list into a literature review, the [Literature Review Matrix & Research Reading Tracker](https://draftledger.store/products/literature-review-matrix?utm_source=github&utm_campaign=apify-b2b-mcp-n8n-starters) ($19, one-time, Excel and Google Sheets) has a reading list, a one-row-per-paper matrix and theme counts. It is published by Draft & Ledger, the same publisher as this repository's maintainer.
