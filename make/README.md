# Make setup guides

Each file in this folder holds the input body for one Actor, ready to paste into Make:

| Actor | Payload file |
| --- | --- |
| [EU TED Tender Alerts & Deadline Change Monitor](https://apify.com/hakuitachi/eu-ted-tender-change-monitor) | [`eu-ted-tender-change-monitor.json`](eu-ted-tender-change-monitor.json) |
| [UK Tender & Contract Award Alerts: Find a Tender + Contracts Finder](https://apify.com/hakuitachi/uk-tenders-change-monitor) | [`uk-tenders-change-monitor.json`](uk-tenders-change-monitor.json) |
| [SEC Form D Startup Funding Leads & New Raise Monitor](https://apify.com/hakuitachi/sec-form-d-funding-monitor) | [`sec-form-d-funding-monitor.json`](sec-form-d-funding-monitor.json) |
| [French Company Insolvency & BODACC Legal Events Monitor](https://apify.com/hakuitachi/france-company-events-monitor) | [`france-company-events-monitor.json`](france-company-events-monitor.json) |
| [Academic Paper Search MCP: OpenAlex, PubMed & arXiv](https://apify.com/hakuitachi/academic-literature-mcp) | [`academic-literature-mcp.json`](academic-literature-mcp.json) |

## Option A: Apify app, "Run an Actor"

1. Add the **Apify** app module **Run an Actor** and connect your Apify account.
2. Set **Actor** to the `actor` value in the payload file, for example `hakuitachi/eu-ted-tender-change-monitor`.
3. Set **Run synchronously** to **Yes**.
4. Paste the `apifyModule.inputBody` object into the input JSON field.
5. Add **Apify > Get dataset items** and map the dataset id from the run output to read the records.

## Option B: HTTP module, "Make a request"

1. Add the **HTTP** module **Make a request**.
2. Set **URL** to `httpModule.url` and **Method** to `POST`.
3. Add the headers `Authorization: Bearer <YOUR_APIFY_TOKEN>` and `Content-Type: application/json`. Replace `<YOUR_APIFY_TOKEN>` with your Apify API token.
4. Set **Body type** to **Raw**, **Content type** to **JSON (application/json)**, and paste `httpModule.requestContent`.
5. Turn on **Parse response**. The response is an array of dataset items.

## Schedule and monitor mode

Add a **Schedule** to the scenario to run it daily. The default inputs use search mode (or change tracking off for EU TED).

- `eu-ted-tender-change-monitor`: to track changes, set `trackChanges` to `true` and keep the same `snapshotStoreName` on every scheduled run. The first tracked run writes the baseline and emits no change events.
- `uk-tenders-change-monitor`: to receive only new or changed notices, set `mode` to `monitor` and keep the same `monitorStoreName` on every scheduled run.
- `sec-form-d-funding-monitor`: to receive only new filings and amendments, set `mode` to `monitor` and keep the same `monitorStoreName` on every scheduled run.
- `france-company-events-monitor`: to receive only new announcements, set `mode` to `monitor` and keep the same `stateStoreName` and `stateKey` on every scheduled run.
- `academic-literature-mcp`: change `query`, `sources`, `sortBy` or `maxResultsPerSource` to fit your topic. `maxResultsPerSource` accepts 1 to 50.

Runs are billed to your Apify account at the pay-per-event prices on each Actor page.
