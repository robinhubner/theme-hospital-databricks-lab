# Theme Hospital: Agentic Analytics and Genie App Builder lab (Databricks Free Edition)

A hands-on lab on one fictional hospital network, **Theme Hospital** (12 sites in NC, SC and VA, all data synthetic).

| Day | Folder | What you do |
|---|---|---|
| 1 | `agentic_analytics_lab/` | Agentic Analytics context challenge: turn department handbooks into context (descriptions, Pages, certification, keys) until Genie One gives the right answers |
| 2 | `genie_app_builder_lab/` | Ask the data questions and for app ideas, then build a dashboard or Genie Agent for one persona, in plain English (the live event uses Genie App Builder, which Free Edition does not have) |

## Get started (10 minutes)

1. **Create a free workspace:** sign up for [Databricks Free Edition](https://www.databricks.com/learn/free-edition)
   (any email address works) and log in.
2. **Clone this repository:** left sidebar > **Workspace** > your home folder > **Create** > **Git folder**.
   Paste `https://github.com/robinhubner/theme-hospital-databricks-lab` as the Git repository URL and click **Create Git folder**. No GitHub account is needed.
3. **Open `00_START_HERE`** in the new folder and follow it. Step 0 is to run `setup/setup_theme_hospital` once.

## What is in here

```
00_START_HERE                 start here: steps, team overview, where things are
setup/setup_theme_hospital    creates catalog theme_hospital: 5 schemas, 14 tables, keys, governed tags, domains
agentic_analytics_lab/        Day 1: one folder per team with README.md (tasks + handbook) and solution.md
genie_app_builder_lab/        Day 2: README.md with ideas and starter prompts
self_check/                   scoreboard (context coverage + answer key) and apply_solution (reference context)
```

## Free Edition notes

- Everything runs on serverless compute and the Free Edition SQL warehouse; nothing to configure.
- Free Edition has daily compute limits. The lab needs a small fraction of them.
- Domains, Pages, governed tags and Genie One are Beta or Preview features and can change.
- Genie App Builder (App Spaces) is not available in Free Edition, so Day 2 builds dashboards and Genie Agents instead.
- To start over: run `setup/setup_theme_hospital` with `reset = true`.
