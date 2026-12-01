# Team Patient Flow: solution (facilitators)

Computed from the generated data (seed 42, data cut-off 15 November 2026). Accept small rounding differences.

| # | Question | Correct answer | Typical wrong answer | Fixed by |
|---|---|---|---|---|
| PF1 | What was the median door-to-provider time in our emergency departments in October 2026? | **24 min** | 229.04 | Page 'Door-to-provider time' + timestamp descriptions |
| PF2 | Which site had the highest left-without-being-seen rate in 2026? | **F08 Theme Hospital Spartanburg Family, 8.6 %** | F01 587; F04 531; F08 355 | Page 'LWBS rate' + disp_cd description |
| PF3 | What is the busiest hour of the day in our emergency departments? | **11:00 local time (18,175 arrivals)** | 15 18,217; 16 16,381; 14 14,339 | arr_ts description (UTC) + Page 'ED arrival times' |

## Answers in detail

### PF1: What was the median door-to-provider time in our emergency departments in October 2026?

| median_minutes |
|---|
| 24 |

Why the baseline goes wrong: Averages the length of stay (arrival to departure) instead of the median wait for a provider.

Official SQL:

```sql
SELECT percentile_cont(0.5) WITHIN GROUP (ORDER BY timestampdiff(MINUTE, arr_ts, prov_ts)) AS median_minutes
FROM patient_flow.pf_ed_visit
WHERE prov_ts IS NOT NULL AND fac_id <> 'F99'
  AND from_utc_timestamp(arr_ts, 'America/New_York') >= TIMESTAMP '2026-10-01 00:00:00'
  AND from_utc_timestamp(arr_ts, 'America/New_York') <  TIMESTAMP '2026-11-01 00:00:00'
```

Typical wrong SQL:

```sql
SELECT AVG(timestampdiff(MINUTE, arr_ts, dep_ts)) FROM patient_flow.pf_ed_visit
WHERE arr_ts >= TIMESTAMP '2026-10-01 00:00:00' AND arr_ts < TIMESTAMP '2026-11-01 00:00:00'
```

### PF2: Which site had the highest left-without-being-seen rate in 2026?

| fac_id | fac_nm | lwbs_pct |
|---|---|---|
| F08 | Theme Hospital Spartanburg Family | 8.6 |
| F11 | Theme Hospital Virginia Beach Medical | 4.5 |
| F04 | Theme Hospital Greensboro Regional | 3.99 |

Why the baseline goes wrong: Ranks by count, so the biggest ED wins.

Official SQL:

```sql
SELECT v.fac_id, f.fac_nm, ROUND(100.0 * SUM(CASE WHEN v.disp_cd = 'LWBS' THEN 1 ELSE 0 END) / COUNT(*), 2) AS lwbs_pct
FROM patient_flow.pf_ed_visit v JOIN staffing.wf_facility f ON v.fac_id = f.fac_id
WHERE v.fac_id <> 'F99' AND from_utc_timestamp(v.arr_ts, 'America/New_York') >= TIMESTAMP '2026-01-01 00:00:00'
GROUP BY v.fac_id, f.fac_nm ORDER BY lwbs_pct DESC LIMIT 3
```

Typical wrong SQL:

```sql
SELECT fac_id, COUNT(*) AS lwbs FROM patient_flow.pf_ed_visit WHERE disp_cd = 'LWBS' AND YEAR(arr_ts) = 2026
GROUP BY fac_id ORDER BY lwbs DESC LIMIT 3
```

### PF3: What is the busiest hour of the day in our emergency departments?

| local_hour | arrivals |
|---|---|
| 11 | 18,175 |
| 10 | 13,738 |
| 12 | 13,730 |

Why the baseline goes wrong: Reads UTC hours as local time, 4 to 5 hours too late.

Official SQL:

```sql
SELECT hour(from_utc_timestamp(arr_ts, 'America/New_York')) AS local_hour, COUNT(*) AS arrivals
FROM patient_flow.pf_ed_visit WHERE fac_id <> 'F99'
GROUP BY 1 ORDER BY arrivals DESC LIMIT 3
```

Typical wrong SQL:

```sql
SELECT hour(arr_ts) AS hr, COUNT(*) AS arrivals FROM patient_flow.pf_ed_visit GROUP BY 1 ORDER BY arrivals DESC LIMIT 3
```

## Reference context

Apply it automatically with the job **Theme Hospital: apply reference solution** (`src/apply_solution`, parameter `teams = patient_flow`), or by hand as below.

### Table descriptions

| Table | Description |
|---|---|
| `pf_ed_visit` | Official emergency department visits: one row per visit at the nine Theme Hospital EDs. All timestamps are UTC; convert to America/New_York for local dates, months and hours. Exclude test site F99. |
| `pf_ed_visit_v1` | DEPRECATED. Copy from the retired ED tracking board, frozen on 30 June 2026. Do not use, use pf_ed_visit. |

### Column descriptions

**pf_ed_visit**

| Column | Description |
|---|---|
| `visit_id` | ED visit ID |
| `fac_id` | Site; joins staffing.wf_facility.fac_id. F99 = test site, exclude. |
| `arr_ts` | Arrival time in UTC. Use from_utc_timestamp(arr_ts, 'America/New_York') for local day, month and hour. |
| `triage_cd` | Emergency Severity Index: 1 resuscitation (most urgent), 2 emergent, 3 urgent, 4 less urgent, 5 non-urgent (least urgent) |
| `prov_ts` | Time first seen by a provider, UTC. Empty for LWBS visits. Door-to-provider = prov_ts minus arr_ts (report the median). |
| `dep_ts` | Departure time, UTC. Length of stay = dep_ts minus arr_ts (not a wait time). |
| `disp_cd` | Disposition: DIS discharged, ADM admitted, TRF transferred, AMA left against medical advice after being seen, LWBS left without being seen (walkout). LWBS rate = LWBS visits / all visits. |

### Pages (domain Theme Hospital > Patient Flow)

#### Door-to-provider time

*How Theme Hospital measures the wait until a patient sees a provider in the ED.*  
Synonyms: door to provider, wait time, ED wait, time to provider, waiting time  
Linked tables: pf_ed_visit

**Door-to-provider time** = minutes from `arr_ts` to `prov_ts`.

- Report the **median**, never the average (boarding outliers of 5+ hours distort the average).
- Exclude LWBS visits (no `prov_ts`).
- Timestamps are UTC: assign months with `from_utc_timestamp(arr_ts, 'America/New_York')`.
- Length of stay (`dep_ts` minus `arr_ts`) is a different KPI.
- Exclude test site F99.

#### Left without being seen (LWBS) rate

*Share of ED patients who gave up waiting.*  
Synonyms: LWBS, left without being seen, walkouts, walk-out rate, LWBS rate  
Linked tables: pf_ed_visit

**LWBS rate** = visits with `disp_cd = 'LWBS'` / all ED visits at the site in the period.

Compare sites by **rate**, never by count. Target: below 2 percent. Use local (Eastern) dates. Exclude F99.

#### ED arrival times and time zones

*Why ED timestamps must be converted before grouping by hour or day.*  
Synonyms: busiest hour, peak hour, arrivals by hour, time zone, local time  
Linked tables: pf_ed_visit

All ED timestamps are stored in **UTC**. Theme Hospital sites are on US Eastern time.

Local hour = `hour(from_utc_timestamp(arr_ts, 'America/New_York'))`. The **busiest hour** is the local hour of the day with the most arrivals. Exclude test site F99.

### Certification and keys

```sql
-- 1) Certify the official tables, deprecate the stale one
SET TAG ON TABLE theme_hospital.patient_flow.pf_ed_visit `system.certification_status` = `certified`;
SET TAG ON TABLE theme_hospital.patient_flow.pf_ed_visit_v1 `system.certification_status` = `deprecated`;
-- 2) Tell Genie how the tables join (foreign keys)
ALTER TABLE theme_hospital.patient_flow.pf_ed_visit
  ADD CONSTRAINT pf_ed_visit_facility_fk FOREIGN KEY (fac_id)
  REFERENCES theme_hospital.staffing.wf_facility (fac_id);
```
