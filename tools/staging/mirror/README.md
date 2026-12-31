# Mirror live's data into staging

Per Daby (2026-12-16): "sync live to staging" means an **exact mirror, Activity log included**. Live is only read.

**Rule (Daby, 2026-12-19): run this sync every time Claude begins working on staging, without being asked.**

Diff-only (since 2026-12-18; `plan.py` writes every record, so filter to the ones whose data differs, as on 2026-12-31): after steps 2-3, write only records whose data differs from staging (plus new ones),
not all ~260. 2026-12-19's run wrote 13. Live's count runs a few above what's listable (6 on 12/19): records under
user IDs that don't appear in the guild data (guests' own settings), not guild data.
A guest's own `audit/<uid>` record (2026-12-27: `audit/u_yy2fIXz9Ruit8ZlEZgkaXQ`) can be listed on live but staging's rules
refuse writing it (`not-found`): leave it out of the batch; staging ends one record short of live's listable count.
First done 2026-12-16 (252 records). Takes about 70 tool calls, most of them listings.

- Live: `a699eb5d-8093-41f9-a74f-b4e8d5d70341` · Staging: `217b4230-3b53-4b4a-b34e-a0814e650f39`
- Tell Daby to close staging first, or to reload it after: an open staging page re-saves records it builds on load
  (in 2026-12-16's run it created `presets/<uid>` and `presets/<uid>/meta/inventory` mid-copy, which made two writes
  fail on ifVersion until they were read and retried).

## Steps

1. `db_usage` on both, to know the record counts to reach.
2. **List live** with `db_list` (`as_file: true`, `limit: 1000`), and add each file with
   `python3 add.py <workdir>/live <collection> <file>`. There is no "list everything": crawl these.
   - top level: `roster`, `expedition`, `opponents`, `observations`, `presets`, `audit`, `meta`, `roadmap`,
     `inventory`, `notes`, `tg-results`, `triage`, `reports`, `gearhist`, `buildhist`, `gearsnap` (the last four since v12)
   - `expedition/<week>/rounds` for every week
   - `opponents/<id>/scans` for every opponent (most are empty)
   - per user ID found in the data (grep `u_...`): `audit/<uid>/months`, `presets/<uid>/meta`,
     `presets/<uid>/tickets`, `presets/<uid>/log`, `data/users/<uid>`
   A record whose parent doesn't exist isn't listed under its parent. On 2026-12-16, live's count was 1 higher than
   anything listable; most likely a guildmate's own `data/users/<uid>/...` setting (unknown uid). It isn't guild data.
   Check all `add.py` paths against the page's `db.doc(...)` / `db.collection(...)` patterns if the gap grows.
3. **List staging** the same way into `<workdir>/stg` (gives the versions to overwrite and the staging-only records).
4. `python3 plan.py <workdir>` → `out/batch*.json` and `out/deletes.json`.
5. Write each batch with `db_write_files` on staging (one call at a time, an `idempotencyKey` per batch), then
   `db_write` the deletes. A `version_mismatch` means staging changed since step 3: `db_get` that record, check it's
   page-made, resend the batch with its current version.
6. Check: staging's `db_usage` count equals the number of live records written.
7. Tell Daby to reload staging.
