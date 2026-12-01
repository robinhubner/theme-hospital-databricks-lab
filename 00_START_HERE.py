# Databricks notebook source
# MAGIC %md
# MAGIC # Welcome to Theme Hospital (Databricks Free Edition)
# MAGIC
# MAGIC You work for **Theme Hospital**, a fictional hospital network with 12 sites in North Carolina, South Carolina
# MAGIC and Virginia. All data is synthetic. This is the self-service version of the lab for your own
# MAGIC [Databricks Free Edition](https://www.databricks.com/learn/free-edition) workspace.
# MAGIC
# MAGIC ## Step 0: create the data (once, about 3 minutes)
# MAGIC
# MAGIC Open **`setup/setup_theme_hospital`** in this folder and click **Run all**. When it prints `DONE`, the catalog
# MAGIC **`theme_hospital`** has five schemas and 14 tables. You find them in the left sidebar under **Catalog**.
# MAGIC
# MAGIC ## Day 1: Agentic Analytics, the context challenge
# MAGIC
# MAGIC Genie One is only as good as the context it gets. Each department's tables are raw: codes, cents, UTC
# MAGIC timestamps and no descriptions. Genie One answers your questions, but wrong. You turn the department's
# MAGIC handbook into context (descriptions, Pages, certification, keys) until the answers are right.
# MAGIC
# MAGIC Open the folder **`agentic_analytics_lab`**, pick one team folder (or do several, one after the other) and
# MAGIC follow its `README.md`:
# MAGIC
# MAGIC | Team | Folder | Schema |
# MAGIC |---|---|---|
# MAGIC | Staffing | `team_staffing` | `theme_hospital.staffing` |
# MAGIC | Training and Compliance | `team_training_compliance` | `theme_hospital.training` |
# MAGIC | Patient Flow | `team_patient_flow` | `theme_hospital.patient_flow` |
# MAGIC | Patient Safety | `team_patient_safety` | `theme_hospital.safety` |
# MAGIC | Finance | `team_finance` | `theme_hospital.finance` |
# MAGIC
# MAGIC Working alone? Ask Genie One the questions first, then add the context, then open a **new** Genie One chat
# MAGIC and ask again. `solution.md` in each team folder has the reference context and the right answers.
# MAGIC
# MAGIC ## Day 2: Build a business app on the data, without code
# MAGIC
# MAGIC Turn the same data into a dashboard or a Genie Agent, in plain English and without code. Start by asking questions about the data and
# MAGIC which apps would bring business value, then build one. Open the folder **`genie_app_builder_lab`** and its
# MAGIC `README.md`.
# MAGIC
# MAGIC ## Where things are
# MAGIC
# MAGIC | What | Where |
# MAGIC |---|---|
# MAGIC | Ask questions in plain English | **Genie One**: apps switcher (grid icon, top right) |
# MAGIC | Tables, descriptions, certification | left sidebar > **Catalog** > `theme_hospital` |
# MAGIC | Domains and Pages | left sidebar > **Discover** > Theme Hospital |
# MAGIC | SQL editor | left sidebar > **SQL Editor** |
# MAGIC | Dashboards and Genie Agents (Day 2) | left sidebar > **Dashboards** or **Genie** |
# MAGIC
# MAGIC ## Check yourself (optional)
# MAGIC
# MAGIC | Notebook | What it does |
# MAGIC |---|---|
# MAGIC | `self_check/scoreboard` | how much context each department has, next to the right answers |
# MAGIC | `self_check/apply_solution` | adds the full reference context for one or all teams (skip the Day 1 work) |
# MAGIC | `setup/setup_theme_hospital` with `reset = true` | back to the raw state |
