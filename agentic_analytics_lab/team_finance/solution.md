# Team Finance: solution (facilitators)

Computed from the generated data (seed 42, data cut-off 15 November 2026). Accept small rounding differences.

| # | Question | Correct answer | Typical wrong answer | Fixed by |
|---|---|---|---|---|
| FI1 | What was our total training spend in FY26? | **$654,142** | 73,536,389 | Page 'Fiscal year and quarters' + amt and gl_cd descriptions |
| FI2 | Which sites exceeded their FY26 training budget? | **F04 (118.5 %), F08 (112.1 %), F12 (111.6 %)** | 12 rows: F01, F02, F03, F04, F05, F06, F07, F08, F09, F10, F11, F12 | Page 'Over budget' + certification (draft deprecated) |
| FI3 | How much did we spend on training travel in Q1 FY27? | **$32,292** | 3,489,412 | Page 'Fiscal year and quarters' + gl_cd description |

## Answers in detail

### FI1: What was our total training spend in FY26?

| training_spend_usd |
|---|
| 654,142 |

Why the baseline goes wrong: Calendar year instead of fiscal year, cents instead of dollars, all GL accounts.

Official SQL:

```sql
SELECT ROUND(SUM(amt) / 100.0, 0) AS training_spend_usd FROM finance.fn_spend
WHERE gl_cd IN ('6100','6110','6120') AND fac_id <> 'F99' AND post_dt BETWEEN DATE '2025-07-01' AND DATE '2026-06-30'
```

Typical wrong SQL:

```sql
SELECT SUM(amt) FROM finance.fn_spend WHERE YEAR(post_dt) = 2026
```

### FI2: Which sites exceeded their FY26 training budget?

| fac_id | fac_nm | spend_usd | budget_usd | pct_of_budget |
|---|---|---|---|---|
| F04 | Theme Hospital Greensboro Regional | 107,828 | 91,000 | 118.5 |
| F08 | Theme Hospital Spartanburg Family | 43,713 | 39,000 | 112.1 |
| F12 | Theme Hospital Richmond Senior Care | 40,618 | 36,400 | 111.6 |

Why the baseline goes wrong: Compares cents with dollars (every site looks over budget) or uses the draft budget (no site looks over budget).

Official SQL:

```sql
SELECT s.fac_id, f.fac_nm, ROUND(s.spend, 0) AS spend_usd, b.bud_amt AS budget_usd,
       ROUND(100.0 * s.spend / b.bud_amt, 1) AS pct_of_budget
FROM (SELECT fac_id, SUM(amt) / 100.0 AS spend FROM finance.fn_spend
      WHERE gl_cd IN ('6100','6110','6120') AND post_dt BETWEEN DATE '2025-07-01' AND DATE '2026-06-30' GROUP BY fac_id) s
JOIN finance.fn_budget b ON s.fac_id = b.fac_id AND b.fy_nbr = 2026 AND b.cat_cd = 'TRN'
JOIN staffing.wf_facility f ON s.fac_id = f.fac_id
WHERE s.spend > b.bud_amt ORDER BY pct_of_budget DESC
```

Typical wrong SQL:

```sql
SELECT s.fac_id FROM (SELECT fac_id, SUM(amt) AS spend FROM finance.fn_spend WHERE YEAR(post_dt) = 2026 GROUP BY fac_id) s
JOIN finance.fn_budget b ON s.fac_id = b.fac_id AND b.fy_nbr = 2026 WHERE s.spend > b.bud_amt ORDER BY s.fac_id
```

### FI3: How much did we spend on training travel in Q1 FY27?

| training_travel_usd |
|---|
| 32,292 |

Why the baseline goes wrong: Reads Q1 as January to March and forgets the cents.

Official SQL:

```sql
SELECT ROUND(SUM(amt) / 100.0, 0) AS training_travel_usd FROM finance.fn_spend
WHERE gl_cd = '6120' AND fac_id <> 'F99' AND post_dt BETWEEN DATE '2026-07-01' AND DATE '2026-09-30'
```

Typical wrong SQL:

```sql
SELECT SUM(amt) FROM finance.fn_spend WHERE gl_cd = '6120' AND post_dt BETWEEN DATE '2026-01-01' AND DATE '2026-03-31'
```

## Reference context

Apply it automatically with the job **Theme Hospital: apply reference solution** (`src/apply_solution`, parameter `teams = finance`), or by hand as below.

### Table descriptions

| Table | Description |
|---|---|
| `fn_spend` | Official general ledger postings of Theme Hospital sites (from January 2025). Amounts in US cents. Training spend = GL 6100, 6110 and 6120, net of rebates. |
| `fn_budget` | Approved annual budgets per site, fiscal year and category (TRN = training), in US dollars. Fiscal year starts 1 July: fy_nbr 2026 = FY26 = 1 July 2025 to 30 June 2026. |
| `fn_budget_draft` | DEPRECATED. Draft budget from the planning round before the cuts; never approved. Do not use, use fn_budget. |

### Column descriptions

**fn_spend**

| Column | Description |
|---|---|
| `txn_id` | Ledger posting ID |
| `fac_id` | Site; joins staffing.wf_facility.fac_id |
| `post_dt` | Posting date. Fiscal year starts 1 July (FY26 = 1 Jul 2025 to 30 Jun 2026; Q1 FY27 = Jul to Sep 2026). |
| `gl_cd` | GL account: 6100 learning platforms and course licences, 6110 CE reimbursement, 6120 training travel (these three = training spend); 6200 office supplies and 9900 intercompany allocation are never training spend. |
| `vnd_nm` | Vendor name |
| `amt` | Amount in US CENTS (divide by 100 for dollars). Negative amounts are vendor rebates and reduce spend. |

**fn_budget**

| Column | Description |
|---|---|
| `fac_id` | Site; joins staffing.wf_facility.fac_id |
| `fy_nbr` | Fiscal year: 2026 = FY26 (1 Jul 2025 to 30 Jun 2026), 2027 = FY27 |
| `cat_cd` | Budget category: TRN = training |
| `bud_amt` | Approved budget in US dollars |

### Pages (domain Theme Hospital > Finance)

#### Fiscal year and quarters

*Theme Hospital's fiscal year starts on 1 July.*  
Synonyms: fiscal year, FY, FY26, FY27, fiscal quarter, Q1, this year  
Linked tables: fn_spend, fn_budget

The fiscal year starts on **1 July**. FY26 = 1 July 2025 to 30 June 2026 (`fy_nbr = 2026`).

| Quarter | Months |
|---|---|
| Q1 | July to September |
| Q2 | October to December |
| Q3 | January to March |
| Q4 | April to June |

So Q1 FY27 = July to September 2026. 'This year' in Finance always means the fiscal year.

#### Training spend

*Which ledger postings count as training and education spend.*  
Synonyms: training spend, training cost, education spend, training travel, L&D spend  
Linked tables: fn_spend

**Training spend** = `SUM(amt) / 100` (amounts are in **cents**) for GL **6100** (platforms and licences), **6110** (CE reimbursement) and **6120** (training travel). Negative postings are vendor rebates and reduce spend. GL 6200 and 9900 are never training spend.

#### Over budget

*When a site is over its training budget.*  
Synonyms: over budget, budget overrun, exceeded budget, budget variance  
Linked tables: fn_spend, fn_budget

A site is **over budget** when its training spend in a fiscal year is higher than its approved budget in `fn_budget` (`cat_cd = 'TRN'`, same `fy_nbr`). `bud_amt` is in dollars, `fn_spend.amt` in cents. Never use the draft table `fn_budget_draft`.

### Certification and keys

```sql
-- 1) Certify the official tables, deprecate the stale one
SET TAG ON TABLE theme_hospital.finance.fn_spend `system.certification_status` = `certified`;
SET TAG ON TABLE theme_hospital.finance.fn_budget `system.certification_status` = `certified`;
SET TAG ON TABLE theme_hospital.finance.fn_budget_draft `system.certification_status` = `deprecated`;
-- 2) Tell Genie how the tables join (foreign keys)
ALTER TABLE theme_hospital.finance.fn_spend
  ADD CONSTRAINT fn_spend_facility_fk FOREIGN KEY (fac_id)
  REFERENCES theme_hospital.staffing.wf_facility (fac_id);
ALTER TABLE theme_hospital.finance.fn_budget
  ADD CONSTRAINT fn_budget_facility_fk FOREIGN KEY (fac_id)
  REFERENCES theme_hospital.staffing.wf_facility (fac_id);
```
