# Day 2: Build apps with Genie App Builder

On Day 1 you taught Genie One what the Theme Hospital data means (or ran `self_check/apply_solution`). Today you turn that data into an app, in plain English, without writing code. There is no right or wrong: play around and see how far a business user gets in a few minutes.

## 1. Open Genie App Builder

1. Click the **apps switcher** (the grid icon at the top right of the workspace) and choose **Apps**.
2. Click **Build** and choose the App Space **`theme-hospital-app-space`**.
3. A chat opens: you describe the app in plain English, Genie App Builder builds it and shows a preview.

## 2. Start with questions, not with an app

Before you build anything, talk to the data and ask for ideas. For example:

- *What data about Theme Hospital can you use, and what does each table contain?*
- *Which sites had the highest fall rate in 2026, and how does that compare to their Fall Prevention training?*
- *Which apps on this data would bring the most business value for a hospital CFO? Suggest three.*
- *I am a Chief Nursing Officer. What should an app show me every Monday morning?*

The answers come from the same Theme Hospital tables and definitions as on Day 1.

## 3. Build something

Pick one of the ideas below, use a starter prompt, or describe your own. Then make it yours: who uses the app, which
decision it supports, what should be on the first screen.

| Idea | For whom | What it could do |
|---|---|---|
| **Board Cockpit** | CEO | Every site on one screen with a traffic light for falls, training compliance, ED walkouts and budget. Which site needs a visit this week? |
| **Fall prevention campaign** | Chief Quality Officer | Where are falls highest, where is Fall Prevention training overdue, and who should get a reminder? |
| **ED rush hour** | Chief Operating Officer | Arrivals by local hour and site, median wait to provider, walkout rate. When should we add staff? |
| **Budget check** | Chief Financial Officer | Training spend against budget per site and fiscal quarter, with a what-if: what happens if we cut travel by 20 percent? |
| **Nurse staffing** | Chief Nursing Officer | Nursing FTE by region and site, training compliance of nurses, and the sites where staffing and safety problems come together. |
| **Your own idea** | Anyone | Something you would use in your own job. Ask Genie App Builder for ideas first. |

Tips:

- Change one thing per prompt. A screenshot of what looks wrong helps.
- Check a number or two in the preview against what you know from Day 1.
- When you like it, click **Deploy** and share it (permission **CAN USE**) with someone next to you.

## Starter prompts

Copy one into the chat as a starting point and change it as you like.

**Board Cockpit**

```text
Build a one-page app called 'Theme Hospital Board Cockpit' for our CEO. Use the certified tables in catalog theme_hospital. Show one row per site from staffing.wf_facility (exclude F99) with traffic lights for: fall rate 2026 per 1,000 patient days (safety.ps_event falls with sev_lvl >= 1 / safety.ps_census pt_days), Fall Prevention training compliance (training.lc_assignment, course C100, compliant = stat_cd 3), ED walkout rate (patient_flow.pf_ed_visit, disp_cd = 'LWBS') and FY26 training spend vs budget (finance). Add a filter by state.
```

**Fall prevention campaign**

```text
Build an app 'Fall-Free February' for our Chief Quality Officer. Rank sites by fall rate per 1,000 patient days (safety tables, falls with sev_lvl >= 1, exclude F99) next to their Fall Prevention compliance (course C100). For a selected site, list the staff with overdue Fall Prevention training (stat_cd 1 or 2, due date passed).
```

**ED rush hour**

```text
Build an app 'ED Rush Hour' for our COO on patient_flow.pf_ed_visit. Timestamps are UTC, convert to America/New_York. Show arrivals by local hour of day and site as a heatmap, the median door-to-provider time and the LWBS rate per site. Exclude site F99.
```

**Budget check**

```text
Build an app 'Budget Doctor' for our CFO. Training spend = finance.fn_spend GL 6100, 6110 and 6120, amt is in cents. Our fiscal year starts on 1 July. Show spend vs approved budget (finance.fn_budget, cat_cd TRN) per site and fiscal quarter, and a slider to simulate cutting training travel (GL 6120) by 0 to 50 percent.
```

**Nurse staffing**

```text
Build an app 'Nurse Navigator' for our Chief Nursing Officer. Nurses are role RN or LPN in staffing.wf_staff, nursing FTE = SUM(fte_pct)/100 for status A or L. Show nursing FTE by region and site, the on-time training compliance of nurses, and highlight sites where the fall rate is above 3.5.
```

## The Theme Hospital data

Everything lives in catalog `theme_hospital`. Use the certified tables; the deprecated ones are stale copies. The
definitions from Day 1 are in **Discover** > Theme Hospital.

| Table | What it holds | Remember |
|---|---|---|
| `staffing.wf_facility` | 12 sites: name, state, region, beds | F99 is a test site: always exclude it |
| `staffing.wf_staff` | Employees: site, role, status, FTE | Active = emp_stat A; nurse = RN or LPN; fte_pct is a percent |
| `training.lc_course` | Course catalog | Mandatory = mand_flg Y or S; C100 = Fall Prevention |
| `training.lc_assignment` | Course assignments and completions | Compliant = completed on time (stat_cd 3) |
| `patient_flow.pf_ed_visit` | Emergency department visits | Timestamps in UTC; LWBS = left without being seen |
| `safety.ps_event` | Safety events (falls, infections ...) | Fall rate per 1,000 patient days; near miss = sev_lvl 0 |
| `safety.ps_census` | Patient days per site and month | Denominator for safety rates |
| `finance.fn_spend` | Ledger postings | amt in cents; training = GL 6100, 6110, 6120 |
| `finance.fn_budget` | Approved budgets | Fiscal year starts 1 July (fy_nbr 2026 = FY26) |
