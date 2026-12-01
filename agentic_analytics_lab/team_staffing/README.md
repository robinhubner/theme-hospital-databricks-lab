# Team Staffing

You run the staff room. Everybody asks you how many people work at Theme Hospital, but the HR tables only speak in codes.

| | |
|---|---|
| **Data** | `theme_hospital.staffing`: `wf_facility`, `wf_staff`, `wf_staff_export_2024` |
| **Domain** | Discover > Theme Hospital > Staffing |
| **Handbook** | Staffing Data Handbook, below |

## Questions for Genie One

1. How many active clinicians do we have in North Carolina?
2. What is our total nursing FTE by state?
3. How many active nurses work in the Piedmont Triad region?

## How to work (25 minutes)

**1. Baseline (3 min).** One person opens Genie One from the apps switcher (grid icon, top right), starts a new chat
and asks the three questions exactly as written. Note the answers.

**2. Build the context (15 min).** Split into three groups, A, B and C.

- **A. Descriptions:** In Catalog Explorer, open each of your tables. Use AI generate for the table and column
  descriptions, then correct them with part 1 of the handbook: units, codes and what to exclude.
- **B. Pages:** Go to Discover > Theme Hospital > Staffing > New Page. Create one Page for each definition in
  part 2 of the handbook: Active clinician, Nurse and nursing FTE, Theme Hospital regions. Add the words people use for it and link your official tables.
- **C. Certify and connect:** In Catalog Explorer, open each table, click the kebab menu (⋮) > Assign certification and
  choose Certified for `wf_facility` and `wf_staff` and Deprecated for `wf_staff_export_2024`. Then run the SQL from part 3
  of the handbook in the SQL editor.

**3. Prove it (5 min).** Someone else starts a new Genie One chat and asks the same questions. Compare the answers and
look at the sources Genie used. Genie One remembers each user's earlier chats, which is why a different person asks.

**Bonus:** Ask Genie Code to build a metric view for your main KPI from your definitions, then certify it.

---

## Staffing Data Handbook

*People and Workforce Planning | v3.2, effective 1 July 2026 | Owner: Dana Whitfield, Director Workforce Analytics*

This handbook explains how to read Theme Hospital's staffing data (schema staffing) and how we count people. Use these definitions in every headcount or FTE report.

### Part 1: Data dictionary (group A)

**All tables:** Site **F99 (TRAINING SANDBOX)** is an IT test site that exists in every source system. It is not a real site: exclude F99 from every report and KPI.

#### Tables

| Table | Content |
|---|---|
| wf_facility | One row per site: ID, name, state, region, licensed beds, opening date. |
| wf_staff | One row per employee, current and former: site, department, role, employment status, hire and termination date, FTE. |
| wf_staff_export_2024 | One-off HR export from December 2024. Statuses were never maintained afterwards. Do not use it. |

#### Columns

**wf_facility**

| Column | Hint |
|---|---|
| fac_id | Site ID, F01 to F12. F99 is the test site. |
| fac_nm | Site name |
| st_cd | State: NC, SC or VA |
| rgn_cd | Region code, see 'Theme Hospital regions' in part 2 |
| bed_cnt | Licensed beds |
| open_dt | Opening date |

**wf_staff**

| Column | Hint |
|---|---|
| emp_id | Employee ID |
| emp_nm | Employee name (fictional) |
| fac_id | Site the employee works at, joins wf_facility |
| dept_cd | Department: ED emergency, ICU intensive care, MS medical-surgical, OR operating room, PED pediatrics, ONC oncology, REH rehabilitation, LTC long-term care, ADM administration |
| role_cd | Role, codes below. Nurse = RN or LPN only. |
| emp_stat | Employment status, codes below |
| hire_dt | Hire date, in the future for pre-hires |
| term_dt | Termination date, empty while employed |
| fte_pct | Contracted FTE in percent: 100 = full time, 50 = half time. Divide by 100 for FTE. |

#### Role codes (role_cd)

| Code | Role | Clinician? | Nurse? |
|---|---|---|---|
| RN | Registered Nurse | Yes | Yes |
| LPN | Licensed Practical Nurse | Yes | Yes |
| CNA | Certified Nursing Assistant | Yes | No |
| NP | Nurse Practitioner (advanced practice provider) | Yes | No |
| MD | Physician | Yes | No |
| RT | Respiratory Therapist | Yes | No |
| PT | Physical Therapist | Yes | No |
| ADM | Administration | No | No |
| EVS | Environmental Services | No | No |
| IT | Information Technology | No | No |

#### Employment status (emp_stat)

| Code | Meaning | Active headcount? | FTE planning? |
|---|---|---|---|
| A | Active | Yes | Yes |
| L | On leave (parental, medical, sabbatical) | No | Yes, they keep their position |
| T | Terminated | No | No |
| P | Pre-hire: contract signed, start date in the future | No | No |

### Part 2: Definitions (group B, one Page each)

#### Active clinician

An employee with emp_stat A and a clinical role: RN, LPN, CNA, NP, MD, RT or PT. Administration (ADM), environmental services (EVS) and IT are never clinicians. Staff on leave, terminated staff and pre-hires are not active.

#### Nurse and nursing FTE

**Nurse** means role RN or LPN only. Nurse Practitioners (NP) are reported as advanced practice providers.

**Nursing FTE** = SUM(fte_pct) / 100 for nurses with status A or L. Staff on leave keep their position.

#### Theme Hospital regions

| Code | Region | Sites |
|---|---|---|
| TRI | Triangle (Research Triangle) | Raleigh, Durham, Cary |
| PIE | Piedmont Triad (people just say 'the Triad') | Greensboro, Winston-Salem |
| CST | Coastal North Carolina | Wilmington |
| UPS | Upstate South Carolina | Greenville, Spartanburg |
| MID | Midlands South Carolina | Columbia |
| TID | Tidewater Virginia | Norfolk, Virginia Beach |
| CEN | Central Virginia | Richmond |

An employee's region is the region of the site they work at. The Triad (PIE) and the Triangle (TRI) are different regions.

### Part 3: Relationships (group C)

wf_staff.fac_id joins wf_facility.fac_id. Every other department uses wf_facility for site names and states.

Add them as foreign keys in the SQL editor:

```sql
ALTER TABLE theme_hospital.staffing.wf_staff
  ADD CONSTRAINT wf_staff_facility_fk FOREIGN KEY (fac_id)
  REFERENCES theme_hospital.staffing.wf_facility (fac_id);
```
