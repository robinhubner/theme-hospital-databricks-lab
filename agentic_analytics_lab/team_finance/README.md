# Team Finance

You balance the budget. Training costs money, and the CFO wants to know where it goes. The ledger is accurate, but it counts in cents and in fiscal years that start in July.

| | |
|---|---|
| **Data** | `theme_hospital.finance`: `fn_spend`, `fn_budget`, `fn_budget_draft` |
| **Domain** | Discover > Theme Hospital > Finance |
| **Handbook** | Finance Glossary: Training and Education Spend, below |

## Questions for Genie One

1. What was our total training spend in FY26?
2. Which sites exceeded their FY26 training budget?
3. How much did we spend on training travel in Q1 FY27?

## How to work (25 minutes)

**1. Baseline (3 min).** One person opens Genie One from the apps switcher (grid icon, top right), starts a new chat
and asks the three questions exactly as written. Note the answers.

**2. Build the context (15 min).** Split into three groups, A, B and C.

- **A. Descriptions:** In Catalog Explorer, open each of your tables. Use AI generate for the table and column
  descriptions, then correct them with part 1 of the handbook: units, codes and what to exclude.
- **B. Pages:** Go to Discover > Theme Hospital > Finance > New Page. Create one Page for each definition in
  part 2 of the handbook: Fiscal year and quarters, Training spend, Over budget. Add the words people use for it and link your official tables.
- **C. Certify and connect:** In Catalog Explorer, open each table, click the kebab menu (⋮) > Assign certification and
  choose Certified for `fn_spend` and `fn_budget` and Deprecated for `fn_budget_draft`. Then run the SQL from part 3
  of the handbook in the SQL editor.

**3. Prove it (5 min).** Someone else starts a new Genie One chat and asks the same questions. Compare the answers and
look at the sources Genie used. Genie One remembers each user's earlier chats, which is why a different person asks.

**Bonus:** Ask Genie Code to build a metric view for your main KPI from your definitions, then certify it.

---

## Finance Glossary: Training and Education Spend

*Finance and Controlling | Glossary FIN-12, FY26 edition | Owner: Samuel Brennan, Controller*

This glossary defines how Finance reports training and education spend. Data lives in schema finance.

### Part 1: Data dictionary (group A)

**All tables:** Site **F99 (TRAINING SANDBOX)** is an IT test site that exists in every source system. It is not a real site: exclude F99 from every report and KPI.

#### Tables

| Table | Content |
|---|---|
| fn_spend | General ledger postings: site, posting date, GL account, vendor, amount. |
| fn_budget | Approved annual budget per site, fiscal year and category. |
| fn_budget_draft | Draft budget from the planning round before the cuts. Never approved. Do not use it. |

#### Columns

**fn_spend**

| Column | Hint |
|---|---|
| txn_id | Ledger posting ID |
| fac_id | Site, joins staffing.wf_facility |
| post_dt | Posting date. Our fiscal year starts on 1 July. |
| gl_cd | GL account, codes below |
| vnd_nm | Vendor name |
| amt | Amount in US cents (divide by 100). Negative amounts are vendor rebates and reduce spend. |

**fn_budget**

| Column | Hint |
|---|---|
| fac_id | Site, joins staffing.wf_facility |
| fy_nbr | Fiscal year: 2026 = FY26 |
| cat_cd | Budget category: TRN = training |
| bud_amt | Approved budget in US dollars |

#### GL accounts (gl_cd)

| GL | Meaning | Training spend? |
|---|---|---|
| 6100 | Learning platforms and course licences | Yes |
| 6110 | CE reimbursements to staff | Yes |
| 6120 | Training travel | Yes |
| 6200 | Office supplies | No |
| 9900 | Intercompany allocation from Shared Services | No, internal transfer, always excluded |

### Part 2: Definitions (group B, one Page each)

#### Fiscal year and quarters

Our fiscal year starts on **1 July**. 'This year' in Finance always means the fiscal year.

| Period | Dates |
|---|---|
| FY26 (fy_nbr 2026) | 1 July 2025 to 30 June 2026 |
| FY27 (fy_nbr 2027) | 1 July 2026 to 30 June 2027 |
| Q1 FY27 | July to September 2026 |
| Q2 FY27 | October to December 2026 |
| Q3 FY27 | January to March 2027 |
| Q4 FY27 | April to June 2027 |

#### Training spend

SUM of amt for GL 6100, 6110 and 6120, net: vendor rebates reduce spend. Amounts are in cents, so divide by 100 for dollars. GL 6200 and 9900 are never training spend.

#### Over budget

A site is over budget when its training spend in a fiscal year is higher than its approved TRN budget for that fiscal year in fn_budget. Never use the draft budget.

### Part 3: Relationships (group C)

fn_spend.fac_id and fn_budget.fac_id join staffing.wf_facility.fac_id for site names.

Add them as foreign keys in the SQL editor:

```sql
ALTER TABLE theme_hospital.finance.fn_spend
  ADD CONSTRAINT fn_spend_facility_fk FOREIGN KEY (fac_id)
  REFERENCES theme_hospital.staffing.wf_facility (fac_id);
ALTER TABLE theme_hospital.finance.fn_budget
  ADD CONSTRAINT fn_budget_facility_fk FOREIGN KEY (fac_id)
  REFERENCES theme_hospital.staffing.wf_facility (fac_id);
```
