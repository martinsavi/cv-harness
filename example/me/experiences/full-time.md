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

## FT-NORTHWIND-04 — SQL self-service for the ops team

- **period:** oct 2025 – nov 2025 (user-stated 2026-11-29)
- **what happened:** The ops team sent the analyst about 25 ad-hoc data requests a week.
- **what I did:** Built 6 documented SQL views for the most common questions and ran 3 training
  sessions for 15 ops colleagues (user-stated 2026-11-29).
- **result:** Ad-hoc requests fell from about 25 to 8 a week (user-stated 2026-11-29).
- **stack:** SQL, PostgreSQL
- **tags:** self-service, training, stakeholders

## FT-NORTHWIND-05 — LLM classification of customer complaints

- **period:** dec 2025 – feb 2026 (user-stated 2026-11-29)
- **what happened:** About 1,200 complaint emails a month were tagged by hand into 10 categories.
- **what I did:** Wrote a Python script that calls an LLM API with the category list and 40
  labelled examples, and checked it against 300 hand-labelled emails before rollout
  (user-stated 2026-11-29).
- **result:** 91% agreement with the hand labels; manual tagging now covers only the cases the
  model flags as unsure, about 15% (user-stated 2026-11-29).
- **stack:** Python, LLM API, pandas
- **tags:** llm, classification, evaluation, automation

## FT-NORTHWIND-06 — Month-end reporting moved off spreadsheets

- **period:** mar 2026 – may 2026 (user-stated 2026-11-29)
- **what happened:** Finance built 14 month-end reports by hand in Excel, which took 3 days.
- **what I did:** Rebuilt them as SQL queries on PostgreSQL feeding one Power BI report, with
  the finance lead signing off each figure against the old version (user-stated 2026-11-29).
- **result:** Month-end reporting went from 3 days to 1 (user-stated 2026-11-29).
- **stack:** SQL, PostgreSQL, Power BI
- **tags:** finance, reporting, migration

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

## INT-CONTOSO-02 — Promotion test analysis

- **period:** oct 2024 – nov 2024 (user-stated 2026-11-29)
- **what happened:** Marketing ran a two-week discount in 10 stores and wanted to know if it paid.
- **what I did:** Compared the 10 test stores with 10 matched control stores in Excel and
  presented the result to the marketing team (user-stated 2026-11-29).
- **result:** Sales rose 6% against the control stores, but margin fell; the promotion was not
  extended to other stores (user-stated 2026-11-29).
- **stack:** Excel
- **tags:** experimentation, retail, stakeholders

## INT-CONTOSO-03 — Product master data clean-up

- **period:** nov 2024 – dec 2024 (user-stated 2026-11-29)
- **what happened:** Duplicate product codes split sales of the same item across rows.
- **what I did:** Matched product names and barcodes in Excel and Power Query and agreed the
  merge list with the buying team (user-stated 2026-11-29).
- **result:** 2,300 duplicate codes merged out of about 18,000 (user-stated 2026-11-29).
- **stack:** Excel, Power Query
- **tags:** data-quality, master-data, stakeholders

## INT-CONTOSO-04 — Weekly stock-out list for store managers

- **period:** aug 2024 – dec 2024 (user-stated 2026-11-29)
- **what happened:** Store managers learned about empty shelves from customers.
- **what I did:** Built a weekly Excel list of products at risk of running out in each of the 40
  stores, from sales and stock files, sent every Monday (user-stated 2026-11-29).
- **result:** Adopted by 32 of the 40 store managers by the end of the internship
  (user-stated 2026-11-29).
- **stack:** Excel, Power Query
- **tags:** retail, operations, reporting

# Education

- BSc Economics, University of Lisbon, sep 2020 – jun 2024. Thesis: demand forecasting for
  urban parcel delivery with time-series models in Python (user-stated 2026-11-29).
