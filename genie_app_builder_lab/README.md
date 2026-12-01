# Day 2: Build a business app on the data, without code

On Day 1 you taught Genie One what the Theme Hospital data means (or ran `self_check/apply_solution`). Today you turn
that data into something a business user would open every week, in plain English, without writing code. There is no
right or wrong: play around and see how far a business user gets in a few minutes.

> **Free Edition note.** At the live event this day uses **Genie App Builder**. It needs a preview (App Spaces) that
> Free Edition does not have. Here you build the same ideas as an **AI/BI dashboard** or a **Genie Agent**: both are
> created from plain English and work on the same tables and definitions.

## 1. Where to build

| Build | How to open it | What you get |
|---|---|---|
| **AI/BI dashboard** (recommended) | left sidebar > **Dashboards** > **Create dashboard**, then open the **Genie** assistant panel in the editor and paste a prompt | a one-page dashboard with charts and filters that you can publish and share |
| **Genie Agent** | left sidebar > **Genie** > **New**, add the tables of catalog `theme_hospital` | a chat for one persona, with its own instructions and example questions |

Use the SQL warehouse **Serverless Starter Warehouse** when you are asked for one.

## 2. Start with questions, not with an app

Before you build anything, talk to the data and ask for ideas. For example:

- *What data about Theme Hospital can you use, and what does each table contain?*
- *Which sites had the highest fall rate in 2026, and how does that compare to their Fall Prevention training?*
- *Which apps on this data would bring the most business value for a hospital CFO? Suggest three.*
- *I am a Chief Nursing Officer. What should an app show me every Monday morning?*

Ask them in **Genie One** (apps switcher, grid icon top right). The answers come from the same Theme Hospital tables and definitions as on Day 1.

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
| **Your own idea** | Anyone | Something you would use in your own job. Ask Genie One for ideas first. |

Tips:

- Change one thing per prompt. If a chart looks wrong, say what is wrong ("exclude F99", "amt is in cents").
- Check a number or two against what you know from Day 1 (`solution.md` in the team folders has the right answers).
- When you like it, click **Publish**. For a Genie Agent, add three example questions for your persona.

## Starter prompts

Copy one into the Genie assistant panel as a starting point and change it as you like.

**Board Cockpit**

```text
Build a one-page dashboard called 'Theme Hospital Board Cockpit' for our CEO. Use the certified tables in catalog theme_hospital. Show one row per site from staffing.wf_facility (exclude F99) with traffic lights for: fall rate 2026 per 1,000 patient days (safety.ps_event falls with sev_lvl >= 1 / safety.ps_census pt_days), Fall Prevention training compliance (training.lc_assignment, course C100, compliant = stat_cd 3), ED walkout rate (patient_flow.pf_ed_visit, disp_cd = 'LWBS') and FY26 training spend vs budget (finance). Add a filter by state.
```

**Fall prevention campaign**

```text
Build a dashboard 'Fall-Free February' for our Chief Quality Officer. Rank sites by fall rate per 1,000 patient days (safety tables, falls with sev_lvl >= 1, exclude F99) next to their Fall Prevention compliance (course C100). For a selected site, list the staff with overdue Fall Prevention training (stat_cd 1 or 2, due date passed).
```

**ED rush hour**

```text
Build a dashboard 'ED Rush Hour' for our COO on patient_flow.pf_ed_visit. Timestamps are UTC, convert to America/New_York. Show arrivals by local hour of day and site as a heatmap, the median door-to-provider time and the LWBS rate per site. Exclude site F99.
```

**Budget check**

```text
Build a dashboard 'Budget Doctor' for our CFO. Training spend = finance.fn_spend GL 6100, 6110 and 6120, amt is in cents. Our fiscal year starts on 1 July. Show spend vs approved budget (finance.fn_budget, cat_cd TRN) per site and fiscal quarter, and a parameter to simulate cutting training travel (GL 6120) by 0 to 50 percent.
```

**Nurse staffing**

```text
Build a dashboard 'Nurse Navigator' for our Chief Nursing Officer. Nurses are role RN or LPN in staffing.wf_staff, nursing FTE = SUM(fte_pct)/100 for status A or L. Show nursing FTE by region and site, the on-time training compliance of nurses, and highlight sites where the fall rate is above 3.5.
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
