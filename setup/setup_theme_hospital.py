# Databricks notebook source
# MAGIC %md
# MAGIC # Theme Hospital: lab setup (run once, about 3 minutes)
# MAGIC
# MAGIC Click **Run all** (top right). Serverless compute starts by itself. The notebook creates everything both lab
# MAGIC days need, in one catalog **`theme_hospital`**:
# MAGIC
# MAGIC 1. the catalog and five department schemas (`staffing`, `training`, `patient_flow`, `safety`, `finance`)
# MAGIC 2. the raw tables (no comments on purpose), one stale decoy table per schema, primary keys
# MAGIC 3. the governed tags and domains: **Theme Hospital** with one subdomain per department, assets tagged
# MAGIC
# MAGIC Re-running is safe. Set `reset = true` to wipe the lab (your Pages, keys, schemas) and start again from the
# MAGIC raw state. Domains, Pages and tag policies are Beta: those steps only print a warning when they fail.

# COMMAND ----------

dbutils.widgets.text("catalog", "theme_hospital")
dbutils.widgets.text("participants_group", "")
dbutils.widgets.dropdown("reset", "false", ["true", "false"])
dbutils.widgets.dropdown("bind_catalog_to_workspace", "false", ["true", "false"])
dbutils.widgets.dropdown("delete_lab_folders", "false", ["true", "false"])
dbutils.widgets.text("lab_folder", "")

CAT = dbutils.widgets.get("catalog").strip()
GROUP = dbutils.widgets.get("participants_group").strip()
RESET = dbutils.widgets.get("reset") == "true"
BIND = dbutils.widgets.get("bind_catalog_to_workspace") == "true"
DELETE_FOLDERS = dbutils.widgets.get("delete_lab_folders") == "true"
LAB_FOLDERS = [f.strip() for f in dbutils.widgets.get("lab_folder").split(",") if f.strip()]
print(f"catalog={CAT} participants_group={GROUP or '(none)'} reset={RESET} bind={BIND} "
      f"delete_lab_folders={DELETE_FOLDERS} lab_folder={LAB_FOLDERS}")

# COMMAND ----------

# Inlined copies of the src/ modules (generated, do not edit here)
import base64, sys, types
D = types.ModuleType("theme_hospital_data")
exec(base64.b64decode("IiIiVGhlbWUgSG9zcGl0YWw6IHN5bnRoZXRpYyByYXcgZGF0YSBhbmQgdGFibGUgc3RydWN0dXJlIGZvciB0aGUgUmVsaWFzIHN1bW1pdCBsYWJzLgoKVGhlbWUgSG9zcGl0YWwgaXMgYSBmaWN0aW9uYWwgaG9zcGl0YWwgbmV0d29yayAoMTIgc2l0ZXMgaW4gTkMsIFNDIGFuZCBWQSkuIFRoZSBkYXRhIGlzCmRldGVybWluaXN0aWMgKGZpeGVkIHNlZWRzKSwgc3RkbGliIG9ubHksIHNvIHRoZSBzYW1lIHRhYmxlcyBjb21lIG91dCBpbiBldmVyeSB3b3Jrc3BhY2U6CgogICogaW4gRGF0YWJyaWNrczogYHNldHVwX2xhYmAgaW1wb3J0cyBgZ2VuZXJhdGUoKWAgYW5kIHdyaXRlcyBEZWx0YSB0YWJsZXMKICAqIGxvY2FsbHk6IGBweXRob24gdGhlbWVfaG9zcGl0YWxfZGF0YS5weSA8ZGlyPmAgd3JpdGVzIENTVnMgKHVzZWQgdG8gY29tcHV0ZSB0aGUgYW5zd2VyIGtleSkKClRoZSB0YWJsZXMgYXJlIHJhdyBvbiBwdXJwb3NlOiBjcnlwdGljIGNvbHVtbiBuYW1lcywgY29kZXMgYW5kIHVuaXRzLCBubyBjb21tZW50cy4KVGhlIGJ1c2luZXNzIGtub3dsZWRnZSB0aGF0IGV4cGxhaW5zIHRoZW0gbGl2ZXMgb25seSBpbiB0aGUgdGVhbSBoYW5kYm9va3MgKHRoZSB0ZWFtIFJFQURNRS5tZCBmaWxlcykuCkVhY2ggdGVhbSBzY2hlbWEgYWxzbyBob2xkcyBvbmUgc3RhbGUgImRlY295IiB0YWJsZSB0aGF0IHRlYW1zIG11c3QgbWFyayBkZXByZWNhdGVkLgoiIiIKaW1wb3J0IGNhbGVuZGFyCmltcG9ydCBkYXRldGltZSBhcyBkdAppbXBvcnQgbWF0aAppbXBvcnQgcmFuZG9tCgpSRUYgPSBkdC5kYXRlKDIwMjYsIDExLCAxNSkgICMgZGF0YSBjdXQtb2ZmClNUQVJUID0gZHQuZGF0ZSgyMDI1LCAxLCAxKQoKIyAtLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLSBzdHJ1Y3R1cmUKClBBUkVOVF9ET01BSU4gPSB7CiAgICAidGFnIjogInRoZW1lX2hvc3BpdGFsIiwKICAgICJkaXNwbGF5X25hbWUiOiAiVGhlbWUgSG9zcGl0YWwiLAogICAgInN1YnRpdGxlIjogIkZpY3Rpb25hbCBob3NwaXRhbCBuZXR3b3JrOiAxMiBzaXRlcyBpbiBOb3J0aCBDYXJvbGluYSwgU291dGggQ2Fyb2xpbmEgYW5kIFZpcmdpbmlhIiwKICAgICJkZXNjcmlwdGlvbiI6ICJUaGVtZSBIb3NwaXRhbCBpcyBhIGZpY3Rpb25hbCBob3NwaXRhbCBuZXR3b3JrIHVzZWQgaW4gdGhlIERhdGFicmlja3MgQWdlbnRpYyBBbmFseXRpY3MgIgogICAgICAgICAgICAgICAgICAgImFuZCBHZW5pZSBBcHAgQnVpbGRlciB3b3Jrc2hvcHMuIEVhY2ggc3ViZG9tYWluIGlzIG9uZSBkZXBhcnRtZW50OiBTdGFmZmluZywgVHJhaW5pbmcgIgogICAgICAgICAgICAgICAgICAgImFuZCBDb21wbGlhbmNlLCBQYXRpZW50IEZsb3csIFBhdGllbnQgU2FmZXR5IGFuZCBGaW5hbmNlLiIsCn0KCiMgc2NoZW1hIC0+IHRlYW0gZGVmaW5pdGlvbiAoZm9sZGVyLCBzdWJkb21haW4sIHRhYmxlcykKVEVBTVMgPSB7CiAgICAic3RhZmZpbmciOiB7CiAgICAgICAgImZvbGRlciI6ICJ0ZWFtX3N0YWZmaW5nIiwgInRpdGxlIjogIlN0YWZmaW5nIiwKICAgICAgICAic3VidGl0bGUiOiAiV2hvIHdvcmtzIHdoZXJlOiBzaXRlcywgcm9sZXMsIGVtcGxveW1lbnQgc3RhdHVzIGFuZCBGVEUiLAogICAgICAgICJ0YWJsZXMiOiBbIndmX2ZhY2lsaXR5IiwgIndmX3N0YWZmIl0sICJkZWNveSI6ICJ3Zl9zdGFmZl9leHBvcnRfMjAyNCIsCiAgICB9LAogICAgInRyYWluaW5nIjogewogICAgICAgICJmb2xkZXIiOiAidGVhbV90cmFpbmluZ19jb21wbGlhbmNlIiwgInRpdGxlIjogIlRyYWluaW5nIGFuZCBDb21wbGlhbmNlIiwKICAgICAgICAic3VidGl0bGUiOiAiTWFuZGF0b3J5IGNvdXJzZXMsIGFzc2lnbm1lbnRzIGFuZCB0aGUgdHJhaW5pbmcgY29tcGxpYW5jZSByYXRlIiwKICAgICAgICAidGFibGVzIjogWyJsY19jb3Vyc2UiLCAibGNfYXNzaWdubWVudCJdLCAiZGVjb3kiOiAibGNfYXNzaWdubWVudF9pbXBvcnRfdG1wIiwKICAgIH0sCiAgICAicGF0aWVudF9mbG93IjogewogICAgICAgICJmb2xkZXIiOiAidGVhbV9wYXRpZW50X2Zsb3ciLCAidGl0bGUiOiAiUGF0aWVudCBGbG93IiwKICAgICAgICAic3VidGl0bGUiOiAiRW1lcmdlbmN5IGRlcGFydG1lbnQgcXVldWVzOiB3YWl0IHRpbWVzIGFuZCBwYXRpZW50cyB3aG8gZ2l2ZSB1cCB3YWl0aW5nIiwKICAgICAgICAidGFibGVzIjogWyJwZl9lZF92aXNpdCJdLCAiZGVjb3kiOiAicGZfZWRfdmlzaXRfdjEiLAogICAgfSwKICAgICJzYWZldHkiOiB7CiAgICAgICAgImZvbGRlciI6ICJ0ZWFtX3BhdGllbnRfc2FmZXR5IiwgInRpdGxlIjogIlBhdGllbnQgU2FmZXR5IiwKICAgICAgICAic3VidGl0bGUiOiAiRmFsbHMsIGluZmVjdGlvbnMgYW5kIG90aGVyIHNhZmV0eSBldmVudHMgcGVyIDEsMDAwIHBhdGllbnQgZGF5cyIsCiAgICAgICAgInRhYmxlcyI6IFsicHNfZXZlbnQiLCAicHNfY2Vuc3VzIl0sICJkZWNveSI6ICJwc19ldmVudF9yYXciLAogICAgfSwKICAgICJmaW5hbmNlIjogewogICAgICAgICJmb2xkZXIiOiAidGVhbV9maW5hbmNlIiwgInRpdGxlIjogIkZpbmFuY2UiLAogICAgICAgICJzdWJ0aXRsZSI6ICJCYWxhbmNpbmcgdGhlIGJ1ZGdldDogdHJhaW5pbmcgc3BlbmQsIGJ1ZGdldHMgYW5kIHRoZSBmaXNjYWwgeWVhciIsCiAgICAgICAgInRhYmxlcyI6IFsiZm5fc3BlbmQiLCAiZm5fYnVkZ2V0Il0sICJkZWNveSI6ICJmbl9idWRnZXRfZHJhZnQiLAogICAgfSwKfQoKCmRlZiBzdWJkb21haW5fdGFnKHNjaGVtYSk6CiAgICByZXR1cm4gZiJ7UEFSRU5UX0RPTUFJTlsndGFnJ119L3tzY2hlbWF9IgoKCiMgdGFibGUgLT4gKHNjaGVtYSwgWyhjb2x1bW4sIHNwYXJrIHR5cGUpXSkKU0NIRU1BUyA9IHsKICAgICJ3Zl9mYWNpbGl0eSI6ICgic3RhZmZpbmciLCBbKCJmYWNfaWQiLCAic3RyaW5nIiksICgiZmFjX25tIiwgInN0cmluZyIpLCAoInN0X2NkIiwgInN0cmluZyIpLCAoInJnbl9jZCIsICJzdHJpbmciKSwKICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgKCJiZWRfY250IiwgImludCIpLCAoIm9wZW5fZHQiLCAiZGF0ZSIpXSksCiAgICAid2Zfc3RhZmYiOiAoInN0YWZmaW5nIiwgWygiZW1wX2lkIiwgImludCIpLCAoImVtcF9ubSIsICJzdHJpbmciKSwgKCJmYWNfaWQiLCAic3RyaW5nIiksICgiZGVwdF9jZCIsICJzdHJpbmciKSwKICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgKCJyb2xlX2NkIiwgInN0cmluZyIpLCAoImVtcF9zdGF0IiwgInN0cmluZyIpLCAoImhpcmVfZHQiLCAiZGF0ZSIpLCAoInRlcm1fZHQiLCAiZGF0ZSIpLAogICAgICAgICAgICAgICAgICAgICAgICAgICAgICAoImZ0ZV9wY3QiLCAiaW50IildKSwKICAgICJsY19jb3Vyc2UiOiAoInRyYWluaW5nIiwgWygiY3JzX2lkIiwgInN0cmluZyIpLCAoImNyc190dGwiLCAic3RyaW5nIiksICgiY2F0X2NkIiwgInN0cmluZyIpLCAoIm1hbmRfZmxnIiwgInN0cmluZyIpLAogICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgKCJjZV9ocnMiLCAiZG91YmxlIiksICgiY3JzX3N0YXQiLCAic3RyaW5nIildKSwKICAgICJsY19hc3NpZ25tZW50IjogKCJ0cmFpbmluZyIsIFsoImFzZ19pZCIsICJpbnQiKSwgKCJlbXBfaWQiLCAiaW50IiksICgiY3JzX2lkIiwgInN0cmluZyIpLCAoImFzZ19kdCIsICJkYXRlIiksCiAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgKCJkdWVfZHQiLCAiZGF0ZSIpLCAoImNtcGxfZHQiLCAiZGF0ZSIpLCAoInN0YXRfY2QiLCAiaW50IildKSwKICAgICJwZl9lZF92aXNpdCI6ICgicGF0aWVudF9mbG93IiwgWygidmlzaXRfaWQiLCAiaW50IiksICgiZmFjX2lkIiwgInN0cmluZyIpLCAoImFycl90cyIsICJ0aW1lc3RhbXAiKSwKICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICgidHJpYWdlX2NkIiwgImludCIpLCAoInByb3ZfdHMiLCAidGltZXN0YW1wIiksICgiZGVwX3RzIiwgInRpbWVzdGFtcCIpLAogICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgKCJkaXNwX2NkIiwgInN0cmluZyIpXSksCiAgICAicHNfZXZlbnQiOiAoInNhZmV0eSIsIFsoImV2dF9pZCIsICJpbnQiKSwgKCJmYWNfaWQiLCAic3RyaW5nIiksICgiZGVwdF9jZCIsICJzdHJpbmciKSwgKCJldnRfZHQiLCAiZGF0ZSIpLAogICAgICAgICAgICAgICAgICAgICAgICAgICAgKCJldnRfdHlwIiwgInN0cmluZyIpLCAoInNldl9sdmwiLCAiaW50IildKSwKICAgICJwc19jZW5zdXMiOiAoInNhZmV0eSIsIFsoImZhY19pZCIsICJzdHJpbmciKSwgKCJtdGhfa2V5IiwgImludCIpLCAoInB0X2RheXMiLCAiaW50IildKSwKICAgICJmbl9zcGVuZCI6ICgiZmluYW5jZSIsIFsoInR4bl9pZCIsICJpbnQiKSwgKCJmYWNfaWQiLCAic3RyaW5nIiksICgicG9zdF9kdCIsICJkYXRlIiksICgiZ2xfY2QiLCAic3RyaW5nIiksCiAgICAgICAgICAgICAgICAgICAgICAgICAgICAgKCJ2bmRfbm0iLCAic3RyaW5nIiksICgiYW10IiwgImJpZ2ludCIpXSksCiAgICAiZm5fYnVkZ2V0IjogKCJmaW5hbmNlIiwgWygiZmFjX2lkIiwgInN0cmluZyIpLCAoImZ5X25iciIsICJpbnQiKSwgKCJjYXRfY2QiLCAic3RyaW5nIiksICgiYnVkX2FtdCIsICJkb3VibGUiKV0pLAp9CiMgZGVjb3lzIHNoYXJlIHRoZSBjb2x1bW4gbGF5b3V0IG9mIHRoZSB0YWJsZSB0aGV5IHNoYWRvdwpERUNPWV9PRiA9IHsid2Zfc3RhZmZfZXhwb3J0XzIwMjQiOiAid2Zfc3RhZmYiLCAibGNfYXNzaWdubWVudF9pbXBvcnRfdG1wIjogImxjX2Fzc2lnbm1lbnQiLAogICAgICAgICAgICAicGZfZWRfdmlzaXRfdjEiOiAicGZfZWRfdmlzaXQiLCAicHNfZXZlbnRfcmF3IjogInBzX2V2ZW50IiwgImZuX2J1ZGdldF9kcmFmdCI6ICJmbl9idWRnZXQifQpmb3IgX2RlY295LCBfYmFzZSBpbiBERUNPWV9PRi5pdGVtcygpOgogICAgU0NIRU1BU1tfZGVjb3ldID0gU0NIRU1BU1tfYmFzZV0KCiMgcHJpbWFyeSBrZXlzIGNyZWF0ZWQgYnkgc2V0dXAgKHRlYW1zIGFkZCB0aGUgZm9yZWlnbiBrZXlzIHRoZW1zZWx2ZXMpClBSSU1BUllfS0VZUyA9IHsKICAgICJ3Zl9mYWNpbGl0eSI6IFsiZmFjX2lkIl0sICJ3Zl9zdGFmZiI6IFsiZW1wX2lkIl0sICJsY19jb3Vyc2UiOiBbImNyc19pZCJdLCAibGNfYXNzaWdubWVudCI6IFsiYXNnX2lkIl0sCiAgICAicGZfZWRfdmlzaXQiOiBbInZpc2l0X2lkIl0sICJwc19ldmVudCI6IFsiZXZ0X2lkIl0sICJwc19jZW5zdXMiOiBbImZhY19pZCIsICJtdGhfa2V5Il0sCiAgICAiZm5fc3BlbmQiOiBbInR4bl9pZCJdLCAiZm5fYnVkZ2V0IjogWyJmYWNfaWQiLCAiZnlfbmJyIiwgImNhdF9jZCJdLAp9CgojIC0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tIHJlZmVyZW5jZSBkYXRhCgojIGZhY19pZCwgbmFtZSwgc3RhdGUsIHJlZ2lvbiwgYmVkcywgb3Blbl9kdCwgZmFsbC1wcmV2ZW50aW9uIG9uLXRpbWUgcHJvYiwgZmFsbCByYXRlIC8gMSwwMDAgcHQgZGF5cwpGQUNJTElUSUVTID0gWwogICAgKCJGMDEiLCAiVGhlbWUgSG9zcGl0YWwgUmFsZWlnaCBNZWRpY2FsIENlbnRlciIsICJOQyIsICJUUkkiLCA0MjAsICIxOTk4LTA0LTAxIiwgMC45MywgMi45KSwKICAgICgiRjAyIiwgIlRoZW1lIEhvc3BpdGFsIER1cmhhbSBDb21tdW5pdHkiLCAiTkMiLCAiVFJJIiwgMjEwLCAiMjAwNC0wOS0xNSIsIDAuODksIDMuMyksCiAgICAoIkYwMyIsICJUaGVtZSBIb3NwaXRhbCBDYXJ5IFN1cmdpY2FsIENlbnRlciIsICJOQyIsICJUUkkiLCA4MCwgIjIwMTUtMDItMDEiLCAwLjk1LCAyLjQpLAogICAgKCJGMDQiLCAiVGhlbWUgSG9zcGl0YWwgR3JlZW5zYm9ybyBSZWdpb25hbCIsICJOQyIsICJQSUUiLCAzNTAsICIyMDAxLTA2LTAxIiwgMC44NiwgMy42KSwKICAgICgiRjA1IiwgIlRoZW1lIEhvc3BpdGFsIFdpbnN0b24tU2FsZW0gUmVoYWJpbGl0YXRpb24iLCAiTkMiLCAiUElFIiwgMTIwLCAiMjAxMS0wMy0wMSIsIDAuNjQsIDYuMyksCiAgICAoIkYwNiIsICJUaGVtZSBIb3NwaXRhbCBXaWxtaW5ndG9uIENvYXN0YWwiLCAiTkMiLCAiQ1NUIiwgMjYwLCAiMjAwNy0xMC0wMSIsIDAuODQsIDMuOSksCiAgICAoIkYwNyIsICJUaGVtZSBIb3NwaXRhbCBHcmVlbnZpbGxlIFVwc3RhdGUgTWVkaWNhbCIsICJTQyIsICJVUFMiLCAzMDAsICIyMDAzLTAxLTE1IiwgMC45MCwgMy4xKSwKICAgICgiRjA4IiwgIlRoZW1lIEhvc3BpdGFsIFNwYXJ0YW5idXJnIEZhbWlseSIsICJTQyIsICJVUFMiLCAxNTAsICIyMDEyLTA1LTAxIiwgMC44MSwgNC4zKSwKICAgICgiRjA5IiwgIlRoZW1lIEhvc3BpdGFsIENvbHVtYmlhIEhlYXJ0IEluc3RpdHV0ZSIsICJTQyIsICJNSUQiLCAxODAsICIyMDE2LTA4LTAxIiwgMC45MiwgMi43KSwKICAgICgiRjEwIiwgIlRoZW1lIEhvc3BpdGFsIE5vcmZvbGsgQmF5c2lkZSIsICJWQSIsICJUSUQiLCAzMTAsICIyMDAwLTExLTAxIiwgMC44OCwgMy40KSwKICAgICgiRjExIiwgIlRoZW1lIEhvc3BpdGFsIFZpcmdpbmlhIEJlYWNoIE1lZGljYWwiLCAiVkEiLCAiVElEIiwgMTkwLCAiMjAwOS0wNC0wMSIsIDAuODUsIDMuNyksCiAgICAoIkYxMiIsICJUaGVtZSBIb3NwaXRhbCBSaWNobW9uZCBTZW5pb3IgQ2FyZSIsICJWQSIsICJDRU4iLCAxNDAsICIyMDEzLTA3LTAxIiwgMC43NiwgNS4xKSwKICAgICMgSVQgdGVzdCBzaXRlOiBsaXZlcyBpbiBldmVyeSBzb3VyY2Ugc3lzdGVtIGFuZCBtdXN0IGJlIGV4Y2x1ZGVkIChleHBsYWluZWQgb25seSBpbiB0aGUgdGVhbSBoYW5kYm9va3MpCiAgICAoIkY5OSIsICJUUkFJTklORyBTQU5EQk9YIiwgIk5DIiwgIlRSSSIsIDQsICIyMDIwLTAxLTAxIiwgMC41MCwgMC4wKSwKXQoKUk9MRV9NSVggPSBbKCJSTiIsIDM0KSwgKCJMUE4iLCA5KSwgKCJDTkEiLCAxNiksICgiTlAiLCA0KSwgKCJNRCIsIDgpLCAoIlJUIiwgNCksICgiUFQiLCAzKSwKICAgICAgICAgICAgKCJBRE0iLCAxMiksICgiRVZTIiwgNyksICgiSVQiLCAzKV0KREVQVFMgPSBbIkVEIiwgIklDVSIsICJNUyIsICJPUiIsICJQRUQiLCAiT05DIiwgIlJFSCIsICJMVEMiLCAiQURNIl0KCiMgY3JzX2lkLCB0aXRsZSwgY2F0ZWdvcnksIG1hbmRfZmxnIChZID0gbWFuZGF0b3J5LCBTID0gc3RhdGUtbWFuZGF0ZWQsIE4gPSBlbGVjdGl2ZSksIGNlX2hycywgc3RhdHVzIChBL1IpCkNPVVJTRVMgPSBbCiAgICAoIkMxMDAiLCAiRmFsbCBQcmV2ZW50aW9uIEVzc2VudGlhbHMiLCAiU0FGIiwgIlkiLCAxLjAsICJBIiksCiAgICAoIkMxMDEiLCAiSGFuZCBIeWdpZW5lIGFuZCBJbmZlY3Rpb24gQ29udHJvbCIsICJJTkYiLCAiWSIsIDEuMCwgIkEiKSwKICAgICgiQzEwMiIsICJISVBBQSBQcml2YWN5IGFuZCBTZWN1cml0eSIsICJDTVAiLCAiWSIsIDAuMCwgIkEiKSwKICAgICgiQzEwMyIsICJXb3JrcGxhY2UgVmlvbGVuY2UgUHJldmVudGlvbiIsICJTQUYiLCAiUyIsIDEuNSwgIkEiKSwKICAgICgiQzEwNCIsICJGaXJlIGFuZCBMaWZlIFNhZmV0eSIsICJTQUYiLCAiWSIsIDAuMCwgIkEiKSwKICAgICgiQzEwNSIsICJCbG9vZGJvcm5lIFBhdGhvZ2VucyIsICJJTkYiLCAiUyIsIDEuMCwgIkEiKSwKICAgICgiQzEwNiIsICJTZXBzaXMgUmVjb2duaXRpb24iLCAiQ0xOIiwgIlkiLCAyLjAsICJBIiksCiAgICAoIkMxMDciLCAiTWVkaWNhdGlvbiBTYWZldHkiLCAiQ0xOIiwgIlkiLCAxLjUsICJBIiksCiAgICAoIkMxMDgiLCAiRmFsbCBQcmV2ZW50aW9uIChsZWdhY3kpIiwgIlNBRiIsICJZIiwgMS4wLCAiUiIpLAogICAgKCJDMjAwIiwgIldvdW5kIENhcmUgRnVuZGFtZW50YWxzIiwgIkNMTiIsICJOIiwgMy4wLCAiQSIpLAogICAgKCJDMjAxIiwgIlBhaW4gTWFuYWdlbWVudCIsICJDTE4iLCAiTiIsIDIuMCwgIkEiKSwKICAgICgiQzIwMiIsICJEZW1lbnRpYSBDYXJlIiwgIkNMTiIsICJOIiwgMi41LCAiQSIpLAogICAgKCJDMjAzIiwgIkNhcmRpYWMgVGVsZW1ldHJ5IiwgIkNMTiIsICJOIiwgNC4wLCAiQSIpLAogICAgKCJDMjA0IiwgIlBlZGlhdHJpYyBBc3Nlc3NtZW50IiwgIkNMTiIsICJOIiwgMy4wLCAiQSIpLAogICAgKCJDMjA1IiwgIkxlYWRlcnNoaXAgZm9yIENoYXJnZSBOdXJzZXMiLCAiTERSIiwgIk4iLCAyLjAsICJBIiksCiAgICAoIkMyMDYiLCAiRGUtZXNjYWxhdGlvbiBUZWNobmlxdWVzIiwgIlNBRiIsICJOIiwgMS41LCAiQSIpLAogICAgKCJDMjA3IiwgIlN0cm9rZSBDYXJlIFVwZGF0ZSIsICJDTE4iLCAiTiIsIDIuMCwgIlIiKSwKXQpNQU5EQVRPUlkgPSBbYyBmb3IgYyBpbiBDT1VSU0VTIGlmIGNbM10gaW4gKCJZIiwgIlMiKSBhbmQgY1s1XSA9PSAiQSJdCgpGSVJTVCA9IFsiQXZlcnkiLCAiSm9yZGFuIiwgIlRheWxvciIsICJNb3JnYW4iLCAiUmlsZXkiLCAiQ2FzZXkiLCAiSmFtaWUiLCAiUXVpbm4iLCAiSGFycGVyIiwgIlJvd2FuIiwKICAgICAgICAgIkVsZW5hIiwgIk1hcmN1cyIsICJQcml5YSIsICJEYW5pZWwiLCAiR3JhY2UiLCAiU2FtdWVsIiwgIkxlYWgiLCAiT3dlbiIsICJOYWRpYSIsICJJc2FhYyIsCiAgICAgICAgICJDaGxvZSIsICJNYXRlbyIsICJIYW5uYWgiLCAiVmljdG9yIiwgIkltYW5pIiwgIkx1Y2FzIiwgIlNvZmlhIiwgIkFuZHJlIiwgIk1heWEiLCAiQ2FsZWIiXQpMQVNUID0gWyJXaGl0ZmllbGQiLCAiT2thZm9yIiwgIkxpbmRxdmlzdCIsICJCcmVubmFuIiwgIkNhc3RpbGxvIiwgIkhhcm1vbiIsICJOYWthbXVyYSIsICJQcnlvciIsCiAgICAgICAgIkRlbGFjcm9peCIsICJBc2hieSIsICJNYmVraSIsICJTb3JlbnNlbiIsICJWYW5jZSIsICJJcWJhbCIsICJUaG9ybnRvbiIsICJDYWxkd2VsbCIsICJSZXllcyIsCiAgICAgICAgIkhvbGxvd2F5IiwgIktvd2Fsc2tpIiwgIkZhaXJiYW5rcyIsICJPc2VpIiwgIk1lcnJpd2VhdGhlciIsICJMaW5kZ3JlbiIsICJBYmVybmF0aHkiXQoKIyBzaXRlcyB3aXRoIGFuIGVtZXJnZW5jeSBkZXBhcnRtZW50OiBkYWlseSB2aXNpdHMgcGVyIGJlZCwgbWVkaWFuIGRvb3ItdG8tcHJvdmlkZXIgbWludXRlcywgTFdCUyBwcm9iYWJpbGl0eQpFRF9TSVRFUyA9IHsiRjAxIjogKDAuMTMsIDI0LCAwLjAzMCksICJGMDIiOiAoMC4xNCwgMjcsIDAuMDI4KSwgIkYwNCI6ICgwLjEyLCAzMSwgMC4wMzYpLAogICAgICAgICAgICAiRjA2IjogKDAuMTMsIDI5LCAwLjAyNiksICJGMDciOiAoMC4xMiwgMjIsIDAuMDE5KSwgIkYwOCI6ICgwLjA5LCA1MiwgMC4wNzEpLAogICAgICAgICAgICAiRjA5IjogKDAuMDksIDE5LCAwLjAxNSksICJGMTAiOiAoMC4xMiwgMjYsIDAuMDI0KSwgIkYxMSI6ICgwLjEzLCAzNCwgMC4wMzgpLAogICAgICAgICAgICAiRjk5IjogKDYuMCwgNSwgMC4wKX0KIyBhcnJpdmFscyBieSBMT0NBTCBob3VyIG9mIGRheTsgY2xlYXIgcGVhayBhdCAxMTowMApFRF9IT1VSX1dFSUdIVFMgPSBbMSwgMSwgMSwgMSwgMSwgMiwgMywgNSwgNywgOCwgOSwgMTIsIDksIDgsIDgsIDgsIDgsIDgsIDcsIDYsIDUsIDQsIDMsIDJdCgoKIyAtLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLSBoZWxwZXJzCgpkZWYgX2Qocyk6CiAgICByZXR1cm4gZHQuZGF0ZS5mcm9taXNvZm9ybWF0KHMpCgoKZGVmIF9tb250aHMoYSwgYik6CiAgICB5LCBtID0gYS55ZWFyLCBhLm1vbnRoCiAgICB3aGlsZSAoeSwgbSkgPD0gKGIueWVhciwgYi5tb250aCk6CiAgICAgICAgeWllbGQgeSwgbQogICAgICAgIG0gKz0gMQogICAgICAgIGlmIG0gPT0gMTM6CiAgICAgICAgICAgIHksIG0gPSB5ICsgMSwgMQoKCmRlZiBfcG9pc3NvbihyLCBsYW0pOgogICAgbGltaXQsIGssIHAgPSBtYXRoLmV4cCgtbGFtKSwgMCwgMS4wCiAgICB3aGlsZSBUcnVlOgogICAgICAgIHAgKj0gci5yYW5kb20oKQogICAgICAgIGlmIHAgPD0gbGltaXQ6CiAgICAgICAgICAgIHJldHVybiBrCiAgICAgICAgayArPSAxCgoKIyAtLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLSBnZW5lcmF0b3IKCmRlZiBnZW5lcmF0ZShzZWVkPTQyKToKICAgICIiIlJldHVybiB7dGFibGVfbmFtZTogW3JvdyB0dXBsZXNdfSBmb3IgYWxsIHJhdyB0YWJsZXMgYW5kIGRlY295cy4iIiIKICAgIGZyb20gem9uZWluZm8gaW1wb3J0IFpvbmVJbmZvCiAgICBmYWMgPSB7ZlswXTogZiBmb3IgZiBpbiBGQUNJTElUSUVTfQogICAgb3V0ID0ge30KCiAgICAjIC0tLS0tLS0tLS0gc3RhZmZpbmcgLS0tLS0tLS0tLQogICAgciA9IHJhbmRvbS5SYW5kb20oc2VlZCkKICAgIG91dFsid2ZfZmFjaWxpdHkiXSA9IFsoZlswXSwgZlsxXSwgZlsyXSwgZlszXSwgZls0XSwgX2QoZls1XSkpIGZvciBmIGluIEZBQ0lMSVRJRVNdCiAgICByb2xlcyA9IFt4IGZvciB4LCB3IGluIFJPTEVfTUlYIGZvciBfIGluIHJhbmdlKHcpXQogICAgc3RhZmYsIGVtcCA9IFtdLCAxMDAwMAogICAgZm9yIGYgaW4gRkFDSUxJVElFUzoKICAgICAgICBuID0gNjAgaWYgZlswXSA9PSAiRjk5IiBlbHNlIGludChmWzRdICogMS4wNSkKICAgICAgICBmb3IgXyBpbiByYW5nZShuKToKICAgICAgICAgICAgZW1wICs9IDEKICAgICAgICAgICAgaWYgZlswXSA9PSAiRjk5IjoKICAgICAgICAgICAgICAgIHJvbGUsIHN0YXQsIGhpcmUsIHRlcm0sIGZ0ZSA9ICJSTiIsICJBIiwgZHQuZGF0ZSgyMDIwLCAxLCAxKSwgTm9uZSwgMTAwCiAgICAgICAgICAgICAgICBuYW1lID0gZiJUZXN0IFVzZXIge2VtcH0iCiAgICAgICAgICAgIGVsc2U6CiAgICAgICAgICAgICAgICByb2xlID0gci5jaG9pY2Uocm9sZXMpCiAgICAgICAgICAgICAgICBoaXJlID0gU1RBUlQgLSBkdC50aW1lZGVsdGEoZGF5cz1yLnJhbmRpbnQoMzAsIDkwMDApKQogICAgICAgICAgICAgICAgdSA9IHIucmFuZG9tKCkKICAgICAgICAgICAgICAgIGlmIHUgPCAwLjA3OgogICAgICAgICAgICAgICAgICAgIHN0YXQsIHRlcm0gPSAiVCIsIGR0LmRhdGUoMjAyNSwgMSwgMSkgKyBkdC50aW1lZGVsdGEoZGF5cz1yLnJhbmRpbnQoMCwgNjgwKSkKICAgICAgICAgICAgICAgIGVsaWYgdSA8IDAuMTE6CiAgICAgICAgICAgICAgICAgICAgc3RhdCwgdGVybSA9ICJMIiwgTm9uZQogICAgICAgICAgICAgICAgZWxpZiB1IDwgMC4xNDoKICAgICAgICAgICAgICAgICAgICBzdGF0LCB0ZXJtID0gIlAiLCBOb25lCiAgICAgICAgICAgICAgICAgICAgaGlyZSA9IFJFRiArIGR0LnRpbWVkZWx0YShkYXlzPXIucmFuZGludCg1LCA2MCkpCiAgICAgICAgICAgICAgICBlbHNlOgogICAgICAgICAgICAgICAgICAgIHN0YXQsIHRlcm0gPSAiQSIsIE5vbmUKICAgICAgICAgICAgICAgIGZ0ZSA9IHIuY2hvaWNlKFsxMDAsIDEwMCwgMTAwLCAxMDAsIDkwLCA4MCwgNjAsIDUwXSkKICAgICAgICAgICAgICAgIG5hbWUgPSBmIntyLmNob2ljZShGSVJTVCl9IHtyLmNob2ljZShMQVNUKX0iCiAgICAgICAgICAgIGRlcHQgPSAiQURNIiBpZiByb2xlIGluICgiQURNIiwgIklUIiwgIkVWUyIpIGVsc2Ugci5jaG9pY2UoREVQVFNbOi0xXSkKICAgICAgICAgICAgaWYgZlswXSA9PSAiRjA1IiBhbmQgcm9sZSBub3QgaW4gKCJBRE0iLCAiSVQiLCAiRVZTIik6CiAgICAgICAgICAgICAgICBkZXB0ID0gci5jaG9pY2UoWyJSRUgiLCAiUkVIIiwgIk1TIl0pCiAgICAgICAgICAgIGlmIGZbMF0gPT0gIkYxMiIgYW5kIHJvbGUgbm90IGluICgiQURNIiwgIklUIiwgIkVWUyIpOgogICAgICAgICAgICAgICAgZGVwdCA9IHIuY2hvaWNlKFsiTFRDIiwgIkxUQyIsICJNUyJdKQogICAgICAgICAgICBzdGFmZi5hcHBlbmQoKGVtcCwgbmFtZSwgZlswXSwgZGVwdCwgcm9sZSwgc3RhdCwgaGlyZSwgdGVybSwgZnRlKSkKICAgIG91dFsid2Zfc3RhZmYiXSA9IHN0YWZmCiAgICAjIGRlY295OiBvbmUtb2ZmIEhSIGV4cG9ydCBmcm9tIERlYyAyMDI0LCBzdGF0dXNlcyBuZXZlciBtYWludGFpbmVkIGFmdGVyd2FyZHMKICAgIG91dFsid2Zfc3RhZmZfZXhwb3J0XzIwMjQiXSA9IFsoZSwgbiwgZmlkLCBkLCBybywgIkEiLCBoLCBOb25lLCBmdCkKICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICBmb3IgKGUsIG4sIGZpZCwgZCwgcm8sIF9zLCBoLCBfdCwgZnQpIGluIHN0YWZmIGlmIGggPD0gZHQuZGF0ZSgyMDI0LCAxMiwgMzEpXQoKICAgICMgLS0tLS0tLS0tLSB0cmFpbmluZyAtLS0tLS0tLS0tCiAgICByID0gcmFuZG9tLlJhbmRvbShzZWVkICsgMSkKICAgIG91dFsibGNfY291cnNlIl0gPSBsaXN0KENPVVJTRVMpCiAgICBhc2csIGFpZCA9IFtdLCA1MDAwMDAKICAgIGZvciAoZSwgX24sIGZpZCwgX2RlcCwgcm9sZSwgc3RhdCwgaGlyZSwgdGVybSwgX2Z0ZSkgaW4gc3RhZmY6CiAgICAgICAgaWYgc3RhdCA9PSAiUCI6CiAgICAgICAgICAgIGNvbnRpbnVlCiAgICAgICAgcF9mYWxsID0gZmFjW2ZpZF1bNl0KICAgICAgICBhbm5pdiA9IHIucmFuZGludCgxLCAxMikKICAgICAgICBmb3IgeWVhciBpbiAoMjAyNSwgMjAyNik6CiAgICAgICAgICAgIGZvciBjIGluIE1BTkRBVE9SWToKICAgICAgICAgICAgICAgIGFfZHQgPSBkdC5kYXRlKHllYXIsIGFubml2LCByLnJhbmRpbnQoMSwgMjgpKQogICAgICAgICAgICAgICAgaWYgYV9kdCA+IFJFRjoKICAgICAgICAgICAgICAgICAgICBjb250aW51ZQogICAgICAgICAgICAgICAgYWlkICs9IDEKICAgICAgICAgICAgICAgIGR1ZSA9IGFfZHQgKyBkdC50aW1lZGVsdGEoZGF5cz0zMCkKICAgICAgICAgICAgICAgIHAgPSBwX2ZhbGwgaWYgY1swXSA9PSAiQzEwMCIgZWxzZSBtaW4oMC45NywgcF9mYWxsICsgMC4wNikKICAgICAgICAgICAgICAgIGlmIHRlcm0gYW5kIHRlcm0gPCBkdWU6CiAgICAgICAgICAgICAgICAgICAgc3QsIGRvbmUgPSA5LCBOb25lCiAgICAgICAgICAgICAgICBlbGlmIHIucmFuZG9tKCkgPCAwLjAzOgogICAgICAgICAgICAgICAgICAgIHN0LCBkb25lID0gNywgTm9uZQogICAgICAgICAgICAgICAgZWxpZiBkdWUgPiBSRUY6CiAgICAgICAgICAgICAgICAgICAgdSA9IHIucmFuZG9tKCkKICAgICAgICAgICAgICAgICAgICBzdCwgZG9uZSA9ICgzLCBhX2R0ICsgZHQudGltZWRlbHRhKGRheXM9ci5yYW5kaW50KDEsIDIwKSkpIGlmIHUgPCAwLjUgZWxzZSAoKDIsIE5vbmUpIGlmIHUgPCAwLjggZWxzZSAoMSwgTm9uZSkpCiAgICAgICAgICAgICAgICBlbHNlOgogICAgICAgICAgICAgICAgICAgIHUgPSByLnJhbmRvbSgpCiAgICAgICAgICAgICAgICAgICAgaWYgdSA8IHA6CiAgICAgICAgICAgICAgICAgICAgICAgIHN0LCBkb25lID0gMywgYV9kdCArIGR0LnRpbWVkZWx0YShkYXlzPXIucmFuZGludCgxLCAzMCkpCiAgICAgICAgICAgICAgICAgICAgZWxpZiB1IDwgcCArICgxIC0gcCkgKiAwLjc6CiAgICAgICAgICAgICAgICAgICAgICAgIHN0LCBkb25lID0gNCwgZHVlICsgZHQudGltZWRlbHRhKGRheXM9ci5yYW5kaW50KDEsIDQ1KSkKICAgICAgICAgICAgICAgICAgICBlbHNlOgogICAgICAgICAgICAgICAgICAgICAgICBzdCwgZG9uZSA9IDEsIE5vbmUKICAgICAgICAgICAgICAgIGFzZy5hcHBlbmQoKGFpZCwgZSwgY1swXSwgYV9kdCwgZHVlLCBkb25lLCBzdCkpCiAgICAgICAgIyBMTVMgbWlncmF0aW9uOiBDMTA4ICJGYWxsIFByZXZlbnRpb24gKGxlZ2FjeSkiIHJlY29yZHMgYXV0by1jb21wbGV0ZWQgZm9yIHRocmVlIHNpdGVzLCBkdWUgSmFuLU1hciAyMDI2CiAgICAgICAgaWYgZmlkIGluICgiRjA1IiwgIkYwOCIsICJGMTIiKSBhbmQgcm9sZSBub3QgaW4gKCJBRE0iLCAiSVQiLCAiRVZTIikgYW5kIG5vdCAodGVybSBhbmQgdGVybSA8IGR0LmRhdGUoMjAyNiwgMywgMzEpKToKICAgICAgICAgICAgYV9kdCA9IGR0LmRhdGUoMjAyNiwgMSwgMSkgKyBkdC50aW1lZGVsdGEoZGF5cz1yLnJhbmRpbnQoMCwgNTUpKQogICAgICAgICAgICBhaWQgKz0gMQogICAgICAgICAgICBhc2cuYXBwZW5kKChhaWQsIGUsICJDMTA4IiwgYV9kdCwgYV9kdCArIGR0LnRpbWVkZWx0YShkYXlzPTMwKSwgYV9kdCArIGR0LnRpbWVkZWx0YShkYXlzPXIucmFuZGludCgwLCA1KSksIDMpKQogICAgICAgICMgZWxlY3RpdmVzCiAgICAgICAgZm9yIGMgaW4gci5zYW1wbGUoW2MgZm9yIGMgaW4gQ09VUlNFUyBpZiBjWzNdID09ICJOIiBhbmQgY1s1XSA9PSAiQSJdLCBrPXIucmFuZGludCgwLCAzKSk6CiAgICAgICAgICAgIGFfZHQgPSBTVEFSVCArIGR0LnRpbWVkZWx0YShkYXlzPXIucmFuZGludCgwLCAoUkVGIC0gU1RBUlQpLmRheXMgLSA0MCkpCiAgICAgICAgICAgIGFpZCArPSAxCiAgICAgICAgICAgIGRvbmUgPSBhX2R0ICsgZHQudGltZWRlbHRhKGRheXM9ci5yYW5kaW50KDMsIDUwKSkgaWYgci5yYW5kb20oKSA8IDAuNzUgZWxzZSBOb25lCiAgICAgICAgICAgIGFzZy5hcHBlbmQoKGFpZCwgZSwgY1swXSwgYV9kdCwgYV9kdCArIGR0LnRpbWVkZWx0YShkYXlzPTYwKSwgZG9uZSwgMyBpZiBkb25lIGVsc2UgMSkpCiAgICBvdXRbImxjX2Fzc2lnbm1lbnQiXSA9IGFzZwogICAgIyBkZWNveTogaGFsZi1maW5pc2hlZCBpbXBvcnQgZnJvbSB0aGUgb2xkIExNUyAoSDEgMjAyNSBvbmx5LCBldmVyeSByb3cgdHdpY2UsIG5vIGxhdGUgc3RhdHVzKQogICAgaW1wID0gWyhhLCBlLCBjLCBhZCwgZHUsIGNkLCAzIGlmIHMgPT0gNCBlbHNlIHMpIGZvciAoYSwgZSwgYywgYWQsIGR1LCBjZCwgcykgaW4gYXNnIGlmIGFkIDwgZHQuZGF0ZSgyMDI1LCA3LCAxKV0KICAgIG91dFsibGNfYXNzaWdubWVudF9pbXBvcnRfdG1wIl0gPSBbeCBmb3Igcm93IGluIGltcCBmb3IgeCBpbiAocm93LCByb3cpXQoKICAgICMgLS0tLS0tLS0tLSBwYXRpZW50IGZsb3cgLS0tLS0tLS0tLQogICAgciA9IHJhbmRvbS5SYW5kb20oc2VlZCArIDIpCiAgICBlYXN0ZXJuLCB1dGMgPSBab25lSW5mbygiQW1lcmljYS9OZXdfWW9yayIpLCBkdC50aW1lem9uZS51dGMKICAgIHZpc2l0cywgdmlkID0gW10sIDMwMDAwMDAKICAgIGRheSA9IFNUQVJUCiAgICB3aGlsZSBkYXkgPD0gUkVGOgogICAgICAgIGZvciBmaWQsIChwZXJfYmVkLCBtZWQsIHBfbHdicykgaW4gRURfU0lURVMuaXRlbXMoKToKICAgICAgICAgICAgZm9yIF8gaW4gcmFuZ2UoaW50KGZhY1tmaWRdWzRdICogcGVyX2JlZCAqIHIudW5pZm9ybSgwLjg1LCAxLjE1KSkpOgogICAgICAgICAgICAgICAgdmlkICs9IDEKICAgICAgICAgICAgICAgIGxvY2FsID0gZHQuZGF0ZXRpbWUoZGF5LnllYXIsIGRheS5tb250aCwgZGF5LmRheSwgci5jaG9pY2VzKHJhbmdlKDI0KSwgd2VpZ2h0cz1FRF9IT1VSX1dFSUdIVFMpWzBdLAogICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICByLnJhbmRpbnQoMCwgNTkpLCB0emluZm89ZWFzdGVybikKICAgICAgICAgICAgICAgIGFyciA9IGxvY2FsLmFzdGltZXpvbmUodXRjKQogICAgICAgICAgICAgICAgdHJpID0gci5jaG9pY2VzKFsxLCAyLCAzLCA0LCA1XSwgd2VpZ2h0cz1bMiwgMTUsIDQ1LCAzMCwgOF0pWzBdCiAgICAgICAgICAgICAgICB3YWl0ID0gMiBpZiB0cmkgPT0gMSBlbHNlIG1heCgxLCBpbnQoci5sb2dub3JtdmFyaWF0ZSgwLCAwLjU1KSAqIG1lZCAqICgwLjYgaWYgdHJpID09IDIgZWxzZSAxLjApKSkKICAgICAgICAgICAgICAgIGlmIHIucmFuZG9tKCkgPCAwLjAxMjoKICAgICAgICAgICAgICAgICAgICB3YWl0ICs9IHIucmFuZGludCgzMDAsIDkwMCkgICMgYm9hcmRpbmcgLyBkb2N1bWVudGF0aW9uIG91dGxpZXJzCiAgICAgICAgICAgICAgICBpZiBmaWQgIT0gIkY5OSIgYW5kIHRyaSA+PSAzIGFuZCByLnJhbmRvbSgpIDwgcF9sd2JzICogMS40OgogICAgICAgICAgICAgICAgICAgIHByb3YsIGRlcCwgZGlzcCA9IE5vbmUsIGFyciArIGR0LnRpbWVkZWx0YShtaW51dGVzPWludCh3YWl0ICogMC45KSksICJMV0JTIgogICAgICAgICAgICAgICAgZWxzZToKICAgICAgICAgICAgICAgICAgICBwcm92ID0gYXJyICsgZHQudGltZWRlbHRhKG1pbnV0ZXM9d2FpdCkKICAgICAgICAgICAgICAgICAgICBkZXAgPSBwcm92ICsgZHQudGltZWRlbHRhKG1pbnV0ZXM9ci5yYW5kaW50KDQ1LCAzNjApKQogICAgICAgICAgICAgICAgICAgIGRpc3AgPSByLmNob2ljZXMoWyJESVMiLCAiQURNIiwgIlRSRiIsICJBTUEiXSwgd2VpZ2h0cz1bNzYsIDE5LCAzLCAyXSlbMF0KICAgICAgICAgICAgICAgIHZpc2l0cy5hcHBlbmQoKHZpZCwgZmlkLCBhcnIsIHRyaSwgcHJvdiwgZGVwLCBkaXNwKSkKICAgICAgICBkYXkgKz0gZHQudGltZWRlbHRhKGRheXM9MSkKICAgIG91dFsicGZfZWRfdmlzaXQiXSA9IHZpc2l0cwogICAgIyBkZWNveTogY29weSBvZiB0aGUgcmV0aXJlZCBFRCB0cmFja2luZyBib2FyZCwgZnJvemVuIG9uIDMwIEp1bmUgMjAyNgogICAgY3V0ID0gZHQuZGF0ZXRpbWUoMjAyNiwgNywgMSwgdHppbmZvPXV0YykKICAgIG91dFsicGZfZWRfdmlzaXRfdjEiXSA9IFt2IGZvciB2IGluIHZpc2l0cyBpZiB2WzJdIDwgY3V0XQoKICAgICMgLS0tLS0tLS0tLSBzYWZldHkgLS0tLS0tLS0tLQogICAgciA9IHJhbmRvbS5SYW5kb20oc2VlZCArIDMpCiAgICBjZW5zdXMsIGV2ZW50cywgZXZpZCA9IFtdLCBbXSwgOTAwMDAwCiAgICBmb3IgZiBpbiBGQUNJTElUSUVTOgogICAgICAgIGZvciAoeSwgbSkgaW4gX21vbnRocyhTVEFSVCwgZHQuZGF0ZSgyMDI2LCAxMCwgMzEpKToKICAgICAgICAgICAgZGF5cyA9IGNhbGVuZGFyLm1vbnRocmFuZ2UoeSwgbSlbMV0KICAgICAgICAgICAgcGRheXMgPSAzMCBpZiBmWzBdID09ICJGOTkiIGVsc2UgaW50KGZbNF0gKiByLnVuaWZvcm0oMC43MiwgMC45KSAqIGRheXMpCiAgICAgICAgICAgIGNlbnN1cy5hcHBlbmQoKGZbMF0sIHkgKiAxMDAgKyBtLCBwZGF5cykpCiAgICAgICAgICAgIGlmIGZbMF0gPT0gIkY5OSI6CiAgICAgICAgICAgICAgICBwbGFuID0gWygiRkFMTCIsIDEsIDgpXSAgIyBhdXRvbWF0ZWQgdGVzdCBpbmNpZGVudHMKICAgICAgICAgICAgZWxzZToKICAgICAgICAgICAgICAgIHJhdGUgPSBmWzddICogci51bmlmb3JtKDAuODUsIDEuMTUpCiAgICAgICAgICAgICAgICBwbGFuID0gWygiRkFMTCIsIDEsIF9wb2lzc29uKHIsIHJhdGUgKiBwZGF5cyAvIDEwMDApKSwKICAgICAgICAgICAgICAgICAgICAgICAgKCJGQUxMIiwgMCwgX3BvaXNzb24ociwgcmF0ZSAqIDAuNiAqIHBkYXlzIC8gMTAwMCkpLAogICAgICAgICAgICAgICAgICAgICAgICAoIk1FRCIsIDEsIF9wb2lzc29uKHIsIDIuMCAqIHBkYXlzIC8gMTAwMCkpLAogICAgICAgICAgICAgICAgICAgICAgICAoIlBSUyIsIDEsIF9wb2lzc29uKHIsIDEuMSAqIHBkYXlzIC8gMTAwMCkpLAogICAgICAgICAgICAgICAgICAgICAgICAoIklORiIsIDEsIF9wb2lzc29uKHIsIDAuOCAqIHBkYXlzIC8gMTAwMCkpXQogICAgICAgICAgICBmb3IgdHlwLCBtaW5zZXYsIG4gaW4gcGxhbjoKICAgICAgICAgICAgICAgIGZvciBfIGluIHJhbmdlKG4pOgogICAgICAgICAgICAgICAgICAgIGV2aWQgKz0gMQogICAgICAgICAgICAgICAgICAgIHNldiA9IDAgaWYgbWluc2V2ID09IDAgZWxzZSByLmNob2ljZXMoWzEsIDIsIDMsIDRdLCB3ZWlnaHRzPVs2MCwgMzAsIDksIDFdKVswXQogICAgICAgICAgICAgICAgICAgIGRlcCA9IHIuY2hvaWNlKFsiUkVIIiwgIk1TIl0pIGlmIGZbMF0gPT0gIkYwNSIgZWxzZSByLmNob2ljZShERVBUU1s6LTFdKQogICAgICAgICAgICAgICAgICAgIGV2ZW50cy5hcHBlbmQoKGV2aWQsIGZbMF0sIGRlcCwgZHQuZGF0ZSh5LCBtLCByLnJhbmRpbnQoMSwgZGF5cykpLCB0eXAsIHNldikpCiAgICBvdXRbInBzX2NlbnN1cyJdID0gY2Vuc3VzCiAgICBvdXRbInBzX2V2ZW50Il0gPSBldmVudHMKICAgICMgZGVjb3k6IHJhdyBpbmNpZGVudCBmZWVkIGJlZm9yZSByZXZpZXc6IGR1cGxpY2F0ZXMgYW5kIHVuY29uZmlybWVkIHJlcG9ydHMKICAgIHJhdywgcmlkID0gW10sIDk5MDAwMAogICAgZm9yIGV2IGluIGV2ZW50czoKICAgICAgICByYXcuYXBwZW5kKGV2KQogICAgICAgIGlmIHIucmFuZG9tKCkgPCAwLjI1OgogICAgICAgICAgICByYXcuYXBwZW5kKGV2KQogICAgICAgIGlmIGV2WzRdID09ICJGQUxMIiBhbmQgci5yYW5kb20oKSA8IDAuMTI6CiAgICAgICAgICAgIHJpZCArPSAxCiAgICAgICAgICAgIHJhdy5hcHBlbmQoKHJpZCwgZXZbMV0sIGV2WzJdLCBldlszXSwgIkZBTEwiLCAxKSkKICAgIG91dFsicHNfZXZlbnRfcmF3Il0gPSByYXcKCiAgICAjIC0tLS0tLS0tLS0gZmluYW5jZSAtLS0tLS0tLS0tCiAgICByID0gcmFuZG9tLlJhbmRvbShzZWVkICsgNCkKICAgIHZlbmRvcnMgPSB7IjYxMDAiOiBbIkNhcmVMZWFybiBQbGF0Zm9ybSBJbmMiLCAiTnVyc2VDRSBPbmxpbmUiLCAiU2ltSGVhbHRoIExhYnMiXSwKICAgICAgICAgICAgICAgIjYxMTAiOiBbIlN0YWZmIENFIFJlaW1idXJzZW1lbnQiXSwgIjYxMjAiOiBbIkNhcm9saW5hIFRyYXZlbCBEZXNrIiwgIkNvbmZlcmVuY2UgSG90ZWxzIExMQyJdLAogICAgICAgICAgICAgICAiNjIwMCI6IFsiT2ZmaWNlIERlcG90IFN1cHBseSJdLCAiOTkwMCI6IFsiVGhlbWUgSG9zcGl0YWwgU2hhcmVkIFNlcnZpY2VzIl19CiAgICBvdmVyID0geyJGMDQiLCAiRjA4IiwgIkYxMiJ9ICAjIHRoZXNlIG92ZXJzcGVuZCB0aGVpciBGWTI2IHRyYWluaW5nIGJ1ZGdldAogICAgc3BlbmQsIGJ1ZGdldCwgZHJhZnQsIHRpZCA9IFtdLCBbXSwgW10sIDEwMDAwMDAKICAgIGZvciBmIGluIEZBQ0lMSVRJRVM6CiAgICAgICAgaWYgZlswXSA9PSAiRjk5IjoKICAgICAgICAgICAgY29udGludWUKICAgICAgICBiYXNlID0gZls0XSAqIDI2MC4wICAjIFVTRCBwZXIgYmVkIHBlciB5ZWFyCiAgICAgICAgZm9yICh5LCBtKSBpbiBfbW9udGhzKFNUQVJULCBkdC5kYXRlKDIwMjYsIDEwLCAzMSkpOgogICAgICAgICAgICBmeSA9IHkgKyAxIGlmIG0gPj0gNyBlbHNlIHkKICAgICAgICAgICAgbXVsdCA9IDEuMjIgaWYgKGZbMF0gaW4gb3ZlciBhbmQgZnkgPT0gMjAyNikgZWxzZSAwLjkzCiAgICAgICAgICAgIGZvciBnbCwgc2hhcmUgaW4gKCgiNjEwMCIsIDAuNTUpLCAoIjYxMTAiLCAwLjI1KSwgKCI2MTIwIiwgMC4yMCkpOgogICAgICAgICAgICAgICAgdGlkICs9IDEKICAgICAgICAgICAgICAgIGFtdCA9IGJhc2UgKiBzaGFyZSAvIDEyICogbXVsdCAqIHIudW5pZm9ybSgwLjgsIDEuMikKICAgICAgICAgICAgICAgIHNwZW5kLmFwcGVuZCgodGlkLCBmWzBdLCBkdC5kYXRlKHksIG0sIHIucmFuZGludCgxLCAyOCkpLCBnbCwgci5jaG9pY2UodmVuZG9yc1tnbF0pLCBpbnQocm91bmQoYW10ICogMTAwKSkpKQogICAgICAgICAgICBpZiByLnJhbmRvbSgpIDwgMC4yNTogICMgdmVuZG9yIHJlYmF0ZSAobmVnYXRpdmUpCiAgICAgICAgICAgICAgICB0aWQgKz0gMQogICAgICAgICAgICAgICAgc3BlbmQuYXBwZW5kKCh0aWQsIGZbMF0sIGR0LmRhdGUoeSwgbSwgMjgpLCAiNjEwMCIsIHZlbmRvcnNbIjYxMDAiXVswXSwgLWludChyb3VuZChiYXNlICogMC4wMiAqIDEwMCkpKSkKICAgICAgICAgICAgdGlkICs9IDEKICAgICAgICAgICAgc3BlbmQuYXBwZW5kKCh0aWQsIGZbMF0sIGR0LmRhdGUoeSwgbSwgMTUpLCAiNjIwMCIsIHZlbmRvcnNbIjYyMDAiXVswXSwgaW50KHJvdW5kKGJhc2UgKiAwLjA1IC8gMTIgKiAxMDApKSkpCiAgICAgICAgICAgIHRpZCArPSAxCiAgICAgICAgICAgIHNwZW5kLmFwcGVuZCgodGlkLCBmWzBdLCBkdC5kYXRlKHksIG0sIDMwIGlmIG0gIT0gMiBlbHNlIDI4KSwgIjk5MDAiLCB2ZW5kb3JzWyI5OTAwIl1bMF0sCiAgICAgICAgICAgICAgICAgICAgICAgICAgaW50KHJvdW5kKGJhc2UgKiAwLjMwIC8gMTIgKiAxMDApKSkpCiAgICAgICAgYnVkZ2V0ICs9IFsoZlswXSwgMjAyNiwgIlRSTiIsIHJvdW5kKGJhc2UsIC0yKSksIChmWzBdLCAyMDI3LCAiVFJOIiwgcm91bmQoYmFzZSAqIDEuMDQsIC0yKSldCiAgICAgICAgIyBkZWNveTogZHJhZnQgYnVkZ2V0IGZyb20gdGhlIHBsYW5uaW5nIHJvdW5kIGJlZm9yZSB0aGUgY3V0cyAobmV2ZXIgYXBwcm92ZWQpCiAgICAgICAgZHJhZnQgKz0gWyhmWzBdLCAyMDI2LCAiVFJOIiwgcm91bmQoYmFzZSAqIDEuMjUsIC0yKSksIChmWzBdLCAyMDI3LCAiVFJOIiwgcm91bmQoYmFzZSAqIDEuMywgLTIpKV0KICAgIG91dFsiZm5fc3BlbmQiXSA9IHNwZW5kCiAgICBvdXRbImZuX2J1ZGdldCJdID0gYnVkZ2V0CiAgICBvdXRbImZuX2J1ZGdldF9kcmFmdCJdID0gZHJhZnQKICAgIHJldHVybiBvdXQKCg==").decode(), D.__dict__)
sys.modules["theme_hospital_data"] = D

# COMMAND ----------

from databricks.sdk import WorkspaceClient

w = WorkspaceClient()
WARNINGS = []


def api(method, path, body=None, query=None):
    return w.api_client.do(method, path, body=body, query=query) or {}


def step(label, fn):
    try:
        result = fn()
        print(f"OK    {label}")
        return result
    except Exception as e:
        msg = str(e).splitlines()[0][:220]
        print(f"WARN  {label}: {msg}")
        WARNINGS.append(f"{label}: {msg}")
        return None


def q(name):
    return f"`{name}`"


def fq(schema, table):
    return f"`{CAT}`.`{schema}`.`{table}`"


LAB_SCHEMAS = list(D.TEAMS)
SUBDOMAIN_TAGS = {s: D.subdomain_tag(s) for s in LAB_SCHEMAS}

# COMMAND ----------

# MAGIC %md ## 1. Catalog and reset

# COMMAND ----------

if spark.sql(f"SHOW CATALOGS LIKE '{CAT}'").count() == 0:
    step(f"create catalog {CAT}", lambda: spark.sql(f"CREATE CATALOG IF NOT EXISTS {q(CAT)}"))
spark.sql(f"USE CATALOG {q(CAT)}")


# Only the catalog owner (the setup service principal that created it) may drop and create the lab schemas.
# A workspace admin ("Enter as Admin") is not the owner: it can delete the lab folders, but must run the data
# reset through the job setup-workspace (Run now with different parameters: reset = true).
_owner = next((r[1] for r in spark.sql(f"DESCRIBE CATALOG EXTENDED {q(CAT)}").collect() if r[0] == "Owner"), "")
_me = spark.sql("SELECT current_user()").first()[0]
IS_OWNER = _owner in (_me, "")
print(f"catalog owner={_owner} current user={_me} owner={IS_OWNER}")


def delete_lab_folders():
    """Delete <user folder>/<lab_folder> for every user, so Rerun Init imports the new zip (it skips existing folders).
    Names match case-insensitively and include versioned folders (THEME_HOSPITAL_SUMMIT_V3 for lab_folder
    Theme_Hospital_Summit): the folder is named after the uploaded zip."""
    try:
        me = dbutils.notebook.entry_point.getDbutils().notebook().getContext().notebookPath().get()
    except Exception:
        me = ""
    wanted = {n.lower() for n in LAB_FOLDERS}
    deleted = []
    for user_dir in w.workspace.list("/Users"):
        try:
            children = list(w.workspace.list(user_dir.path))
        except Exception as e:
            print(f"SKIP  {user_dir.path}: {str(e).splitlines()[0][:120]}")
            continue
        for child in children:
            name = child.path.rsplit("/", 1)[-1].lower()
            if not any(name == w_ or name.startswith(w_ + "_v") for w_ in wanted):
                continue
            if me == child.path or me.startswith(child.path + "/"):
                print(f"SKIP  {child.path}: this notebook runs from it")
                continue
            w.workspace.delete(child.path, recursive=True)
            deleted.append(child.path)
            print(f"      deleted {child.path}")
    return len(deleted)


if DELETE_FOLDERS:
    n = step(f"delete lab folders {LAB_FOLDERS} in all user folders", delete_lab_folders)
    print(f"      {n or 0} folders deleted. Done.")

if not IS_OWNER:
    msg = (f"You run this as {_me}, but catalog {CAT} belongs to {_owner}. Only the owner can reset or create the lab "
           f"schemas. Run this notebook as the catalog owner.")
    if DELETE_FOLDERS and not RESET:
        print("DONE  folders handled. " + msg)
        dbutils.notebook.exit("folders deleted; data reset must run as the catalog owner (job setup-workspace)")
    raise RuntimeError(msg + " Nothing was changed in the catalog. To only delete the lab folders: reset = false, "
                             "delete_lab_folders = true.")


def is_lab_schema(schema):
    try:
        rows = spark.sql(f"DESCRIBE SCHEMA EXTENDED {q(CAT)}.{q(schema)}").collect()
    except Exception:
        return False
    return any("theme_hospital_lab" in str(r[1]) for r in rows)


def list_domains():
    out, token = [], None
    while True:
        resp = api("GET", "/api/2.0/domains", query={"page_token": token} if token else None)
        out += resp.get("domains", [])
        token = resp.get("next_page_token")
        if not token:
            return out


def list_pages():
    out, token = [], None
    while True:
        query = {"page_size": 100}
        if token:
            query["page_token"] = token
        resp = api("GET", "/api/2.0/knowledge/pages", query=query)
        out += resp.get("pages", [])
        token = resp.get("next_page_token")
        if not token:
            return out


def delete_lab_pages():
    tags = set(SUBDOMAIN_TAGS.values()) | {D.PARENT_DOMAIN["tag"]}
    lab_domains = {d["name"] for d in list_domains() if d.get("tag_key") in tags}
    n = 0
    for p in list_pages():
        if p.get("domain") in lab_domains:
            api("DELETE", f"/api/2.0/knowledge/{p['name']}")
            n += 1
    return n


def drop_lab_foreign_keys():
    rows = spark.sql(f"""SELECT table_schema, table_name, constraint_name FROM {q(CAT)}.information_schema.table_constraints
                         WHERE constraint_type = 'FOREIGN KEY' AND table_schema IN ({", ".join(f"'{s}'" for s in LAB_SCHEMAS)})""").collect()
    for r in rows:
        spark.sql(f"ALTER TABLE {fq(r.table_schema, r.table_name)} DROP CONSTRAINT IF EXISTS {q(r.constraint_name)}")
    return len(rows)


if RESET:
    n_pages = step("delete team Pages in the Theme Hospital domains", delete_lab_pages)
    step("drop foreign keys", drop_lab_foreign_keys)
    for s in LAB_SCHEMAS:
        if is_lab_schema(s):
            step(f"drop schema {s}", lambda s=s: spark.sql(f"DROP SCHEMA {q(CAT)}.{q(s)} CASCADE"))
        elif spark.sql(f"SHOW SCHEMAS IN {q(CAT)} LIKE '{s}'").count():
            raise RuntimeError(f"Schema {CAT}.{s} exists but was not created by this lab. Refusing to drop it.")


# COMMAND ----------

# MAGIC %md ## 2. Raw tables, decoys and primary keys

# COMMAND ----------

from pyspark.sql.types import (BooleanType, DateType, DoubleType, IntegerType, LongType, StringType, StructField,
                               StructType, TimestampType)

TYPES = {"string": StringType(), "int": IntegerType(), "bigint": LongType(), "double": DoubleType(),
         "date": DateType(), "timestamp": TimestampType(), "boolean": BooleanType()}

for s in LAB_SCHEMAS:
    spark.sql(f"CREATE SCHEMA IF NOT EXISTS {q(CAT)}.{q(s)} WITH DBPROPERTIES ('theme_hospital_lab' = 'true')")


def table_exists(schema, table):
    return spark.catalog.tableExists(f"{CAT}.{schema}.{table}")


all_tables = [(s, t) for s, meta in D.TEAMS.items() for t in meta["tables"] + [meta["decoy"]]]
if all(table_exists(s, t) for s, t in all_tables):
    print("All lab tables exist already: keeping the data. Run with reset = true for a fresh lab.")
else:
    data = D.generate()
    for s, t in all_tables:
        cols = D.SCHEMAS[t][1]
        schema = StructType([StructField(c, TYPES[ty], True) for c, ty in cols])
        rows = data[t]
        df = None
        for i in range(0, len(rows), 50000):  # chunks keep the Spark Connect payload small
            part = spark.createDataFrame(rows[i:i + 50000], schema)
            df = part if df is None else df.unionAll(part)
        df.write.mode("overwrite").option("overwriteSchema", "true").saveAsTable(f"{CAT}.{s}.{t}")
        print(f"OK    {s}.{t}: {len(rows):,} rows")
    for t, cols in D.PRIMARY_KEYS.items():
        s = D.SCHEMAS[t][0]
        for c in cols:
            spark.sql(f"ALTER TABLE {fq(s, t)} ALTER COLUMN {q(c)} SET NOT NULL")
        step(f"primary key {s}.{t}", lambda s=s, t=t, cols=cols: spark.sql(
            f"ALTER TABLE {fq(s, t)} ADD CONSTRAINT {q(t + '_pk')} PRIMARY KEY ({', '.join(q(c) for c in cols)})"))

# COMMAND ----------

# MAGIC %md ## 3. Governed tags, domain and subdomains

# COMMAND ----------


def ensure_tag_policy(key, description):
    try:
        api("POST", "/api/2.1/tag-policies", body={"tag_key": key, "description": description})
        return "created"
    except Exception as e:
        if "already exists" in str(e).lower() or "already_exists" in str(e).lower():
            return "exists"
        raise


def ensure_domain(tag, fields, parent_id=None):
    existing = next((d for d in list_domains() if d.get("tag_key") == tag), None)
    if existing:
        return existing
    body = {"tag_key": tag, **fields}
    if parent_id:
        body["parent_domain_id"] = parent_id
    return api("POST", "/api/2.0/domains", body=body)


P = D.PARENT_DOMAIN
parent_fields = {"display_name": P["display_name"], "subtitle": P["subtitle"], "description": P["description"]}
step(f"governed tag {P['tag']}", lambda: ensure_tag_policy(P["tag"], P["description"][:250]))
parent = step(f"domain {P['display_name']}", lambda: ensure_domain(P["tag"], parent_fields))

for s, meta in D.TEAMS.items():
    tag = SUBDOMAIN_TAGS[s]
    fields = {"display_name": meta["title"], "subtitle": meta["subtitle"],
              "description": f"{meta['subtitle']}. Department of the fictional Theme Hospital network."}
    step(f"governed tag {tag}", lambda tag=tag, meta=meta: ensure_tag_policy(tag, f"Theme Hospital subdomain {meta['title']}"))
    if parent:
        step(f"subdomain {meta['title']}", lambda tag=tag, fields=fields: ensure_domain(tag, fields, parent.get("domain_id")))
    step(f"tag schema {s}", lambda s=s, tag=tag: spark.sql(f"SET TAG ON SCHEMA {q(CAT)}.{q(s)} {q(tag)}"))
    for t in meta["tables"] + [meta["decoy"]]:
        step(f"tag table {s}.{t}", lambda s=s, t=t, tag=tag: spark.sql(f"SET TAG ON TABLE {fq(s, t)} {q(tag)}"))

# COMMAND ----------

# MAGIC %md ## 4. Grants

# COMMAND ----------

if GROUP:
    step(f"USE CATALOG to {GROUP}", lambda: spark.sql(f"GRANT USE CATALOG ON CATALOG {q(CAT)} TO {q(GROUP)}"))
    for s in LAB_SCHEMAS:
        # MANAGE is needed for foreign keys; MODIFY for comments; APPLY TAG for certification
        step(f"schema grants {s}", lambda s=s: spark.sql(
            f"GRANT USE SCHEMA, SELECT, MODIFY, APPLY TAG, CREATE TABLE, MANAGE ON SCHEMA {q(CAT)}.{q(s)} TO {q(GROUP)}"))
else:
    print("No participants_group given: skipping grants")

if BIND:
    from databricks.sdk.service.catalog import CatalogIsolationMode
    ws_id = w.get_workspace_id()
    step("bind catalog to this workspace", lambda: (
        w.catalogs.update(name=CAT, isolation_mode=CatalogIsolationMode.ISOLATED),
        w.workspace_bindings.update(name=CAT, assign_workspaces=[ws_id])))

# COMMAND ----------

# MAGIC %md ## Summary

# COMMAND ----------

missing = [f"{s}.{t}" for s, t in all_tables if not table_exists(s, t)]
summary = spark.sql(f"""SELECT table_schema, table_name, comment FROM {q(CAT)}.information_schema.tables
                        WHERE table_schema IN ({", ".join(f"'{s}'" for s in LAB_SCHEMAS)}) ORDER BY 1, 2""")
display(summary)
print(f"{len(all_tables) - len(missing)}/{len(all_tables)} tables ready, {len(WARNINGS)} warnings")
for msg in WARNINGS:
    print("  -", msg)
if missing:
    raise RuntimeError(f"Missing tables: {missing}")
