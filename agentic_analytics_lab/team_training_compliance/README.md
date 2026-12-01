# Team Training and Compliance

You run the training room. The Joint Commission is coming and wants on-time training compliance. The learning platform has the numbers, but not the rules.

| | |
|---|---|
| **Data** | `theme_hospital.training`: `lc_course`, `lc_assignment`, `lc_assignment_import_tmp` |
| **Domain** | Discover > Theme Hospital > Training and Compliance |
| **Handbook** | Training and Compliance Policy, below |

## Questions for Genie One

1. What was our mandatory training compliance rate for assignments due from January to October 2026?
2. Which site had the lowest Fall Prevention compliance rate in 2026?
3. How many mandatory training assignments were overdue on 15 November 2026?

## How to work (25 minutes)

**1. Baseline (3 min).** One person opens Genie One from the apps switcher (grid icon, top right), starts a new chat
and asks the three questions exactly as written. Note the answers.

**2. Build the context (15 min).** Split into three groups, A, B and C.

- **A. Descriptions:** In Catalog Explorer, open each of your tables. Use AI generate for the table and column
  descriptions, then correct them with part 1 of the handbook: units, codes and what to exclude.
- **B. Pages:** Go to Discover > Theme Hospital > Training and Compliance > New Page. Create one Page for each definition in
  part 2 of the handbook: Training compliance rate, Fall Prevention training, Overdue training. Add the words people use for it and link your official tables.
- **C. Certify and connect:** In Catalog Explorer, open each table, click the kebab menu (⋮) > Assign certification and
  choose Certified for `lc_course` and `lc_assignment` and Deprecated for `lc_assignment_import_tmp`. Then run the SQL from part 3
  of the handbook in the SQL editor.

**3. Prove it (5 min).** Someone else starts a new Genie One chat and asks the same questions. Compare the answers and
look at the sources Genie used. Genie One remembers each user's earlier chats, which is why a different person asks.

**Bonus:** Ask Genie Code to build a metric view for your main KPI from your definitions, then certify it.

---

## Training and Compliance Policy

*Clinical Education and Compliance | Policy LC-07, rev. 2026 | Owner: Marcus Okafor, VP Clinical Education*

Every employee completes a set of mandatory courses each year. This policy defines how we measure compliance. Data lives in schema training.

### Part 1: Data dictionary (group A)

**All tables:** Site **F99 (TRAINING SANDBOX)** is an IT test site that exists in every source system. It is not a real site: exclude F99 from every report and KPI.

#### Tables

| Table | Content |
|---|---|
| lc_course | Course catalog: ID, title, category, mandatory flag, CE hours, status. |
| lc_assignment | One row per course assigned to an employee: assignment date, due date, completion date, status. |
| lc_assignment_import_tmp | Half-finished import from the old learning platform (first half of 2025, every row twice). Do not use it. |

#### Columns

**lc_course**

| Column | Hint |
|---|---|
| crs_id | Course ID |
| crs_ttl | Course title |
| cat_cd | Category: SAF safety, INF infection prevention, CMP compliance, CLN clinical, LDR leadership |
| mand_flg | Mandatory flag, codes below. Y and S are both mandatory. |
| ce_hrs | Continuing-education hours |
| crs_stat | A active, R retired. Retired courses are never reported. |

**lc_assignment**

| Column | Hint |
|---|---|
| asg_id | Assignment ID |
| emp_id | Employee, joins staffing.wf_staff, which gives the site. The 60 test users of F99 have assignments too. |
| crs_id | Course, joins lc_course |
| asg_dt | Date the course was assigned |
| due_dt | Due date, 30 days after assignment. Compliance periods are based on this date. |
| cmpl_dt | Completion date, empty if not completed |
| stat_cd | Status, codes below |

#### Mandatory flag (mand_flg)

| Value | Meaning |
|---|---|
| Y | Theme Hospital mandatory |
| S | State-mandated (required by NC, SC or VA law). Also mandatory. |
| N | Elective, never part of compliance |

#### Assignment status (stat_cd)

| Code | Meaning | In the compliance rate? |
|---|---|---|
| 1 | Assigned, not started | Yes: not compliant |
| 2 | In progress | Yes: not compliant |
| 3 | Completed on time | Yes: the ONLY compliant status |
| 4 | Completed late (after the due date) | Yes: NOT compliant |
| 7 | Waived (exemption approved) | No, excluded |
| 9 | Withdrawn (employee left before the due date) | No, excluded |

### Part 2: Definitions (group B, one Page each)

#### Training compliance rate

Assignments completed on time (stat_cd 3) divided by all mandatory assignments that were due in the period. Mandatory means mand_flg Y or S, active courses only (crs_stat A). Waived (7) and withdrawn (9) assignments are excluded. Late completions do not count as compliant: the Joint Commission checks on-time completion.

The period is based on the **due date**, up to the reporting date. The data cut-off is 15 November 2026.

How our analysts calculate the 2026 compliance rate:

```sql
SELECT ROUND(100.0 * SUM(CASE WHEN a.stat_cd = 3 THEN 1 ELSE 0 END) / COUNT(*), 1) AS compliance_pct
FROM training.lc_assignment a
JOIN training.lc_course c ON a.crs_id = c.crs_id
JOIN staffing.wf_staff s ON a.emp_id = s.emp_id
WHERE c.mand_flg IN ('Y','S') AND c.crs_stat = 'A' AND a.stat_cd NOT IN (7, 9)
  AND a.due_dt BETWEEN DATE '2026-01-01' AND DATE '2026-11-15' AND s.fac_id <> 'F99'
```

#### Fall Prevention training

Course C100 'Fall Prevention Essentials' only. C108 'Fall Prevention (legacy)' was retired on 1 April 2026. Its records from the platform migration (January to March 2026, F05, F08, F12) were auto-completed and must never be reported.

#### Overdue training

A mandatory assignment that is still open (stat_cd 1 or 2) and whose due date is before the reporting date (15 November 2026). Waived, withdrawn and completed assignments are never overdue.

### Part 3: Relationships (group C)

lc_assignment.crs_id joins lc_course.crs_id. lc_assignment.emp_id joins staffing.wf_staff.emp_id, which gives the site (fac_id). Site names are in staffing.wf_facility.

Add them as foreign keys in the SQL editor:

```sql
ALTER TABLE theme_hospital.training.lc_assignment
  ADD CONSTRAINT lc_assignment_course_fk FOREIGN KEY (crs_id)
  REFERENCES theme_hospital.training.lc_course (crs_id);
ALTER TABLE theme_hospital.training.lc_assignment
  ADD CONSTRAINT lc_assignment_staff_fk FOREIGN KEY (emp_id)
  REFERENCES theme_hospital.staffing.wf_staff (emp_id);
```
