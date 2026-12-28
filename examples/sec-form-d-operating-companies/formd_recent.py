#!/usr/bin/env python3
"""Recent SEC Form D and Form D/A filings, operating companies separated from pooled funds.
Reads the official SEC EDGAR "latest filings" Atom feeds and each filing's primary_doc.xml.
Standard library only. No API key, no Apify token, no paid Actor run.
Only issuer-level fields are kept; related persons, addresses and phone numbers are never copied."""
import datetime, html, json, re, sys, time, urllib.request
import xml.etree.ElementTree as ET

UA = "SecFormDFundingMonitor/1.0 (Apify Actor; contact: support@apify.com)"
FEED = "https://www.sec.gov/cgi-bin/browse-edgar?action=getcurrent&type={t}&company=&dateb=&owner=include&start=0&count=100&output=atom"
ATOM = {"a": "http://www.w3.org/2005/Atom"}

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.status, r.read()

def txt(node, path):
    if node is None:
        return None
    f = node.find(path)
    if f is None or f.text is None:
        return None
    return f.text.strip() or None

def num(raw):
    if raw is None or raw.lower() == "indefinite":
        return None
    try:
        v = float(raw.replace(",", ""))
    except ValueError:
        return None
    return int(v) if v.is_integer() else v

entries, feed_status = [], {}
for t in ("D", "D%2FA"):
    st, body = get(FEED.format(t=t))
    feed_status[t] = st
    root = ET.fromstring(body)
    for e in root.findall("a:entry", ATOM):
        cat = e.find("a:category", ATOM)
        form = cat.get("term") if cat is not None else None
        if form not in ("D", "D/A"):
            continue
        summary = html.unescape(e.findtext("a:summary", default="", namespaces=ATOM))
        filed = re.search(r"Filed:</b>\s*(\d{4}-\d{2}-\d{2})", summary)
        link = e.find("a:link", ATOM)
        href = link.get("href") if link is not None else ""
        m = re.search(r"/edgar/data/(\d+)/(\d+)/([\d\-]+)-index", href or "")
        if m and filed:
            entries.append((form, filed.group(1), m.group(1), m.group(2), m.group(3)))
    time.sleep(0.3)

seen, uniq = set(), []
for x in entries:
    if x[4] in seen:
        continue
    seen.add(x[4])
    uniq.append(x)

rows, failed = [], 0
for form, filed, cik, folder, accession in uniq:
    url = f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{folder}/primary_doc.xml"
    time.sleep(0.15)
    try:
        st, body = get(url)
        doc = ET.fromstring(body)
    except Exception:
        failed += 1
        continue
    issuer = doc.find("primaryIssuer")
    offering = doc.find("offeringData")
    industry = offering.find("industryGroup") if offering is not None else None
    group = txt(industry, "industryGroupType")
    fund_type = txt(industry, "investmentFundInfo/investmentFundType")
    amounts = offering.find("offeringSalesAmounts") if offering is not None else None
    rows.append({
        "accessionNumber": accession,
        "cik": str(int(txt(issuer, "cik") or cik)),
        "issuerName": txt(issuer, "entityName"),
        "formType": form,
        "isAmendment": form == "D/A",
        "filingDate": filed,
        "entityType": txt(issuer, "entityType"),
        "industryGroup": f"{group}: {fund_type}" if group and fund_type else group,
        "isPooledFund": (group or "").lower().startswith("pooled investment fund"),
        "city": txt(issuer, "issuerAddress/city"),
        "state": txt(issuer, "issuerAddress/stateOrCountry"),
        "dateOfFirstSale": txt(offering, "typeOfFiling/dateOfFirstSale/value"),
        "totalOfferingAmount": num(txt(amounts, "totalOfferingAmount")),
        "totalAmountSold": num(txt(amounts, "totalAmountSold")),
        "totalInvestors": num(txt(offering, "investors/totalNumberAlreadyInvested")),
        "filingUrl": f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{folder}/{accession}-index.html",
    })

out = {
    "fetched_at_utc": datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat(),
    "feed_status": feed_status,
    "feed_entries": len(uniq),
    "parsed": len(rows),
    "failed": failed,
    "filings": rows,
}
json.dump(out, open(sys.argv[1] if len(sys.argv) > 1 else "formd_filings.json", "w"), indent=2, ensure_ascii=False)
print(json.dumps({k: out[k] for k in ("fetched_at_utc", "feed_status", "feed_entries", "parsed", "failed")}))
