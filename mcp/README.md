# MCP setup: Claude Desktop and Cursor

One-minute setup for Apify's hosted MCP server, limited to these five Actors:

- `hakuitachi/eu-ted-tender-change-monitor`
- `hakuitachi/uk-tenders-change-monitor`
- `hakuitachi/sec-form-d-funding-monitor`
- `hakuitachi/france-company-events-monitor`
- `hakuitachi/academic-literature-mcp`

Each Actor is exposed as one tool named `hakuitachi--<actor>`.

## Claude Desktop

1. Open **Settings > Developer > Edit Config** to open `claude_desktop_config.json`.
2. Merge in the contents of [`claude-desktop-mcp.json`](claude-desktop-mcp.json).
3. Restart Claude Desktop and sign in to Apify when prompted.

## Cursor

1. Create or open `.cursor/mcp.json` in your project, or `~/.cursor/mcp.json` for all projects.
2. Merge in the contents of [`cursor-mcp.json`](cursor-mcp.json).
3. Open **Cursor Settings > MCP**, enable the server and sign in to Apify when prompted.

## Configuration

```json
{
  "mcpServers": {
    "apify-hakuitachi-b2b": {
      "url": "https://mcp.apify.com/?tools=hakuitachi/eu-ted-tender-change-monitor,hakuitachi/uk-tenders-change-monitor,hakuitachi/sec-form-d-funding-monitor,hakuitachi/france-company-events-monitor,hakuitachi/academic-literature-mcp"
    }
  }
}
```

The recommended connection signs in with OAuth, so no token is stored in the file. If your client cannot sign in with OAuth, add a header instead:

```json
"headers": { "Authorization": "Bearer <YOUR_APIFY_TOKEN>" }
```

## Example prompts

- "Find EU software tenders published in the last 7 days by buyers in Germany, France and the Netherlands."
- "List recent SEC Form D funding events, excluding pooled funds."
- "Search OpenAlex, PubMed and arXiv for CRISPR gene editing papers and list DOI and citation counts."

Actor runs started through the MCP server are billed to your Apify account at the pay-per-event prices on each Actor page.

The Academic Paper Search Actor also runs its own MCP server in standby mode at `https://hakuitachi--academic-literature-mcp.apify.actor/mcp`, with the tools `search_papers`, `get_paper_by_doi` and `get_recent_preprints`.
