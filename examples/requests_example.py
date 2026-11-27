"""Glassdoor scraper API: requests example.

Runs DataGuru's Glassdoor APIs and prints the JSON they return:
  - Glassdoor Company Interviews: $0.0022 per successful request ($2.20 per 1,000)
  - Glassdoor Company Reviews: $0.0022 per successful request ($2.20 per 1,000)
  - Glassdoor Company Salaries: $0.0022 per successful request ($2.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/requests_example.py
    python examples/requests_example.py glassdoor-company-interviews
"""
import json
import os
import re
import sys

import requests

API_KEY = os.environ.get("DATAGURU_API_KEY") or sys.exit("Set DATAGURU_API_KEY (https://dashboard.dataguru.cc)")

# Every Glassdoor API: endpoint, method and example input. Parameters go in the query string or the
# JSON body as each endpoint expects. "from" means the input URL is taken from another API's results.
# Entries marked needs_input hold a placeholder value: replace it, then run that API by name.
CALLS = {
    "glassdoor-company-interviews": {
        "name": "Glassdoor Company Interviews",
        "method": "POST",
        "url": "https://api.dataguru.cc/api/v1/glassdoor/companies/interviews",
        "query": {},
        "body": {
            "company_url": "https://www.glassdoor.com/Interview/Google-Interview-Questions-E9079.htm"
        }
    },
    "glassdoor-company-reviews": {
        "name": "Glassdoor Company Reviews",
        "method": "POST",
        "url": "https://api.dataguru.cc/api/v1/glassdoor/companies/reviews",
        "query": {},
        "body": {
            "company_url": "https://www.glassdoor.com/Reviews/Google-Reviews-E9079.htm"
        }
    },
    "glassdoor-company-salaries": {
        "name": "Glassdoor Company Salaries",
        "method": "POST",
        "url": "https://api.dataguru.cc/api/v1/glassdoor/companies/salaries",
        "query": {},
        "body": {
            "company_url": "https://www.glassdoor.com/Salary/Google-Salaries-E9079.htm"
        }
    }
}


def run(session, name, results):
    """Calls one API (and the search it depends on, if any) and returns its JSON."""
    if name in results:
        return results[name]
    call = CALLS[name]
    query, body = dict(call["query"]), dict(call["body"])
    if "from" in call:
        src = call["from"]
        match = re.search(src["match"], json.dumps(run(session, src["api"], results)))
        if not match:
            raise RuntimeError(f"No URL found in the {src['api']} results")
        (query if src["param"] in query else body)[src["param"]] = match.group(0)
    response = session.request(
        call["method"], call["url"], params=query or None,
        json=body if call["method"] != "GET" else None, timeout=300,
    )
    data = response.json()
    if response.status_code >= 400 or data.get("success") is False:
        error = data.get("error") or {}
        raise RuntimeError(f"{name}: HTTP {response.status_code} {error.get('code')}: {error.get('message')}")
    results[name] = data
    return data


def main(names):
    with requests.Session() as session:
        session.headers["Authorization"] = f"Api-Key {API_KEY}"
        results = {}
        for name in names:
            data = run(session, name, results)
            print(f"== {CALLS[name]['name']} ({name})")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or [n for n, c in CALLS.items() if not c.get("needs_input")]
    unknown = [n for n in names if n not in CALLS]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(CALLS)}")
    try:
        main(names)
    except (requests.RequestException, RuntimeError) as error:
        sys.exit(str(error))
