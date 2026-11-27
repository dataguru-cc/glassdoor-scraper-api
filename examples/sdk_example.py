"""Glassdoor scraper API: DataGuru Python SDK example.

Runs DataGuru's Glassdoor APIs and prints the JSON they return:
  - Glassdoor Company Interviews: $0.0022 per successful request ($2.20 per 1,000)
  - Glassdoor Company Reviews: $0.0022 per successful request ($2.20 per 1,000)
  - Glassdoor Company Salaries: $0.0022 per successful request ($2.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py glassdoor-company-interviews
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def glassdoor_company_interviews(dg):
    """Glassdoor Company Interviews: Get a company's Glassdoor interview insights from its Glassdoor URL, including average difficulty, experience and source breakdowns, interview counts, company profile and recent interview reports."""
    return dg.call(
        "glassdoor-company-interviews",
        company_url="https://www.glassdoor.com/Interview/Google-Interview-Questions-E9079.htm",
    )


def glassdoor_company_reviews(dg):
    """Glassdoor Company Reviews: Get a company's Glassdoor employee ratings from its Glassdoor URL, including overall and category ratings, rating distributions, CEO approval, review counts, company profile and featured employee reviews with pros and cons."""
    return dg.call(
        "glassdoor-company-reviews",
        company_url="https://www.glassdoor.com/Reviews/Google-Reviews-E9079.htm",
    )


def glassdoor_company_salaries(dg):
    """Glassdoor Company Salaries: Get a company's Glassdoor salary report from its Glassdoor URL, with base and total pay percentiles for its most-reported job titles, salary counts and company profile."""
    return dg.call(
        "glassdoor-company-salaries",
        company_url="https://www.glassdoor.com/Salary/Google-Salaries-E9079.htm",
    )


EXAMPLES = {
    "glassdoor-company-interviews": glassdoor_company_interviews,
    "glassdoor-company-reviews": glassdoor_company_reviews,
    "glassdoor-company-salaries": glassdoor_company_salaries,
}
DEFAULT = ['glassdoor-company-interviews', 'glassdoor-company-reviews', 'glassdoor-company-salaries']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
