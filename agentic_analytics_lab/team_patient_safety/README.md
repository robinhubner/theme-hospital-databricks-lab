# Team Patient Safety

You run patient safety. The board reviews falls every quarter, and the raw incident data makes big hospitals look dangerous.

| | |
|---|---|
| **Data** | `theme_hospital.safety`: `ps_event`, `ps_census`, `ps_event_raw` |
| **Domain** | Discover > Theme Hospital > Patient Safety |
| **Handbook** | Patient Safety and Quality Manual, below |

## Questions for Genie One

1. Which site had the highest fall rate in 2026?
2. What was the network-wide fall rate in 2026?
3. How many falls with harm did we have in 2026?

## How to work (25 minutes)

**1. Baseline (3 min).** One person opens Genie One from the apps switcher (grid icon, top right), starts a new chat
and asks the three questions exactly as written. Note the answers.

**2. Build the context (15 min).** Split into three groups, A, B and C.

- **A. Descriptions:** In Catalog Explorer, open each of your tables. Use AI generate for the table and column
  descriptions, then correct them with part 1 of the handbook: units, codes and what to exclude.
- **B. Pages:** Go to Discover > Theme Hospital > Patient Safety > New Page. Create one Page for each definition in
  part 2 of the handbook: Fall rate, Fall with harm. Add the words people use for it and link your official tables.
- **C. Certify and connect:** In Catalog Explorer, open each table, click the kebab menu (⋮) > Assign certification and
  choose Certified for `ps_event` and `ps_census` and Deprecated for `ps_event_raw`. Then run the SQL from part 3
  of the handbook in the SQL editor.

**3. Prove it (5 min).** Someone else starts a new Genie One chat and asks the same questions. Compare the answers and
look at the sources Genie used. Genie One remembers each user's earlier chats, which is why a different person asks.

**Bonus:** Ask Genie Code to build a metric view for your main KPI from your definitions, then certify it.

---

## Patient Safety and Quality Manual

*Quality and Patient Safety | Manual QPS-2, rev. 4 | Owner: Elena Castillo, Chief Quality Officer*

Staff report every safety event in the incident system. This manual defines our patient safety KPIs, which are reported to the Board each quarter. Data lives in schema safety.

### Part 1: Data dictionary (group A)

**All tables:** Site **F99 (TRAINING SANDBOX)** is an IT test site that exists in every source system. It is not a real site: exclude F99 from every report and KPI.

#### Tables

| Table | Content |
|---|---|
| ps_event | One row per confirmed safety event: site, department, date, event type, severity level. |
| ps_census | Patient days per site and month. |
| ps_event_raw | Raw incident feed before review: duplicates and unconfirmed reports. Do not use it. |

#### Columns

**ps_event**

| Column | Hint |
|---|---|
| evt_id | Safety event ID |
| fac_id | Site, joins staffing.wf_facility. F99 contains automated test incidents. |
| dept_cd | Department, same codes as staffing.wf_staff.dept_cd |
| evt_dt | Event date |
| evt_typ | Event type, codes below |
| sev_lvl | Severity, codes below. 0 is a near miss, not an event. |

**ps_census**

| Column | Hint |
|---|---|
| fac_id | Site, joins staffing.wf_facility |
| mth_key | Month as YYYYMM. Census data is loaded monthly; the latest complete month is October 2026. |
| pt_days | Patient days in the month: one patient in a bed for one day = 1 patient day |

#### Event type (evt_typ)

| Code | Meaning |
|---|---|
| FALL | Patient fall |
| MED | Medication event |
| PRS | Pressure injury |
| INF | Healthcare-associated infection |

#### Severity level (sev_lvl)

| Level | Meaning | Counts as an event? | Harm? |
|---|---|---|---|
| 0 | Near miss: caught before it reached the patient | No, tracked separately | No |
| 1 | Reached the patient, no harm | Yes | No |
| 2 | Minor harm | Yes | Yes |
| 3 | Major harm | Yes | Yes |
| 4 | Death | Yes | Yes |

### Part 2: Definitions (group B, one Page each)

#### Fall rate

Falls that reached the patient (evt_typ FALL and sev_lvl 1 or higher) per **1,000 patient days**. Never compare raw fall counts between sites: large hospitals have more patients and therefore more falls.

The **network-wide** fall rate is all qualifying falls divided by all patient days, times 1,000. It is not an average of site rates. The national benchmark for acute care is about 3.5.

'2026' means January to October 2026, the latest complete census month.

How our analysts calculate the fall rate per site:

```sql
-- aggregate falls and patient days separately, then divide
SELECT e.fac_id, ROUND(1000.0 * e.falls / c.pt_days, 2) AS fall_rate
FROM (SELECT fac_id, COUNT(*) AS falls FROM safety.ps_event WHERE evt_typ = 'FALL' AND sev_lvl >= 1
        AND evt_dt BETWEEN DATE '2026-01-01' AND DATE '2026-10-31' GROUP BY fac_id) e
JOIN (SELECT fac_id, SUM(pt_days) AS pt_days FROM safety.ps_census
        WHERE mth_key BETWEEN 202601 AND 202610 GROUP BY fac_id) c ON e.fac_id = c.fac_id
WHERE e.fac_id <> 'F99'
```

#### Fall with harm

A fall with sev_lvl 2 or higher. Colleagues also say 'injury fall'.

### Part 3: Relationships (group C)

ps_event.fac_id and ps_census.fac_id join staffing.wf_facility.fac_id.

Add them as foreign keys in the SQL editor:

```sql
ALTER TABLE theme_hospital.safety.ps_event
  ADD CONSTRAINT ps_event_facility_fk FOREIGN KEY (fac_id)
  REFERENCES theme_hospital.staffing.wf_facility (fac_id);
ALTER TABLE theme_hospital.safety.ps_census
  ADD CONSTRAINT ps_census_facility_fk FOREIGN KEY (fac_id)
  REFERENCES theme_hospital.staffing.wf_facility (fac_id);
```
