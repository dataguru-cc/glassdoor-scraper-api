# Glassdoor Scraper API

Scrape Glassdoor with a JSON API. This repo has working Python examples for DataGuru's Glassdoor scraper APIs: Glassdoor Company Interviews, Glassdoor Company Reviews and Glassdoor Company Salaries.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0031 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Glassdoor APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Glassdoor Company Interviews](#glassdoor-company-interviews) | Get a company's Glassdoor interview insights from its Glassdoor URL, including average difficulty, experience and source breakdowns, interview counts, company profile and recent interview reports. | $0.0045 | [https://dataguru.cc/apis/glassdoor-company-interviews/](https://dataguru.cc/apis/glassdoor-company-interviews/) |
| [Glassdoor Company Reviews](#glassdoor-company-reviews) | Get a company's Glassdoor employee ratings from its Glassdoor URL, including overall and category ratings, rating distributions, CEO approval, review counts, company profile and featured employee reviews with pros and cons. | $0.0031 | [https://dataguru.cc/apis/glassdoor-company-reviews/](https://dataguru.cc/apis/glassdoor-company-reviews/) |
| [Glassdoor Company Salaries](#glassdoor-company-salaries) | Get a company's Glassdoor salary report from its Glassdoor URL, with base and total pay percentiles for its most-reported job titles, salary counts and company profile. | $0.0038 | [https://dataguru.cc/apis/glassdoor-company-salaries/](https://dataguru.cc/apis/glassdoor-company-salaries/) |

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
- Price: $0.0045 per successful request ($4.50 per 1,000)
- Rate limit: 100 requests/minute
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
    "employer_id": 9079,
    "name": "Google",
    "legal_name": "Google Inc.",
    "url": "https://www.glassdoor.com/Interview/Google-Interview-Questions-E9079.htm",
    "website": "https://goo.gle/4ehVuXi",
    "headquarters": "Mountain View, CA",
    "size": "10000+ Employees",
    "industry": "Internet & Web Services",
    "sector": "Information Technology",
    "description": "Since our founding in 1998, Google has grown by leaps and bounds. Starting from two computer science students in a university dorm room, we now have over a hundred thousand employees and over one hundred offices around the world. These Googlers build products that help create opportunities for everyone, whether down the street or across the globe. So whether you want to be a part of developing…",
    "logo": "https://media.glassdoor.com/sql/9079/google-squarelogo-1441130773284.png"
  },
  "interview_count": 26987,
  "question_count": 26910,
  "average_difficulty": 3.36,
  "experience_counts": {
    "positive": 16810,
    "negative": 3282,
    "neutral": 6251
  },
  "source_counts": {
    "recruiter": 3473,
    "other": 409,
    "employee_referral": 3297,
    "college": 1358,
    "in_person": 273,
    "applied_online": 8841,
    "staffing_agency": 255
  },
  "newest_interview_date": "2026-12-15T05:19:09.163",
  "interviews": [
    {
      "interview_id": "95234532",
      "job_title": "Account Strategist",
      "location": "Dublin, Dublin",
      "date": "2025-02-21T15:14:55.05",
      "interview_date": "2025-02-01T00:00:00",
      "experience": "positive",
      "difficulty": "very difficult",
      "outcome": "no offer",
      "source": "applied online",
      "duration_days": 28,
      "process": "$a6",
      "questions": [
        "Imagine a situation where you didn’t meet your sales targets. What steps would you take to improve and succeed? (RRK)",
        "Imagine you have a client who’s experimenting with a new social media platform, and they’ve shifted 10% from Google Ads to that Social Media. How would you react and tackle this situation? Follow-up: What if those 10% are because the new platform gives better ROI? (RRK)",
        "What was the most ambitious campaign you developed in your past experience, what was its outcome and did it have any incremental investment? (RRK)",
        "You may be pulled into different directions with projects and different timelines. How do you navigate them and how do you prioritize taking into account things that can change at the last minute? (Googleyness)",
        "Imagine your boss assigns a project with a 1 month deadline, and at the last week they make you hand it to a colleague. How do you react and how do you manage it? (Googleyness)"
      ],
      "helpful_count": 87,
      "featured": false
    },
    {
      "interview_id": "106264056",
      "job_title": "Software Engineer",
      "location": "San Jose, CA",
      "date": "2026-11-09T23:12:30.713",
      "interview_date": "2026-10-01T00:00:00",
      "experience": "positive",
      "difficulty": "average",
      "outcome": "no offer",
      "source": "employee referral",
      "duration_days": 14,
      "process": "Two virtual coding interviews, 45 minutes each. The first interviewer skipped the introduction, went straight into the question, and was very relaxed and friendly, so it felt more like a conversation. The second interviewer was more formal and professional. He asked for my introduction, then went deep on my background and projects, including what inspired each one and what real-world use cases it…",
      "questions": [
        "Given a parsed chat log where each message has a username and a word count, return the top N users with the highest total word count, in descending order.",
        "Given a graph as an adjacency list that represents a single ring, return all the nodes in the order they appear on the ring, starting from any node and going in either direction."
      ],
      "helpful_count": 0,
      "featured": false
    },
    {
      "interview_id": "106521234",
      "job_title": "Technical Program Manager",
      "location": "United States",
      "date": "2026-12-04T00:02:18.643",
      "interview_date": null,
      "experience": "neutral",
      "difficulty": "difficult",
      "outcome": "no offer",
      "source": "employee referral",
      "duration_days": 30,
      "process": "The process started with an initial HR screening, followed by a technical judgment interview. After that, I was invited to four additional interviews covering different competencies. The questions included behavioral and hypothetical problem-solving scenarios",
      "questions": [
        "background and pervious project related to your resume."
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
- Price: $0.0031 per successful request ($3.10 per 1,000)
- Rate limit: 100 requests/minute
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
    "employer_id": 9079,
    "name": "Google",
    "legal_name": "Google Inc.",
    "url": "https://www.glassdoor.com/Reviews/Google-Reviews-E9079.htm",
    "website": "https://goo.gle/4ehVuXi",
    "headquarters": "Mountain View, CA",
    "size": "10000+ Employees",
    "industry": "Internet & Web Services",
    "sector": "Information Technology",
    "description": "Since our founding in 1998, Google has grown by leaps and bounds. Starting from two computer science students in a university dorm room, we now have over a hundred thousand employees and over one hundred offices around the world. These Googlers build products that help create opportunities for everyone, whether down the street or across the globe. So whether you want to be a part of developing…",
    "logo": "https://media.glassdoor.com/sql/9079/google-squarelogo-1441130773284.png"
  },
  "review_count": 51423,
  "all_review_count": 74399,
  "rated_review_count": 55331,
  "ratings": {
    "overall": 4.3,
    "career_opportunities": 4.2,
    "compensation_and_benefits": 4.5,
    "culture_and_values": 4.2,
    "diversity_and_inclusion": 4.3,
    "senior_management": 3.8,
    "work_life_balance": 4.2,
    "recommend_to_friend": 0.87,
    "ceo_approval": 0.83,
    "positive_business_outlook": 0.82
  },
  "rating_distribution": {
    "overall": {
      "1": 455,
      "2": 500,
      "3": 2080,
      "4": 5764,
      "5": 10510
    },
    "career_opportunities": {
      "1": 412,
      "2": 593,
      "3": 1678,
      "4": 2801,
      "5": 5240
    },
    "compensation_and_benefits": {
      "1": 202,
      "2": 191,
      "3": 873,
      "4": 2603,
      "5": 6626
    },
    "culture_and_values": {
      "1": 464,
      "2": 523,
      "3": 1411,
      "4": 2529,
      "5": 5449
    },
    "diversity_and_inclusion": {
      "1": 379,
      "2": 389,
      "3": 1115,
      "4": 2330,
      "5": 6036
    },
    "senior_management": {
      "1": 837,
      "2": 857,
      "3": 1874,
      "4": 2578,
      "5": 4083
    },
    "work_life_balance": {
      "1": 416,
      "2": 533,
      "3": 1499,
      "4": 2514,
      "5": 5314
    },
    "recommend_to_friend": {
      "recommend": 7025,
      "would_not_recommend": 1233
    }
  },
  "ceo": {
    "name": "Sundar Pichai",
    "title": "CEO",
    "photo": "https://media.glassdoor.com/people/sql/9079/google-sundar-pichai.png"
  },
  "reviews_last_7_days": 38,
  "reviews_last_30_days": 171,
  "reviews": [
    {
      "review_id": "105562541",
      "title": "Great perks, but not as progressive as you think.",
      "rating": 3,
      "date": "2026-09-12T23:21:41.450",
      "job_title": "Account Strategist",
      "location": null,
      "is_current_employee": true,
      "employment_status": "regular",
      "years_employed": 0,
      "pros": "food, amenities, large networking opportunities, strong resume builder. Nice offices. Employees are willing to help and share knowledge.",
      "cons": "Sales at Google is a highly gamified, strictly metrics driven role focused on checking off boxes, and toxic middle managers will frequently remind you of that . It is jarring how retrogressive the method for tracking productivity is at company that strives to be forward thinking. There is little room for original thinking, creativity, or unique perspectives in this role. The goals are not…",
      "advice_to_management": "Do you ever ask yourselves why it is this difficult to sell a good product? (which Google is.) I've had an easier time selling inferior products at other companies, simply because clients liked us more.\n\nI find it hard to believe upper management isn't aware of the reputation Google Strategists have to clients and agencies. Their suspicion of strategists is a result of contradictory goals that…",
      "ratings": {
        "overall": 3,
        "career_opportunities": 5,
        "compensation_and_benefits": 3,
        "culture_and_values": 3,
        "diversity_and_inclusion": 4,
        "senior_management": 2,
        "work_life_balance": 3
      },
      "recommends": "negative",
      "ceo_approval": "no opinion",
      "business_outlook": "positive",
      "helpful_count": 8,
      "not_helpful_count": 0,
      "featured": false,
      "employer_responses": []
    },
    {
      "review_id": "105903018",
      "title": "Free lunch and autonomy can't offset toxic environment",
      "rating": 2,
      "date": "2026-10-08T17:50:26.770",
      "job_title": "Customer Engineer II",
      "location": "Chicago, IL",
      "is_current_employee": true,
      "employment_status": "regular",
      "years_employed": 2,
      "pros": "Enjoy a complimentary lunch while you're in the office. Experience self-service autonomy and a diverse range of things to work on. Connect with key customers and attend high-level executive meetings.",
      "cons": "Coin-operated, short-sighted, extremely chatoic, lacking a unified vision, with zero onboarding, zero work-life balance and unrealistic expectations, poor compensation, poor opportunity for advancement, and bureaucratic. Borderline toxic.",
      "advice_to_management": "Senior leadership prioritizes immediate sales over all else. Customer success is only tangental to signing a big contract to make the boat payment. The entire organization is obsessed with OKRs and lacks interest in team and career development. If objectives don't align with another team, there's no resolution path, no escalations, and absolutely no long-term plan.",
      "ratings": {
        "overall": 2,
        "career_opportunities": 1,
        "compensation_and_benefits": 1,
        "culture_and_values": 1,
        "diversity_and_inclusion": 3,
        "senior_management": 2,
        "work_life_balance": 1
      },
      "recommends": "negative",
      "ceo_approval": null,
      "business_outlook": "neutral",
      "helpful_count": 5,
      "not_helpful_count": 0,
      "featured": false,
      "employer_responses": []
    },
    {
      "review_id": "106365153",
      "title": "Great compensation and benefits, but team dynamics vary",
      "rating": 4,
      "date": "2026-11-18T10:26:30.067",
      "job_title": "Software Engineer",
      "location": "Mountain View, CA",
      "is_current_employee": true,
      "employment_status": "regular",
      "years_employed": 0,
      "pros": "Competitive compensation, excellent benefits, and strong brand recognition.\n\nOpportunity to work alongside incredibly talented and intelligent people.\n\nAccess to world-class technology, infrastructure, and internal resources.\n\nExposure to large-scale, technically challenging projects.\n\nStrong career opportunities and professional networking potential.",
      "cons": "Your experience is heavily dependent on your team and manager.\n\nMentorship and onboarding can be inadequate, especially for early-career engineers.\n\nPerformance expectations are not always accompanied by adequate guidance or support.\n\nInternal politics and team dynamics can negatively impact career growth.\n\nManagement can be quick to criticize performance without addressing the underlying factors…",
      "advice_to_management": "Invest more time in developing employees rather than simply evaluating them. Managers should be held accountable for the quality of mentorship, onboarding, task allocation, and professional development they provide.\n\nCreate an environment where employees feel comfortable asking questions and making mistakes without fearing negative repercussions. Performance management should prioritize…",
      "ratings": {
        "overall": 4,
        "career_opportunities": 4,
        "compensation_and_benefits": 4,
        "culture_and_values": 4,
        "diversity_and_inclusion": 4,
        "senior_management": 5,
        "work_life_balance": 5
      },
      "recommends": "positive",
      "ceo_approval": "approve",
      "business_outlook": "positive",
      "helpful_count": 0,
      "not_helpful_count": 0,
      "featured": false,
      "employer_responses": []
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
- Price: $0.0038 per successful request ($3.80 per 1,000)
- Rate limit: 100 requests/minute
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
    "employer_id": 9079,
    "name": "Google",
    "legal_name": "Google Inc.",
    "url": "https://www.glassdoor.com/Salary/Google-Salaries-E9079.htm",
    "website": "https://goo.gle/4ehVuXi",
    "headquarters": "Mountain View, CA",
    "size": "10000+ Employees",
    "industry": "Internet & Web Services",
    "sector": "Information Technology",
    "description": "Since our founding in 1998, Google has grown by leaps and bounds. Starting from two computer science students in a university dorm room, we now have over a hundred thousand employees and over one hundred offices around the world. These Googlers build products that help create opportunities for everyone, whether down the street or across the globe. So whether you want to be a part of developing…",
    "logo": "https://media.glassdoor.com/sql/9079/google-squarelogo-1441130773284.png"
  },
  "location": "United States",
  "pay_period": "annual",
  "salary_count": 197635,
  "job_title_count": 9453,
  "salaries": [
    {
      "job_title": "Software Engineer",
      "job_title_id": 4279,
      "salary_count": 51672,
      "currency": "USD",
      "base_pay": {
        "p10": 144297.03,
        "p25": 158855.54,
        "p50": 176776.22,
        "p75": 196718.56,
        "p90": 216566.01
      },
      "total_pay": {
        "p10": 208646.9,
        "p25": 242066.58,
        "p50": 287724.28,
        "p75": 351875.19,
        "p90": 419600.96
      },
      "median_base_pay": 176776.22,
      "median_total_pay": 287724.28,
      "most_recent": "2026-12-10T17:31:48.447"
    },
    {
      "job_title": "Senior Software Engineer",
      "job_title_id": 17959,
      "salary_count": 3899,
      "currency": "USD",
      "base_pay": {
        "p10": 183147.29,
        "p25": 201267.74,
        "p50": 223531.11,
        "p75": 248257.16,
        "p90": 272819.54
      },
      "total_pay": {
        "p10": 294007.56,
        "p25": 344621.54,
        "p50": 414669.51,
        "p75": 515850.92,
        "p90": 622602.81
      },
      "median_base_pay": 223531.11,
      "median_total_pay": 414669.51,
      "most_recent": "2026-12-09T05:57:15.610"
    },
    {
      "job_title": "Program Manager",
      "job_title_id": 61502,
      "salary_count": 2545,
      "currency": "USD",
      "base_pay": {
        "p10": 137272.75,
        "p25": 154437.26,
        "p50": 176056.47,
        "p75": 200702.08,
        "p90": 225797.76
      },
      "total_pay": {
        "p10": 198328.02,
        "p25": 233388.04,
        "p50": 281324.18,
        "p75": 348076.87,
        "p90": 418437.67
      },
      "median_base_pay": 176056.47,
      "median_total_pay": 281324.18,
      "most_recent": "2026-12-07T15:34:11.933"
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
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
