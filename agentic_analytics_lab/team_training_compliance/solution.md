# Team Training and Compliance: solution (facilitators)

Computed from the generated data (seed 42, data cut-off 15 November 2026). Accept small rounding differences.

| # | Question | Correct answer | Typical wrong answer | Fixed by |
|---|---|---|---|---|
| TC1 | What was our mandatory training compliance rate for assignments due from January to October 2026? | **91.3 %** | 89.1 | Page 'Training compliance rate' + stat_cd and mand_flg descriptions |
| TC2 | Which site had the lowest Fall Prevention compliance rate in 2026? | **F05 Theme Hospital Winston-Salem Rehabilitation, 76.1 %** | F99 73.7; F02 80.9; F09 81.8 | Page 'Fall Prevention training' + foreign key to staffing.wf_staff |
| TC3 | How many mandatory training assignments were overdue on 15 November 2026? | **1,013** | 5,822 | Page 'Overdue training' + stat_cd description |

## Answers in detail

### TC1: What was our mandatory training compliance rate for assignments due from January to October 2026?

| compliance_pct |
|---|
| 91.3 |

Why the baseline goes wrong: Counts late completions as compliant, misses state-mandated courses, includes waived, withdrawn and legacy records.

Official SQL:

```sql
SELECT ROUND(100.0 * SUM(CASE WHEN a.stat_cd = 3 THEN 1 ELSE 0 END) / COUNT(*), 1) AS compliance_pct
FROM training.lc_assignment a
JOIN training.lc_course c ON a.crs_id = c.crs_id
JOIN staffing.wf_staff s ON a.emp_id = s.emp_id
WHERE c.mand_flg IN ('Y','S') AND c.crs_stat = 'A' AND a.stat_cd NOT IN (7, 9)
  AND a.due_dt BETWEEN DATE '2026-01-01' AND DATE '2026-10-31' AND s.fac_id <> 'F99'
```

Typical wrong SQL:

```sql
SELECT ROUND(100.0 * SUM(CASE WHEN a.cmpl_dt IS NOT NULL THEN 1 ELSE 0 END) / COUNT(*), 1)
FROM training.lc_assignment a JOIN training.lc_course c ON a.crs_id = c.crs_id
WHERE c.mand_flg = 'Y' AND a.due_dt BETWEEN DATE '2026-01-01' AND DATE '2026-10-31'
```

### TC2: Which site had the lowest Fall Prevention compliance rate in 2026?

| fac_id | fac_nm | fall_prevention_compliance_pct |
|---|---|---|
| F05 | Theme Hospital Winston-Salem Rehabilitation | 76.1 |
| F12 | Theme Hospital Richmond Senior Care | 78 |
| F08 | Theme Hospital Spartanburg Family | 81.6 |

Why the baseline goes wrong: Mixes in the auto-completed legacy course C108 and counts late completions as compliant.

Official SQL:

```sql
SELECT s.fac_id, f.fac_nm,
       ROUND(100.0 * SUM(CASE WHEN a.stat_cd = 3 THEN 1 ELSE 0 END) / COUNT(*), 1) AS fall_prevention_compliance_pct
FROM training.lc_assignment a
JOIN staffing.wf_staff s ON a.emp_id = s.emp_id
JOIN staffing.wf_facility f ON s.fac_id = f.fac_id
WHERE a.crs_id = 'C100' AND a.stat_cd NOT IN (7, 9)
  AND a.due_dt BETWEEN DATE '2026-01-01' AND DATE '2026-11-15' AND s.fac_id <> 'F99'
GROUP BY s.fac_id, f.fac_nm ORDER BY fall_prevention_compliance_pct ASC LIMIT 3
```

Typical wrong SQL:

```sql
SELECT s.fac_id, ROUND(100.0 * SUM(CASE WHEN a.cmpl_dt IS NOT NULL THEN 1 ELSE 0 END) / COUNT(*), 1) AS pct
FROM training.lc_assignment a JOIN staffing.wf_staff s ON a.emp_id = s.emp_id
JOIN training.lc_course c ON a.crs_id = c.crs_id
WHERE c.crs_ttl LIKE 'Fall Prevention%' AND YEAR(a.due_dt) = 2026
GROUP BY s.fac_id ORDER BY pct ASC LIMIT 3
```

### TC3: How many mandatory training assignments were overdue on 15 November 2026?

| overdue_assignments |
|---|
| 1,013 |

Why the baseline goes wrong: Counts every open row: electives, waived, withdrawn and assignments that are not due yet.

Official SQL:

```sql
SELECT COUNT(*) AS overdue_assignments
FROM training.lc_assignment a
JOIN training.lc_course c ON a.crs_id = c.crs_id
JOIN staffing.wf_staff s ON a.emp_id = s.emp_id
WHERE c.mand_flg IN ('Y','S') AND c.crs_stat = 'A' AND a.stat_cd IN (1, 2)
  AND a.due_dt < DATE '2026-11-15' AND s.fac_id <> 'F99'
```

Typical wrong SQL:

```sql
SELECT COUNT(*) FROM training.lc_assignment a WHERE a.cmpl_dt IS NULL
```

## Reference context

Apply it automatically with the job **Theme Hospital: apply reference solution** (`src/apply_solution`, parameter `teams = training`), or by hand as below.

### Table descriptions

| Table | Description |
|---|---|
| `lc_course` | Course catalog of the Theme Hospital learning platform: mandatory and elective courses, CE hours and status. Retired courses (crs_stat = R) are never reported. |
| `lc_assignment` | Official training assignments: one row per course assigned to an employee, with due date (30 days after assignment), completion date and status. Source for training compliance. Join emp_id to staffing.wf_staff for the site; exclude test site F99. |
| `lc_assignment_import_tmp` | DEPRECATED. Half-finished import from the old learning platform (H1 2025, duplicated rows, no late status). Do not use, use lc_assignment. |

### Column descriptions

**lc_course**

| Column | Description |
|---|---|
| `crs_id` | Course ID |
| `crs_ttl` | Course title |
| `cat_cd` | Category: SAF safety, INF infection prevention, CMP compliance, CLN clinical, LDR leadership |
| `mand_flg` | Mandatory flag: Y = Theme Hospital mandatory, S = state-mandated (also mandatory), N = elective |
| `ce_hrs` | Continuing-education hours awarded |
| `crs_stat` | Course status: A active, R retired. C108 Fall Prevention (legacy) was retired on 1 April 2026 and replaced by C100. Never report retired courses. |

**lc_assignment**

| Column | Description |
|---|---|
| `asg_id` | Assignment ID |
| `emp_id` | Employee; joins staffing.wf_staff.emp_id (site = wf_staff.fac_id). Always join wf_staff and exclude test site F99 (wf_staff.fac_id <> 'F99'): its 60 test users have assignments too. |
| `crs_id` | Course; joins lc_course.crs_id |
| `asg_dt` | Date the course was assigned |
| `due_dt` | Due date (30 days after assignment). Compliance periods are based on the due date and end at the reporting date (data cut-off 15 November 2026): assignments due later are not measured yet. |
| `cmpl_dt` | Completion date; empty if not completed |
| `stat_cd` | Status: 1 assigned/not started, 2 in progress, 3 completed on time (the only compliant status), 4 completed late (NOT compliant), 7 waived (exclude), 9 withdrawn (exclude). Overdue = 1 or 2 with due_dt before the reporting date. |

### Pages (domain Theme Hospital > Training and Compliance)

#### Training compliance rate

*How Theme Hospital measures on-time completion of mandatory training.*  
Synonyms: compliance rate, training compliance, mandatory training compliance, on-time completion  
Linked tables: lc_assignment, lc_course

**Compliance rate** = assignments completed on time (`stat_cd = 3`) / all mandatory assignments due in the period.

- Mandatory = `mand_flg` Y **or S** (state-mandated), active courses only (`crs_stat = 'A'`).
- Exclude waived (7) and withdrawn (9) assignments.
- Late completions (4) are **not** compliant.
- The period is based on `due_dt`, up to the reporting date (data cut-off 15 November 2026).
- Exclude test site F99 (join `emp_id` to `staffing.wf_staff`).

**Reference query (2026):**

```sql
SELECT ROUND(100.0 * SUM(CASE WHEN a.stat_cd = 3 THEN 1 ELSE 0 END) / COUNT(*), 1) AS compliance_pct
FROM training.lc_assignment a
JOIN training.lc_course c ON a.crs_id = c.crs_id
JOIN staffing.wf_staff s ON a.emp_id = s.emp_id
WHERE c.mand_flg IN ('Y','S') AND c.crs_stat = 'A' AND a.stat_cd NOT IN (7, 9)
  AND a.due_dt BETWEEN DATE '2026-01-01' AND DATE '2026-11-15' AND s.fac_id <> 'F99'
```

#### Fall Prevention training

*Which course counts as Fall Prevention training.*  
Synonyms: fall prevention, falls training, fall prevention course, C100  
Linked tables: lc_course, lc_assignment

Fall Prevention training = course **C100 Fall Prevention Essentials** only.

C108 *Fall Prevention (legacy)* was retired on 1 April 2026. Its records (Jan to Mar 2026 at F05, F08, F12) were auto-completed during the platform migration and must never be reported. Use the compliance rate definition with `crs_id = 'C100'`.

#### Overdue training

*When a training assignment counts as overdue.*  
Synonyms: overdue, past due, overdue assignments, open mandatory training  
Linked tables: lc_assignment

**Overdue** = a mandatory assignment (`mand_flg` Y or S, active course) that is still open (`stat_cd` 1 or 2) and whose `due_dt` is before the reporting date (data cut-off 15 November 2026).

Waived (7), withdrawn (9) and completed (3, 4) assignments are never overdue. Electives are never overdue. Exclude test site F99 (join `emp_id` to `staffing.wf_staff` and filter `fac_id <> 'F99'`).

### Certification and keys

```sql
-- 1) Certify the official tables, deprecate the stale one
SET TAG ON TABLE theme_hospital.training.lc_course `system.certification_status` = `certified`;
SET TAG ON TABLE theme_hospital.training.lc_assignment `system.certification_status` = `certified`;
SET TAG ON TABLE theme_hospital.training.lc_assignment_import_tmp `system.certification_status` = `deprecated`;
-- 2) Tell Genie how the tables join (foreign keys)
ALTER TABLE theme_hospital.training.lc_assignment
  ADD CONSTRAINT lc_assignment_course_fk FOREIGN KEY (crs_id)
  REFERENCES theme_hospital.training.lc_course (crs_id);
ALTER TABLE theme_hospital.training.lc_assignment
  ADD CONSTRAINT lc_assignment_staff_fk FOREIGN KEY (emp_id)
  REFERENCES theme_hospital.staffing.wf_staff (emp_id);
```
