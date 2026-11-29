---
type: full-time
updated: 2026-11-29
---

<!-- Fictional person, for demonstration only. -->

# Data Analyst, Northwind Logistics

- **org:** Northwind Logistics
- **location:** Remote
- **period:** feb 2025 – present

## FT-NORTHWIND-01 — Weekly ops report automated with an LLM

- **period:** mar 2025 – may 2025 (user-stated 2026-11-29)
- **what happened:** Every Monday the operations lead spent about 4 hours pulling numbers from
  three spreadsheets and writing a summary for regional managers (user-stated 2026-11-29).
- **what I did:** Built a Python job, scheduled with GitHub Actions, that loads the sheets with
  pandas, computes the KPIs, and asks an LLM API to draft the summary from a fixed template
  (user-stated 2026-11-29).
- **result:** About 4 hours a week became 15 minutes of review; 12 managers receive it every
  Monday (user-stated 2026-11-29).
- **stack:** Python, pandas, GitHub Actions, LLM API
- **tags:** automation, llm, reporting, operations
- **guards:** "15 minutes of review", never "no human involved".

## FT-NORTHWIND-02 — Delivery delay dashboard

- **period:** jun 2025 – aug 2025 (user-stated 2026-11-29)
- **what happened:** Late deliveries were only noticed when customers complained.
- **what I did:** Modelled delivery events in SQL (PostgreSQL) and built a Power BI dashboard with
  daily delay alerts by route (user-stated 2026-11-29).
- **result:** Late deliveries fell from 9% to 6% in two quarters, measured on the same routes;
  the ops team credits the alerts as one of several causes (user-stated 2026-11-29).
- **stack:** SQL, PostgreSQL, Power BI
- **tags:** dashboards, data-modeling, operations
- **guards:** contributed to the drop; don't claim sole credit.

## FT-NORTHWIND-03 — Data quality checks

- **period:** sep 2025 – nov 2025 (user-stated 2026-11-29)
- **what happened:** Duplicate and missing shipment rows broke the monthly invoice reconciliation.
- **what I did:** Wrote 8 SQL checks (duplicates, nulls, negative weights, late updates) that run
  nightly and post failures to the team chat (user-stated 2026-11-29).
- **result:** Reconciliation errors went from about 30 per month to 2 (user-stated 2026-11-29).
- **stack:** SQL, PostgreSQL, Python
- **tags:** data-quality, automation

# Business Intern, Contoso Retail

- **org:** Contoso Retail
- **location:** Lisbon, Portugal
- **period:** jul 2024 – dec 2024

## INT-CONTOSO-01 — Store sales analysis

- **period:** jul 2024 – dec 2024 (user-stated 2026-11-29)
- **what happened:** Managers of 40 stores had no common view of weekly sales.
- **what I did:** Built an Excel and Power Query model that merged the 40 store files and ranked
  stores by sales per square metre (user-stated 2026-11-29).
- **result:** Used in the monthly regional meeting; preparation time fell from 2 days to half a
  day (user-stated 2026-11-29).
- **stack:** Excel, Power Query
- **tags:** analytics, retail, stakeholders

# Education

- BSc Economics, University of Lisbon, sep 2020 – jun 2024
- Languages: Portuguese (native), English (fluent), Spanish (intermediate)
