#!/usr/bin/env node
// Run one of the five hakuitachi Apify Actors and print its dataset items.
// Requires Node.js 18 or newer (built-in fetch). No npm dependencies.
//
// Usage:
//   export APIFY_TOKEN=...            # your Apify API token
//   node run-actor.mjs --list
//   node run-actor.mjs eu-ted-tender-change-monitor
//   node run-actor.mjs sec-form-d-funding-monitor --input my-input.json --output items.json
//
// Without --input, the Actor runs with the preset input in examples/<slug>.json.
// The token is read from the APIFY_TOKEN environment variable and sent in the
// Authorization header. It is never printed.

import { readFile, writeFile } from "node:fs/promises";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const ACTORS = [
  "eu-ted-tender-change-monitor",
  "uk-tenders-change-monitor",
  "sec-form-d-funding-monitor",
  "france-company-events-monitor",
  "academic-literature-mcp",
];
const EXAMPLES = join(dirname(fileURLToPath(import.meta.url)), "examples");
const TIMEOUT_MS = 330_000; // the sync endpoint waits up to 300 seconds for the run

const endpoint = (slug) =>
  `https://api.apify.com/v2/acts/hakuitachi~${slug}/run-sync-get-dataset-items`;

function parseArgs(argv) {
  const args = { actor: null, list: false, input: null, output: null, dryRun: false, help: false };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === "--list") args.list = true;
    else if (a === "--dry-run") args.dryRun = true;
    else if (a === "--help" || a === "-h") args.help = true;
    else if (a === "--input" || a === "--output") {
      const v = argv[++i];
      if (!v) throw new Error(`${a} needs a file path`);
      if (a === "--input") args.input = v;
      else args.output = v;
    } else if (a.startsWith("--")) {
      throw new Error(`Unknown option ${a}`);
    } else if (!args.actor) {
      args.actor = a;
    } else {
      throw new Error(`Unexpected argument ${a}`);
    }
  }
  return args;
}

function usage() {
  console.log("Usage: node run-actor.mjs <actor> [--input file.json] [--output file.json] [--dry-run]");
  console.log("       node run-actor.mjs --list");
}

async function main() {
  let args;
  try {
    args = parseArgs(process.argv.slice(2));
  } catch (err) {
    console.error(err.message);
    usage();
    return 2;
  }

  if (args.help) {
    usage();
    return 0;
  }
  if (args.list) {
    for (const slug of ACTORS) console.log(`${slug}  https://apify.com/hakuitachi/${slug}`);
    return 0;
  }
  if (!args.actor || !ACTORS.includes(args.actor)) {
    console.error(args.actor ? `Unknown actor ${args.actor}` : "Actor is required.");
    usage();
    return 2;
  }

  const inputPath = args.input ?? join(EXAMPLES, `${args.actor}.json`);
  let payload;
  try {
    payload = JSON.parse(await readFile(inputPath, "utf8"));
    if (payload === null || typeof payload !== "object" || Array.isArray(payload)) {
      throw new Error(`${inputPath} must contain a JSON object`);
    }
  } catch (err) {
    console.error(`Input error: ${err.message}`);
    return 2;
  }

  if (args.dryRun) {
    console.log(JSON.stringify({ method: "POST", url: endpoint(args.actor), body: payload }, null, 2));
    return 0;
  }

  const token = (process.env.APIFY_TOKEN ?? "").trim();
  if (!token) {
    console.error("Set the APIFY_TOKEN environment variable first.");
    return 2;
  }

  let resp;
  try {
    resp = await fetch(endpoint(args.actor), {
      method: "POST",
      headers: { Authorization: `Bearer ${token}`, "Content-Type": "application/json" },
      body: JSON.stringify(payload),
      signal: AbortSignal.timeout(TIMEOUT_MS),
    });
  } catch (err) {
    console.error(`Request failed: ${err.name}`);
    return 1;
  }

  const text = await resp.text();
  if (!resp.ok) {
    console.error(`Apify returned HTTP ${resp.status}: ${text.slice(0, 500)}`);
    return 1;
  }

  const items = JSON.parse(text);
  const out = JSON.stringify(items, null, 2);
  if (args.output) {
    await writeFile(args.output, out + "\n", "utf8");
    console.error(`Saved ${items.length} items to ${args.output}`);
  } else {
    console.log(out);
  }
  return 0;
}

process.exitCode = await main();
