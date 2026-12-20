# Corporate_talent_portfolio_marketplace
It is a website based platform where the corporates can upload their professional work done. This will help them to find better jobs, and the company hiring them will have a better idea of who they are hiring.

## Running locally

```bash
pip install -r requirements.txt
flask --app app run --debug
```

Optional helpers:

```bash
flask --app app seed-demo      # fictional companies, 32 jobs, training, tenders, articles
flask --app app create-admin   # admin account (verifies companies, marks hot jobs, manages content)
```

Demo logins after `seed-demo`: `seeker@demo.test` / `hr@padma-soft.demo`, password `demo1234`.

Existing databases are upgraded automatically on start-up (`models/migrate.py` adds new columns).

## Optional Gemini chat assistant

The dashboard assistant works with built-in help by default. To enable AI answers, create a free
Gemini API key in [Google AI Studio](https://aistudio.google.com/apikey), then add it to your
local `.env` file:

```env
GEMINI_API_KEY=your-api-key
```

Restart Flask after setting the key. The assistant uses Google's `gemini-3.5-flash-lite` model;
free-tier quotas and availability are controlled by Google and can change. Questions are sent to
Google for a response, and free-tier prompts may be used to improve Google's services. Do not
include sensitive personal information. Keep the key private and never commit `.env`.

## Features

**Public site** — home page with keyword/category/location search, live job stats, hot jobs,
browse by functional & skilled category, division/district (all 64), industry, organisation type
and job nature; job search with filters (experience, salary, workplace, level, posted within,
sort); detailed job pages; company directory and profiles; training courses; tenders/EOI;
career advice.

**Job seekers** — full CV builder (personal, career & preferences, education, employment,
skills, uploaded CV file, privacy), printable CV, portfolio (certificates, projects, photos),
apply with expected salary and cover letter, applied-jobs tracking (viewed by employer,
interview details, withdraw), saved jobs, job alerts, following companies,
"who viewed my CV", recommended jobs, training registration, notifications.

**Employers** — company profile with logo and trade-licence verification, detailed job posting
(edit, close, repost, delete), applicant management with filters, shortlist/reject/hire,
interview invitations, CV bank search, tenders/EOI publishing.

**Admin** — platform stats, company verification, hot-job featuring, users, training,
tenders and career-advice management.

## Design patterns

Factory Method (`user_factory`), Abstract Factory (`attachment_factory`), Builder
(`portfolio_builder`), Singleton (`auth_singleton`), Proxy (`attachment_proxy`),
Decorator (`attachment_decorator`), Composite (`portfolio_composite`), Facade
(`application_facade`), Observer (`observer` — application status, interviews, new
applicants, job alerts and company followers) and Strategy (`job_search_strategy` — one
strategy per search filter and sort order).
