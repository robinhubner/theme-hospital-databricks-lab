# Team Patient Flow

You run the emergency departments. Patients wait, some give up and walk out, and the board wants to know how bad it is. The ED tracking data is precise, but it speaks UTC and codes.

| | |
|---|---|
| **Data** | `theme_hospital.patient_flow`: `pf_ed_visit`, `pf_ed_visit_v1` |
| **Domain** | Discover > Theme Hospital > Patient Flow |
| **Handbook** | Emergency Department Patient Flow Standard, below |

## Questions for Genie One

1. What was the median door-to-provider time in our emergency departments in October 2026?
2. Which site had the highest left-without-being-seen rate in 2026?
3. What is the busiest hour of the day in our emergency departments?

## How to work (25 minutes)

**1. Baseline (3 min).** One person opens Genie One from the apps switcher (grid icon, top right), starts a new chat
and asks the three questions exactly as written. Note the answers.

**2. Build the context (15 min).** Split into three groups, A, B and C.

- **A. Descriptions:** In Catalog Explorer, open each of your tables. Use AI generate for the table and column
  descriptions, then correct them with part 1 of the handbook: units, codes and what to exclude.
- **B. Pages:** Go to Discover > Theme Hospital > Patient Flow > New Page. Create one Page for each definition in
  part 2 of the handbook: Door-to-provider time, Left without being seen (LWBS) rate, ED arrival times and time zones. Add the words people use for it and link your official tables.
- **C. Certify and connect:** In Catalog Explorer, open each table, click the kebab menu (⋮) > Assign certification and
  choose Certified for `pf_ed_visit` and Deprecated for `pf_ed_visit_v1`. Then run the SQL from part 3
  of the handbook in the SQL editor.

**3. Prove it (5 min).** Someone else starts a new Genie One chat and asks the same questions. Compare the answers and
look at the sources Genie used. Genie One remembers each user's earlier chats, which is why a different person asks.

**Bonus:** Ask Genie Code to build a metric view for your main KPI from your definitions, then certify it.

---

## Emergency Department Patient Flow Standard

*Emergency Services | Standard ED-1, rev. 2026 | Owner: Andre Holloway, VP Emergency Services*

Long queues in the emergency department (ED) cost lives, reputation and revenue. This standard defines how we measure patient flow in our nine EDs. Data lives in schema patient_flow.

### Part 1: Data dictionary (group A)

**All tables:** Site **F99 (TRAINING SANDBOX)** is an IT test site that exists in every source system. It is not a real site: exclude F99 from every report and KPI.

#### Tables

| Table | Content |
|---|---|
| pf_ed_visit | One row per ED visit: site, arrival, triage level, first provider contact, departure, disposition. Sites without an ED have no rows. |
| pf_ed_visit_v1 | Copy from the retired ED tracking board, frozen on 30 June 2026. Do not use it. |

#### Columns

**pf_ed_visit**

| Column | Hint |
|---|---|
| visit_id | ED visit ID |
| fac_id | Site, joins staffing.wf_facility. F99 contains synthetic test visits. |
| arr_ts | Arrival time, in UTC |
| triage_cd | Triage level, codes below. 1 is the most urgent. |
| prov_ts | Time first seen by a provider, in UTC. Empty for LWBS visits. |
| dep_ts | Departure time, in UTC |
| disp_cd | Disposition, codes below |

#### Triage level (triage_cd), Emergency Severity Index

| Level | Meaning |
|---|---|
| 1 | Resuscitation: immediate, life-threatening (MOST urgent) |
| 2 | Emergent |
| 3 | Urgent |
| 4 | Less urgent |
| 5 | Non-urgent (LEAST urgent) |

#### Disposition (disp_cd)

| Code | Meaning |
|---|---|
| DIS | Discharged home |
| ADM | Admitted to an inpatient ward |
| TRF | Transferred to another hospital |
| AMA | Left against medical advice, after being seen |
| LWBS | Left without being seen: the patient gave up waiting. prov_ts is empty. |

### Part 2: Definitions (group B, one Page each)

#### Door-to-provider time

Minutes from arrival (arr_ts) to first provider contact (prov_ts). We report the **median**, never the average: a few boarding and documentation cases of 5+ hours distort the average. LWBS visits have no provider time and are excluded. Length of stay (arr_ts to dep_ts) is a different KPI.

#### Left without being seen (LWBS) rate

LWBS visits divided by all ED visits at the site in the period. Compare sites by rate, never by count: large EDs have more visits. Target: below 2 percent. Colleagues also say 'walkouts'.

#### ED arrival times and time zones

All timestamps are stored in **UTC**. Our sites are on US Eastern time, so convert with from_utc_timestamp(arr_ts, 'America/New_York') before you assign a visit to a day, month or hour of the day.

The **busiest hour** is the local (Eastern) hour of the day with the most arrivals.

### Part 3: Relationships (group C)

pf_ed_visit.fac_id joins staffing.wf_facility.fac_id for site names and states.

Add them as foreign keys in the SQL editor:

```sql
ALTER TABLE theme_hospital.patient_flow.pf_ed_visit
  ADD CONSTRAINT pf_ed_visit_facility_fk FOREIGN KEY (fac_id)
  REFERENCES theme_hospital.staffing.wf_facility (fac_id);
```
