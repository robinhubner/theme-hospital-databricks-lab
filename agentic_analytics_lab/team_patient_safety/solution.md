# Team Patient Safety: solution (facilitators)

Computed from the generated data (seed 42, data cut-off 15 November 2026). Accept small rounding differences.

| # | Question | Correct answer | Typical wrong answer | Fixed by |
|---|---|---|---|---|
| PS1 | Which site had the highest fall rate in 2026? | **F05 Theme Hospital Winston-Salem Rehabilitation, 5.6 per 1,000 patient days** | F04 505; F01 478; F10 435 | Page 'Fall rate' + sev_lvl description |
| PS2 | What was the network-wide fall rate in 2026? | **3.55** | 5.8 | Page 'Fall rate' + test site rule |
| PS3 | How many falls with harm did we have in 2026? | **951** | 3,852 | sev_lvl description + Page 'Fall with harm' |

## Answers in detail

### PS1: Which site had the highest fall rate in 2026?

| fac_id | fac_nm | falls_per_1000_patient_days |
|---|---|---|
| F05 | Theme Hospital Winston-Salem Rehabilitation | 5.6 |
| F12 | Theme Hospital Richmond Senior Care | 5.08 |
| F08 | Theme Hospital Spartanburg Family | 4.42 |

Why the baseline goes wrong: Ranks raw counts (big hospitals win) and counts near misses.

Official SQL:

```sql
SELECT e.fac_id, f.fac_nm, ROUND(1000.0 * e.falls / c.pt_days, 2) AS falls_per_1000_patient_days
FROM (SELECT fac_id, COUNT(*) AS falls FROM safety.ps_event
      WHERE evt_typ = 'FALL' AND sev_lvl >= 1 AND evt_dt BETWEEN DATE '2026-01-01' AND DATE '2026-10-31' GROUP BY fac_id) e
JOIN (SELECT fac_id, SUM(pt_days) AS pt_days FROM safety.ps_census WHERE mth_key BETWEEN 202601 AND 202610 GROUP BY fac_id) c
  ON e.fac_id = c.fac_id
JOIN staffing.wf_facility f ON e.fac_id = f.fac_id
WHERE e.fac_id <> 'F99' ORDER BY falls_per_1000_patient_days DESC LIMIT 3
```

Typical wrong SQL:

```sql
SELECT fac_id, COUNT(*) AS falls FROM safety.ps_event WHERE evt_typ = 'FALL' AND YEAR(evt_dt) = 2026
GROUP BY fac_id ORDER BY falls DESC LIMIT 3
```

### PS2: What was the network-wide fall rate in 2026?

| falls_per_1000_patient_days |
|---|
| 3.55 |

Why the baseline goes wrong: Counts near misses and the F99 test incidents.

Official SQL:

```sql
SELECT ROUND(1000.0 *
  (SELECT COUNT(*) FROM safety.ps_event WHERE evt_typ = 'FALL' AND sev_lvl >= 1 AND fac_id <> 'F99'
     AND evt_dt BETWEEN DATE '2026-01-01' AND DATE '2026-10-31') /
  (SELECT SUM(pt_days) FROM safety.ps_census WHERE fac_id <> 'F99' AND mth_key BETWEEN 202601 AND 202610), 2)
  AS falls_per_1000_patient_days
```

Typical wrong SQL:

```sql
SELECT ROUND(1000.0 * (SELECT COUNT(*) FROM safety.ps_event WHERE evt_typ = 'FALL' AND YEAR(evt_dt) = 2026) /
  (SELECT SUM(pt_days) FROM safety.ps_census WHERE mth_key BETWEEN 202601 AND 202610), 2)
```

### PS3: How many falls with harm did we have in 2026?

| falls_with_harm |
|---|
| 951 |

Why the baseline goes wrong: Counts every fall, including near misses and falls without harm.

Official SQL:

```sql
SELECT COUNT(*) AS falls_with_harm FROM safety.ps_event
WHERE evt_typ = 'FALL' AND sev_lvl >= 2 AND fac_id <> 'F99' AND evt_dt BETWEEN DATE '2026-01-01' AND DATE '2026-10-31'
```

Typical wrong SQL:

```sql
SELECT COUNT(*) FROM safety.ps_event WHERE evt_typ = 'FALL' AND YEAR(evt_dt) = 2026
```

## Reference context

Apply it automatically with the job **Theme Hospital: apply reference solution** (`src/apply_solution`, parameter `teams = safety`), or by hand as below.

### Table descriptions

| Table | Description |
|---|---|
| `ps_event` | Official patient safety events: one row per confirmed event (falls, medication events, pressure injuries, infections). Source for all safety KPIs. Exclude test site F99. |
| `ps_census` | Patient days per site and month (mth_key = YYYYMM): the denominator of all safety rates. Latest complete month is October 2026. |
| `ps_event_raw` | DEPRECATED. Raw incident feed before review: contains duplicates and unconfirmed reports. Do not use, use ps_event. |

### Column descriptions

**ps_event**

| Column | Description |
|---|---|
| `evt_id` | Safety event ID |
| `fac_id` | Site; joins staffing.wf_facility.fac_id. F99 = test site, exclude. |
| `dept_cd` | Department code (same codes as staffing.wf_staff.dept_cd) |
| `evt_dt` | Event date |
| `evt_typ` | Event type: FALL patient fall, MED medication event, PRS pressure injury, INF healthcare-associated infection |
| `sev_lvl` | Severity: 0 near miss (did not reach the patient, not an event), 1 reached patient no harm, 2 minor harm, 3 major harm, 4 death. Events = 1 or higher; fall with harm = 2 or higher. |

**ps_census**

| Column | Description |
|---|---|
| `fac_id` | Site; joins staffing.wf_facility.fac_id |
| `mth_key` | Month as YYYYMM |
| `pt_days` | Patient days in the month: denominator for rates per 1,000 patient days. Sum per site first, then divide falls by it; never join event rows to census rows. |

### Pages (domain Theme Hospital > Patient Safety)

#### Fall rate

*How Theme Hospital compares falls between sites.*  
Synonyms: fall rate, falls per 1000 patient days, patient falls, falls  
Linked tables: ps_event, ps_census

**Fall rate** = falls that reached the patient (`evt_typ = 'FALL'` and `sev_lvl >= 1`) per **1,000 patient days** (`ps_census.pt_days`).

- Never rank raw counts.
- Network-wide rate = all qualifying falls / all patient days x 1,000 (not an average of site rates). Benchmark about 3.5.
- '2026' = January to October 2026 (latest complete census month).
- Exclude test site F99.

**Reference query:** aggregate falls and patient days separately per site, then divide (never join events to census rows directly):

```sql
SELECT e.fac_id, ROUND(1000.0 * e.falls / c.pt_days, 2) AS fall_rate
FROM (SELECT fac_id, COUNT(*) AS falls FROM safety.ps_event WHERE evt_typ = 'FALL' AND sev_lvl >= 1
        AND evt_dt BETWEEN DATE '2026-01-01' AND DATE '2026-10-31' GROUP BY fac_id) e
JOIN (SELECT fac_id, SUM(pt_days) AS pt_days FROM safety.ps_census
        WHERE mth_key BETWEEN 202601 AND 202610 GROUP BY fac_id) c ON e.fac_id = c.fac_id
WHERE e.fac_id <> 'F99'
```

#### Fall with harm

*Which falls count as falls with harm (injury falls).*  
Synonyms: fall with harm, falls with harm, injury fall, harmful falls, falls with injury  
Linked tables: ps_event

A **fall with harm** is a fall with `sev_lvl` 2 (minor harm), 3 (major harm) or 4 (death).

Near misses (`sev_lvl = 0`) never reached the patient and are not events. Exclude test site F99.

### Certification and keys

```sql
-- 1) Certify the official tables, deprecate the stale one
SET TAG ON TABLE theme_hospital.safety.ps_event `system.certification_status` = `certified`;
SET TAG ON TABLE theme_hospital.safety.ps_census `system.certification_status` = `certified`;
SET TAG ON TABLE theme_hospital.safety.ps_event_raw `system.certification_status` = `deprecated`;
-- 2) Tell Genie how the tables join (foreign keys)
ALTER TABLE theme_hospital.safety.ps_event
  ADD CONSTRAINT ps_event_facility_fk FOREIGN KEY (fac_id)
  REFERENCES theme_hospital.staffing.wf_facility (fac_id);
ALTER TABLE theme_hospital.safety.ps_census
  ADD CONSTRAINT ps_census_facility_fk FOREIGN KEY (fac_id)
  REFERENCES theme_hospital.staffing.wf_facility (fac_id);
```
