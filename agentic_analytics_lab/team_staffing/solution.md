# Team Staffing: solution (facilitators)

Computed from the generated data (seed 42, data cut-off 15 November 2026). Accept small rounding differences.

| # | Question | Correct answer | Typical wrong answer | Fixed by |
|---|---|---|---|---|
| ST1 | How many active clinicians do we have in North Carolina? | **966** | 1,345 | Column descriptions (status, role) + test site rule |
| ST2 | What is our total nursing FTE by state? | **NC 462.3; SC 224.6; VA 202.9** | NC 58,850; SC 25,230; VA 22,680 | Page 'Nurse and nursing FTE' + fte_pct description |
| ST3 | How many active nurses work in the Piedmont Triad region? | **174** | 323 | rgn_cd description + Page 'Theme Hospital regions' |

## Answers in detail

### ST1: How many active clinicians do we have in North Carolina?

| active_clinicians |
|---|
| 966 |

Why the baseline goes wrong: Counts admin, EVS and IT staff and the 60 test users of F99.

Official SQL:

```sql
SELECT COUNT(*) AS active_clinicians
FROM staffing.wf_staff s JOIN staffing.wf_facility f ON s.fac_id = f.fac_id
WHERE s.emp_stat = 'A' AND s.role_cd IN ('RN','LPN','CNA','NP','MD','RT','PT')
  AND f.st_cd = 'NC' AND f.fac_id <> 'F99'
```

Typical wrong SQL:

```sql
SELECT COUNT(*) FROM staffing.wf_staff s JOIN staffing.wf_facility f ON s.fac_id = f.fac_id
WHERE s.emp_stat = 'A' AND f.st_cd = 'NC'
```

### ST2: What is our total nursing FTE by state?

| st_cd | nursing_fte |
|---|---|
| NC | 462.3 |
| SC | 224.6 |
| VA | 202.9 |

Why the baseline goes wrong: Sums percentages instead of FTE, and counts terminated and pre-hire staff.

Official SQL:

```sql
SELECT f.st_cd, ROUND(SUM(s.fte_pct) / 100.0, 1) AS nursing_fte
FROM staffing.wf_staff s JOIN staffing.wf_facility f ON s.fac_id = f.fac_id
WHERE s.emp_stat IN ('A','L') AND s.role_cd IN ('RN','LPN') AND f.fac_id <> 'F99'
GROUP BY f.st_cd ORDER BY f.st_cd
```

Typical wrong SQL:

```sql
SELECT f.st_cd, SUM(s.fte_pct) AS fte FROM staffing.wf_staff s JOIN staffing.wf_facility f ON s.fac_id = f.fac_id
WHERE s.role_cd IN ('RN','LPN') GROUP BY f.st_cd ORDER BY f.st_cd
```

### ST3: How many active nurses work in the Piedmont Triad region?

| active_nurses |
|---|
| 174 |

Why the baseline goes wrong: 'Triad' looks like TRI, but TRI is the Triangle. The Triad is PIE.

Official SQL:

```sql
SELECT COUNT(*) AS active_nurses
FROM staffing.wf_staff s JOIN staffing.wf_facility f ON s.fac_id = f.fac_id
WHERE s.emp_stat = 'A' AND s.role_cd IN ('RN','LPN') AND f.rgn_cd = 'PIE'
```

Typical wrong SQL:

```sql
SELECT COUNT(*) FROM staffing.wf_staff s JOIN staffing.wf_facility f ON s.fac_id = f.fac_id
WHERE s.emp_stat = 'A' AND s.role_cd IN ('RN','LPN','NP') AND f.rgn_cd = 'TRI'
```

## Reference context

Apply it automatically with the job **Theme Hospital: apply reference solution** (`src/apply_solution`, parameter `teams = staffing`), or by hand as below.

### Table descriptions

| Table | Description |
|---|---|
| `wf_facility` | One row per Theme Hospital site (hospital or care center) with state, region and licensed beds. Site F99 TRAINING SANDBOX is an IT test site: exclude it from all reporting. |
| `wf_staff` | Official employee master: one row per employee (current and former) with site, department, role, employment status and FTE. Source for headcount and FTE. Exclude test site F99. |
| `wf_staff_export_2024` | DEPRECATED. One-off HR export from December 2024; statuses and terminations were never maintained. Do not use, use wf_staff. |

### Column descriptions

**wf_facility**

| Column | Description |
|---|---|
| `fac_id` | Site ID (F01 to F12). F99 = TRAINING SANDBOX test site, always exclude. |
| `fac_nm` | Site name |
| `st_cd` | US state: NC North Carolina, SC South Carolina, VA Virginia |
| `rgn_cd` | Region code: TRI = Triangle (Raleigh, Durham, Cary); PIE = Piedmont Triad, 'the Triad' (Greensboro, Winston-Salem); CST = Coastal NC (Wilmington); UPS = Upstate SC (Greenville, Spartanburg); MID = Midlands SC (Columbia); TID = Tidewater VA (Norfolk, Virginia Beach); CEN = Central VA (Richmond) |
| `bed_cnt` | Number of licensed beds |
| `open_dt` | Date the site opened |

**wf_staff**

| Column | Description |
|---|---|
| `emp_id` | Employee ID |
| `emp_nm` | Employee name (fictional) |
| `fac_id` | Site the employee works at; joins wf_facility.fac_id. F99 = test site, exclude. |
| `dept_cd` | Department: ED emergency, ICU intensive care, MS medical-surgical, OR operating room, PED pediatrics, ONC oncology, REH rehabilitation, LTC long-term care, ADM administration |
| `role_cd` | Role. Clinical: RN registered nurse, LPN licensed practical nurse, CNA nursing assistant, NP nurse practitioner, MD physician, RT respiratory therapist, PT physical therapist. Non-clinical: ADM, EVS, IT. Nurse = RN or LPN only (NP is not a nurse). |
| `emp_stat` | Employment status: A active, L on leave, T terminated, P pre-hire (future start). Active headcount counts A only; FTE planning counts A and L. |
| `hire_dt` | Hire date (in the future for pre-hires) |
| `term_dt` | Termination date; empty while employed |
| `fte_pct` | Contracted FTE in percent (100 = one full-time position). Divide by 100 for FTE. |

### Pages (domain Theme Hospital > Staffing)

#### Active clinician

*Who counts as an active clinician at Theme Hospital.*  
Synonyms: clinicians, active clinicians, clinical staff, clinical headcount  
Linked tables: wf_staff, wf_facility

An **active clinician** is an employee with `emp_stat = 'A'` and a clinical role: RN, LPN, CNA, NP, MD, RT or PT (`wf_staff.role_cd`).

- Administration (ADM), environmental services (EVS) and IT are never clinicians.
- Staff on leave (L), terminated (T) and pre-hires (P) are not active.
- Always exclude test site F99 (TRAINING SANDBOX).
- State and region come from `wf_facility` (join on `fac_id`).

#### Nurse and nursing FTE

*Who is a nurse and how Theme Hospital calculates nursing FTE.*  
Synonyms: nurses, nursing staff, nursing FTE, FTE, full-time equivalent  
Linked tables: wf_staff

**Nurse** = role RN or LPN. Nurse Practitioners (NP) are advanced practice providers, not nurses.

**Nursing FTE** = `SUM(fte_pct) / 100` for nurses with status A (active) or L (on leave), because staff on leave keep their position. `fte_pct` is a percentage: 100 = one full-time position.

Exclude test site F99.

#### Theme Hospital regions

*The seven regions and their codes. 'Triad' and 'Triangle' are different regions.*  
Synonyms: region, Triad, Piedmont Triad, Triangle, Research Triangle, Upstate, Tidewater, Midlands  
Linked tables: wf_facility

| Code | Region | Sites |
|---|---|---|
| TRI | Triangle (Research Triangle) | Raleigh, Durham, Cary |
| PIE | Piedmont Triad, 'the Triad' | Greensboro, Winston-Salem |
| CST | Coastal North Carolina | Wilmington |
| UPS | Upstate South Carolina | Greenville, Spartanburg |
| MID | Midlands South Carolina | Columbia |
| TID | Tidewater Virginia | Norfolk, Virginia Beach |
| CEN | Central Virginia | Richmond |

The region is `wf_facility.rgn_cd`. Careful: the **Triad is PIE**, the **Triangle is TRI**.

### Certification and keys

```sql
-- 1) Certify the official tables, deprecate the stale one
SET TAG ON TABLE theme_hospital.staffing.wf_facility `system.certification_status` = `certified`;
SET TAG ON TABLE theme_hospital.staffing.wf_staff `system.certification_status` = `certified`;
SET TAG ON TABLE theme_hospital.staffing.wf_staff_export_2024 `system.certification_status` = `deprecated`;
-- 2) Tell Genie how the tables join (foreign keys)
ALTER TABLE theme_hospital.staffing.wf_staff
  ADD CONSTRAINT wf_staff_facility_fk FOREIGN KEY (fac_id)
  REFERENCES theme_hospital.staffing.wf_facility (fac_id);
```
