# Glassdoor Scraper API

Scrape Glassdoor with a JSON API. This repo has working Python examples for DataGuru's Glassdoor scraper APIs: Glassdoor Company Interviews, Glassdoor Company Reviews and Glassdoor Company Salaries.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0022 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Glassdoor APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Glassdoor Company Interviews](#glassdoor-company-interviews) | Get a company's Glassdoor interview insights from its Glassdoor URL, including average difficulty, experience and source breakdowns, interview counts, company profile and recent interview reports. | $0.0022 | [https://dataguru.cc/apis/glassdoor-company-interviews/](https://dataguru.cc/apis/glassdoor-company-interviews/) |
| [Glassdoor Company Reviews](#glassdoor-company-reviews) | Get a company's Glassdoor employee ratings from its Glassdoor URL, including overall and category ratings, rating distributions, CEO approval, review counts, company profile and featured employee reviews with pros and cons. | $0.0022 | [https://dataguru.cc/apis/glassdoor-company-reviews/](https://dataguru.cc/apis/glassdoor-company-reviews/) |
| [Glassdoor Company Salaries](#glassdoor-company-salaries) | Get a company's Glassdoor salary report from its Glassdoor URL, with base and total pay percentiles for its most-reported job titles, salary counts and company profile. | $0.0022 | [https://dataguru.cc/apis/glassdoor-company-salaries/](https://dataguru.cc/apis/glassdoor-company-salaries/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/glassdoor-scraper-api.git
cd glassdoor-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py glassdoor-company-interviews
```

## Examples

Every example covers all 3 Glassdoor APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O glassdoor.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Glassdoor Company Interviews

Get a company's Glassdoor interview insights from its Glassdoor URL, including average difficulty, experience and source breakdowns, interview counts, company profile and recent interview reports.

- Endpoint: `POST https://api.dataguru.cc/api/v1/glassdoor/companies/interviews`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/glassdoor-company-interviews/
- Documentation: https://dataguru.cc/documentation/glassdoor-company-interviews/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `company_url` | string | yes | Glassdoor company URL (e.g. https://www.glassdoor.com/Interview/Google-Interview-Questions-E9079.htm). The company's Reviews, Salary or Overview page URL also works. |

**Response fields:** `company`, `interview_count`, `question_count`, `average_difficulty`, `experience_counts`, `source_counts`, `newest_interview_date`, `interviews`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/glassdoor/companies/interviews" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_url": "https://www.glassdoor.com/Interview/Google-Interview-Questions-E9079.htm"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "company": {
    "employer_id": 0,
    "name": "string",
    "legal_name": "string",
    "url": "https://example.com/...",
    "website": "string",
    "headquarters": "string",
    "size": "string",
    "industry": "string",
    "sector": "string",
    "description": "string",
    "logo": "string"
  },
  "interview_count": 0,
  "question_count": 0,
  "average_difficulty": 0.0,
  "experience_counts": {},
  "source_counts": {},
  "newest_interview_date": "2026-01-01T12:00:00Z",
  "interviews": [
    {
      "interview_id": "1234567890",
      "job_title": "string",
      "location": "string",
      "date": "2026-01-01T12:00:00Z",
      "interview_date": "2026-01-01T12:00:00Z",
      "experience": "string",
      "difficulty": "string",
      "outcome": "string",
      "source": "string",
      "duration_days": 0,
      "process": "string",
      "questions": [
        "string"
      ],
      "helpful_count": 0,
      "featured": false
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Glassdoor Company Interviews",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Glassdoor Company Reviews

Get a company's Glassdoor employee ratings from its Glassdoor URL, including overall and category ratings, rating distributions, CEO approval, review counts, company profile and featured employee reviews with pros and cons.

- Endpoint: `POST https://api.dataguru.cc/api/v1/glassdoor/companies/reviews`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/glassdoor-company-reviews/
- Documentation: https://dataguru.cc/documentation/glassdoor-company-reviews/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `company_url` | string | yes | Glassdoor company URL (e.g. https://www.glassdoor.com/Reviews/Google-Reviews-E9079.htm). The company's Salary, Interview or Overview page URL also works. |

**Response fields:** `company`, `review_count`, `all_review_count`, `rated_review_count`, `ratings`, `rating_distribution`, `ceo`, `reviews_last_7_days`, `reviews_last_30_days`, `reviews`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/glassdoor/companies/reviews" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_url": "https://www.glassdoor.com/Reviews/Google-Reviews-E9079.htm"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "company": {
    "employer_id": 0,
    "name": "string",
    "legal_name": "string",
    "url": "https://example.com/...",
    "website": "string",
    "headquarters": "string",
    "size": "string",
    "industry": "string",
    "sector": "string",
    "description": "string",
    "logo": "string"
  },
  "review_count": 0,
  "all_review_count": 0,
  "rated_review_count": 0,
  "ratings": {
    "overall": 0.0,
    "career_opportunities": 0.0,
    "compensation_and_benefits": 0.0,
    "culture_and_values": 0.0,
    "diversity_and_inclusion": 0.0,
    "senior_management": 0.0,
    "work_life_balance": 0.0,
    "recommend_to_friend": 0.0,
    "ceo_approval": 0.0,
    "positive_business_outlook": 0.0
  },
  "rating_distribution": {
    "overall": {},
    "career_opportunities": {},
    "compensation_and_benefits": {},
    "culture_and_values": {},
    "diversity_and_inclusion": {},
    "senior_management": {},
    "work_life_balance": {},
    "recommend_to_friend": {
      "recommend": 0,
      "would_not_recommend": 0
    }
  },
  "ceo": {
    "name": "string",
    "title": "string",
    "photo": "string"
  },
  "reviews_last_7_days": 0,
  "reviews_last_30_days": 0,
  "reviews": [
    {
      "review_id": "1234567890",
      "title": "string",
      "rating": 0.0,
      "date": "2026-01-01T12:00:00Z",
      "job_title": "string",
      "location": "string",
      "is_current_employee": false,
      "employment_status": "string",
      "years_employed": 0,
      "pros": "string",
      "cons": "string",
      "advice_to_management": "string",
      "ratings": {},
      "recommends": "string",
      "ceo_approval": "string",
      "business_outlook": "string",
      "helpful_count": 0,
      "not_helpful_count": 0,
      "featured": false,
      "employer_responses": [
        {
          "response": "string",
          "date": "2026-01-01T12:00:00Z",
          "responder": "string"
        }
      ]
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Glassdoor Company Reviews",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Glassdoor Company Salaries

Get a company's Glassdoor salary report from its Glassdoor URL, with base and total pay percentiles for its most-reported job titles, salary counts and company profile.

- Endpoint: `POST https://api.dataguru.cc/api/v1/glassdoor/companies/salaries`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/glassdoor-company-salaries/
- Documentation: https://dataguru.cc/documentation/glassdoor-company-salaries/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `company_url` | string | yes | Glassdoor company URL (e.g. https://www.glassdoor.com/Salary/Google-Salaries-E9079.htm). The company's Reviews, Interview or Overview page URL also works. |

**Response fields:** `company`, `location`, `pay_period`, `salary_count`, `job_title_count`, `salaries`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/glassdoor/companies/salaries" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_url": "https://www.glassdoor.com/Salary/Google-Salaries-E9079.htm"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "company": {
    "employer_id": 0,
    "name": "string",
    "legal_name": "string",
    "url": "https://example.com/...",
    "website": "string",
    "headquarters": "string",
    "size": "string",
    "industry": "string",
    "sector": "string",
    "description": "string",
    "logo": "string"
  },
  "location": "string",
  "pay_period": "string",
  "salary_count": 0,
  "job_title_count": 0,
  "salaries": [
    {
      "job_title": "string",
      "job_title_id": 0,
      "salary_count": 0,
      "currency": "USD",
      "base_pay": {
        "p10": 0.0,
        "p25": 0.0,
        "p50": 0.0,
        "p75": 0.0,
        "p90": 0.0
      },
      "total_pay": {
        "p10": 0.0,
        "p25": 0.0,
        "p50": 0.0,
        "p75": 0.0,
        "p90": 0.0
      },
      "median_base_pay": 0.0,
      "median_total_pay": 0.0,
      "most_recent": "string"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Glassdoor Company Salaries",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
