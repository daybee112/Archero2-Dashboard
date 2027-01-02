# ArchAcademy Dashboard — Change Log

The authoritative, human-auditable record of every published version of the dashboard
artifact. If the live dashboard ever differs from the latest entry here, someone published
without logging it.

- **Artifact:** ArchAcademy Dashboard · slug `a699eb5d-8093-41f9-a74f-b4e8d5d70341`
- **Link:** https://claude.ai/artifact/MaDLSLGhDxJPiPJcWeJ4si
- **Release archive:** `dashboard/releases/<version>/` in this project (exact copies of every
  file published or changed in that release; the project's doc version for each file equals
  its sha256)
- **In-tool view:** the dashboard's Changes tab shows release notes (from `changelog.json`) and
  an activity log of shared-data changes.

> **Rename (2026-11-21, per Daby):** releases are numbered **v1, v2, v2.1…**, not r1, r2, r2.1.
> Archive folders moved from `releases/r*` to `releases/v*`; every moved file re-verified against
> its sha256. Files published before the rename still say "r1/r2/r2.1" inside (their
> `changelog.json` and the in-page badge). That text is part of what was published and is kept
> as-is so fingerprints stay valid. v1 = r1, v2 = r2, v2.1 = r2.1. From v2.2 on, files say "v".

---

## Version numbering (per Daby, 2026-11-21)

- **Major version** (v3, v4, …): new features, or other changes big enough to warrant it.
- **Minor version** (v3.1, v3.2, …): improvements and adjustments to the current major version (bug fixes go in a patch from v8.0.0).
- **Patch** (per Daby, 2026-11-22, revised for v8.0.0): **maintenance and bug fixes.** Until v8.0.0 a patch meant a
  release that only changed data files (round results, roster, opponent scans in the seed). From v8.0.0 that data lives
  in the database, so data updates (weekly syncs, officers' edits) aren't releases and get no number; they're tracked in
  the activity log and the database exports. Earlier data-only releases (e.g. v6.3, v6.6, v6.8.1) keep their numbers.
- **Format** (per Daby 2026-11-22): **major.minor.patch, each part starting at 0**. A new major is v7.0.0; a page improvement
  after it is v7.1.0; a bug fix or maintenance release after that is v7.1.1. Releases before v6.8.0 used two numbers (v6.7 = v6.7.0).

## Branches and batched releases (from v9.0.0, per Daby)

v9.0.0 is the first stable release. Work now happens on GitHub feature branches (`feature/…`, `fix/…`) off `main`, and
releases ship in batches when appropriate rather than after every change. `app/` on `main` always equals what's live (docs-only commits are fine). The batch's
biggest change sets the version: any new feature → major, else page improvements → minor, else fixes only → patch. An
urgent fix can still ship alone as a patch. Details in the repo README.

## Release process (every publish follows this)

1. Before publishing: run the audit check below. If live ≠ last logged release, stop and log
   the unlogged change first.
2. Add the release to `changelog.json` (shown in the tool) with id, date, who asked, changes.
3. If the release needs a new permission/capability, declare it first, then publish the files.
4. Publish. Then record the new platform version id, each file's sha256 (from list_files), and
   the declared permission rules here.
5. Archive every file that was published or changed under `dashboard/releases/<version>/`.
   Files carried over unchanged aren't re-archived; the release entry says which earlier
   archive holds them. Confirm each archived file's project version (sha256) matches live.

### Data changes waiting on the next release

Live data changes that need the release's code first. Do them right after publishing, log them (`src: "claude"`), then
remove them from this list.

(None right now. The v10.0.0 MHARU → мнαяυ rename was done on live right after publishing, 2026-11-26.)

### Project docs to sync (to-do, per Daby 2026-11-26)

- **v10.0.0:** copy this file to the project's `dashboard/CHANGELOG.md`, and archive the v10.0.0 text files
  (`index.html`, `changelog.json`, `build-data.json`, `env.js`, `gear-digits.json`, `gear-refs.json`,
  `mystling-refs.json`, `rune-refs.json`) under the project's `dashboard/releases/v10.0.0/`. The `.jpg` reference
  sheets stay in GitHub only. Skipped at release time to save usage. Remove this item once done.
- **v11.0.0:** archive `index.html` and `changelog.json` under the project's `dashboard/releases/v11.0.0/` (the other
  files are unchanged from v10.0.0), and copy this file again.
- **v11.1.0:** same for `dashboard/releases/v11.1.0/` (`index.html`, `changelog.json`).
- **v11.1.1:** same for `dashboard/releases/v11.1.1/` (`index.html`, `changelog.json`).
- **v11.2.0:** same for `dashboard/releases/v11.2.0/` (`index.html`, `changelog.json`).
- **v11.2.1:** same for `dashboard/releases/v11.2.1/` (`index.html`, `changelog.json`, `rune-refs.json`; `rune-refs.jpg` stays in GitHub).
- **v11.3.0:** same for `dashboard/releases/v11.3.0/` (`index.html`, `changelog.json`).
- **v12.0.0:** same for `dashboard/releases/v12.0.0/` (`index.html`, `changelog.json`, `build-data.json`, `rune-glyphs.json`, `rune-icons.json`, `rune-icons-flat.json`; images stay in GitHub).
- **v12.0.1:** same for `dashboard/releases/v12.0.1/` (`index.html`, `changelog.json`).
- **v12.1.0:** same for `dashboard/releases/v12.1.0/` (`index.html`, `changelog.json`).
- **v12.1.1:** same for `dashboard/releases/v12.1.1/` (`index.html`, `changelog.json`).
- **v12.1.2:** same for `dashboard/releases/v12.1.2/` (`index.html`, `changelog.json`).
- **v12.2.0:** same for `dashboard/releases/v12.2.0/` (`index.html`, `changelog.json`).
- **v12.2.1:** same for `dashboard/releases/v12.2.1/` (`index.html`, `changelog.json`).
- **v12.3.0:** same for `dashboard/releases/v12.3.0/` (`index.html`, `changelog.json`, `expedition-seed.json`).
- **v12.4.0:** same for `dashboard/releases/v12.4.0/` (`index.html`, `changelog.json`).
- **v12.4.1:** same for `dashboard/releases/v12.4.1/` (`index.html`, `changelog.json`).
- **v12.4.2:** same for `dashboard/releases/v12.4.2/` (`index.html`, `changelog.json`).
- **v12.4.3:** same for `dashboard/releases/v12.4.3/` (`index.html`, `changelog.json`).
- **v12.5.0:** same for `dashboard/releases/v12.5.0/` (`index.html`, `changelog.json`).
- **v12.6.0:** same for `dashboard/releases/v12.6.0/` (`index.html`, `changelog.json`, `build-data.json`).
- **v12.7.0:** same for `dashboard/releases/v12.7.0/` (`index.html`, `changelog.json`).
- **v12.8.0:** same for `dashboard/releases/v12.8.0/` (`index.html`, `changelog.json`).
- **v12.9.0:** same for `dashboard/releases/v12.9.0/` (`index.html`, `changelog.json`).
- **v12.10.0:** same for `dashboard/releases/v12.10.0/` (`index.html`, `changelog.json`).

## In-tool changes (activity log), per Daby 2026-11-22

Changes made inside the tool aren't releases, so they aren't entries here. They live in the activity log (version
number at the top right → Activity): who, when, how (typed in / screenshot import / Builds tab), and before → after,
with filters and CSV export. From v8.0.0: officers' entries go to `audit/<id>/months/<yyyy-mm>` (only that officer can
write; `audit/<id>` is an empty marker). Members' entries go to `presets/<id>/log/<yyyy-mm>` (the page only adds), copied
by any officer's open dashboard into that officer's month record (`mirrorOf`); later edits or removals by the member are
flagged in the log with the original shown. (Before v8: `audit/<id>` with a 400-entry overflow, and `presets/<id>.log`.) **At each sync, Claude adds one line per week
below ("Activity summaries") counting that week's in-tool changes and pointing to the log.**

### Activity summaries
- Week of Nov 16 (through 2026-11-22): no in-tool changes since 2026-11-22 03:02 UTC. Earlier entries: 6 by Daby
  (account link, 3 roster gear edits, 2 own-preset updates), all from v3.2–v3.3 testing.

## Audit check ("audit the dashboard")

Ask in any chat in this project. Claude will:
1. `list_files` on the artifact and compare each file's sha256 to the latest release below.
2. `read_declaration` and compare the permission rules to the latest release below.
3. Report: match, or exactly which files/rules differ. A difference means an unlogged publish
   (by any Editor, the owner included). The platform does not record WHO published a version,
   so the check proves *that* something changed, not *who* changed it.

## Rollback ("roll back the dashboard to vN")

Claude republishes vN's full file set (from its archive folder, plus any carried-over files
from the earlier archive its entry names) in mode: replace, so files added later are removed;
restores vN's permission rules; then logs the rollback as a NEW sub-version (e.g.
"v3.2 = rollback to v3") so history is never rewritten.

Notes: rollback restores the page, its data files and its rules, not the shared data (leaderboard
results, saved accounts, roster edits, activity log). Older releases read newer saved data best-effort:
- v1 ignores rune qualities saved by v2+.
- v2.1 and earlier read a v2.2+ saved account's characters, gear and runes, but show **no
  mystlings** (v2.2 stores them with stars, which v2.1 doesn't understand) and ignore labeled
  builds and IGN. Nothing is deleted; it all reappears after rolling forward again.
- v2.2 doesn't know the names Sprite Multishot / Sprite Link, so runes saved under them by v2.3+
  are dropped from its view.
- v2.x has no Roster tab: officers' roster edits (`roster/<id>`) stay in the database untouched and
  reappear after rolling forward to v3+.
- v3.x has no Expedition tab: `expedition/` and `opponents/` docs stay in the database and reappear on v4+;
  the roster's DPS Avg falls back to the seeded tracker values.
- v3.2 and earlier ignore players' presets in `presets/<id>` and show the old blank gear slots.
- v3.0 and earlier drop inventory entries saved with unknown stars (★?, added by v3.1's linking)
  from their view, and ignore `linkedMemberId` (members' private links).

## Known limits of this audit trail

- Editors (officers) can publish new page versions and change rules. The activity log's
  protections are page rules, so an Editor could loosen them. The audit check catches rule
  changes, but only after the fact. Keep the Editor list to trusted people.
- In the activity log, each officer can write only their own entries (rule `audit` write:self,
  `audit/{self}` write:admin). An officer can delete their own entries, not anyone else's.
- Roster edits are recorded in the activity log by the page itself. An Editor writing to the
  database by other means wouldn't be logged; the roster doc's `updatedBy` still records who saved it last.
- "One roster profile per account" is enforced by the page, not by database rules. Members' links
  are private to them, so two members claiming the same IGN wouldn't see each other's claim.
- Each archived release is up to ~250 KB of project knowledge (2 MB cap). Prune old releases'
  archives once there are 8+, keeping this log's entries.
- **Retention rule (per Daby, 2026-11-22): keep the archives of the last 5 releases only.** After each publish, the
  oldest archive folder is deleted; its entry and fingerprints stay in this log. Before deleting, any unchanged file a
  kept release still needs is copied into the oldest kept folder, so every kept release can be fully rolled back.
- **Pruned 2026-11-22:** v1–v4 (32 docs, to make room), then v5, v5.1, v6, v6.1, v6.2 (17 docs) under the 5-release
  rule. Kept then: v6.3–v6.7. v6.2's index.html (sha256 `c813f9b0…`) and roster-seed.json (`9e63aecd…`, last archived in
  v6.1) were copied into `v6.3/` first; build-data.json (`6fd7eeda…`) is in `v6.6/`. Where entries say a file is
  "archived in" a deleted folder, use the copy named here.
- **Pruned 2026-11-22 (v6.8.0 publish):** v6.3 (4 docs). roster-seed.json (`9e63aecd…`) copied into `v6.4/` first; v6.3's
  own index.html (`c813f9b0…`) is gone with it. Kept then: v6.4–v6.8.0.
- **Release archive moved to GitHub (2026-11-22, per Daby):** `daybee112/Archero2-Dashboard`. `main` holds the published
  code; every release is a "Release vX.Y.Z" commit (tags are added on GitHub, since Claude's sessions can't push tags).
  History goes back to v6.9.0 (restored from this project's archive; every file matched its fingerprint here). Older
  versions survive only as entries in this log. The project's `dashboard/releases/` folders are no longer updated or pruned.
- **Pruned 2026-11-22 (v7.3.0 publish):** v6.8.0 (2 docs). `v6.7/` still holds the carried data files v6.9.0 needs.
  Kept: v6.9.0–v7.3.0. Earliest rollback target: v6.9.0. From v8.0.0 on, releases are kept in the GitHub repo
  `daybee112/archero2-dashboard` (tags), not in this project.
- **Pruned 2026-11-22 (v7.2.0 publish):** v6.7's own index.html and changelog.json (2 docs). The `v6.7/` folder now holds
  only carried files that kept releases need: expedition-seed.json (`71c83975…`, used by v6.8.0 and v6.9.0),
  roster-seed.json (`9e63aecd…`) and build-data.json (`6fd7eeda…`). Kept: v6.8.0–v7.2.0. Earliest rollback target: v6.8.0.
- **Pruned 2026-11-22 (v7.1.0 publish):** v6.6 (4 docs). roster-seed.json (`9e63aecd…`) and build-data.json (`6fd7eeda…`)
  copied into `v6.7/` first. Kept: v6.7–v7.1.0. Earliest rollback target now: v6.7.
- **Pruned 2026-11-22 (v7.0.0 publish):** v6.5 (4 docs). roster-seed.json (`9e63aecd…`) copied into `v6.6/` first;
  v6.5's expedition-seed.json was superseded and not needed. Kept: v6.6–v7.0.0. Earliest rollback target now: v6.6.
- **Pruned 2026-11-22 (v6.9.0 publish):** v6.4 (4 docs). roster-seed.json (`9e63aecd…`) copied into `v6.5/` first.
  Kept: v6.5–v6.9.0. Earliest rollback target now: v6.5.

---

## Parked branches (do not release)
- `fix/uploads-redraw` (2026-11-28): Uploads list stops redrawing after saves when Round details was left open on Rounds
  (reproduced; test included). Daby chose not to release it (2026-11-29). Leave the branch; don't merge it into a release.

## Releases (newest first)

### v12.10.0 — 2027-01-01 — live
- **Type:** minor (expands the round results copy features, plus the exact-DPS fix). Per Daby: "Go ahead and push this
  live." Branches `feature/round-copy-text`, `docs/copy-one-message`, `fix/exact-dps` → `staging`; their 3 commits
  cherry-picked onto `release/v12.10.0`, cut from `main` (held `fix/result-name-snap` stays out) → `main`.
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** live was still v12.9.0 (platform version `1798753014-2189`; index.html and changelog.json matched
  v12.9.0's fingerprints, the other 21 files unchanged).
- **Headless test before publish:** full suite (`tests/run_all.sh`) on `release/v12.10.0`: every counted check passed
  except run.py's "no JS errors" check, which fails offline as expected. discord.py 33/33, copymatch.py 24/24, brief.py 11/11.
- **Changes:**
  - Round results Copy text (option A): header with result and score, one scoreboard line per lane, top damage dealers and
    their best, each lane's deployed players with DPS, damage and time of death, then up to 3 takeaways. One message.
  - Copy text is never split into parts: `discordParts` removed, `fitDiscord` cuts at a whole line past 2,000 characters
    and the button says so. Style guide updated.
  - Round results image: Player, Damage, DPS, Damage taken, Healed, Time in even columns; the plan shown as bullets.
  - Exact DPS: `survOf`/`survTxt` use `survSec` (exact time alive) in the round views: Round results card, lane cards,
    copy text and image, week top DPS, opponent lane history. Player averages and cards already did.
- **Platform version:** `1798854370-209d`
- **Files** (23; 2 changed):
  - `index.html` · 987887 bytes · `2fc0764fcecc6983e115a9b4f4dabcbb4a3de91ee5848578e6a7c19f810c72fb`
  - `changelog.json` · 65370 bytes · `e5fb5ec6300694ebdb2251c92540cf4835c01f15f63e468aaa2d20b80907f7d3`
  - the other 21 unchanged from v12.9.0
- **Permission rules:** unchanged from v7.0.0.
- **Archive:** GitHub `main`, release branch `release/v12.10.0`.

### v12.9.0 — 2026-12-31
- **Type:** minor (per Daby: "I agree about minor version" … "Go ahead and release this"). Branches `feature/multi-video`,
  `fix/profile-no-tier-drop` → `staging`; their 2 commits cherry-picked onto `release/v12.9.0`, cut from `main` (held
  `fix/result-name-snap` stays out) → `main`.
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** live was still v12.8.0 (platform version `1798713017-45e5`; index.html and changelog.json matched
  v12.8.0's fingerprints, the other 21 files unchanged).
- **Headless test before publish:** full suite (`tests/run_all.sh`) on `release/v12.9.0`, 44 files: every counted check
  passed except run.py's "no JS errors" check, which fails offline as expected. video.py 60/60 (new two-video check and
  the Godforge-on-preset / Chaotic-on-main-build check).
- **Changes:**
  - Video reader takes several videos at once (`#vid-file` `multiple`): read in recording order (lastModified), stills
    joined into one list, so a player in two videos is one card; "Read N videos"; status counts videos; an unreadable file
    is named.
  - Readers never lower a gear tier: `tierFloor(id, set, gears)` takes the highest tier on file for that set in that slot
    across the main build and the Expedition preset; used by `keepGearTiers` (profile and preset cards) and the preset
    screenshot import. The profile reader had read Godforge as Chaotic because it only checked the main build, which still
    had the old all-Chaotic tiers.
- **Platform version:** `1798753014-2189`
- **Files** (23; 2 changed):
  - `index.html` · 985801 bytes · `dfff525420ef90f6b43c908a33aa2fa2bfce3923ad6541460d713c7a227caa6a`
  - `changelog.json` · 64333 bytes · `eccd09019434021fffbfd32b9e553633ca6748f0c2baffaecf575474a29e2692`
  - the other 21 unchanged from v12.8.0
- **Permission rules:** unchanged from v7.0.0.
- **Data:** before the release, per Daby, main-build gear tiers raised on 78 pieces across 38 players to match the
  Expedition preset (same set only, nothing lowered; logged).
- **Archive:** GitHub `main`, release branch `release/v12.9.0`.

### v12.8.0 — 2026-12-31
- **Type:** minor (per Daby: "push this live as a minor version"). Branches `feature/card-prev-next`, `fix/card-prev-bottom`,
  `fix/log-group-30m`, `feature/roster-edit-mode`, `feature/shared-player-card` (and the mirror-notes doc commit) →
  `staging`; their 19 commits cherry-picked onto `release/v12.8.0`, cut from `main` (held `fix/result-name-snap` stays out) → `main`.
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** live was still v12.7.0 (platform version `1798682153-158a`; index.html, changelog.json and
  build-data.json matched v12.7.0's fingerprints).
- **Headless test before publish:** full suite (`tests/run_all.sh`) on `release/v12.8.0`, 44 files (new `rosteredit.py`,
  `sharedcard.py`): 1,183 of 1,184 counted checks passed; the one miss is run.py's "no JS errors" check, which fails
  offline as expected. Two test files (`reports.py`, `img.py`) had been stopping part way since the shared card (a Python
  `upper()` in page JS, the old Expedition card's copy button id); fixed before publishing, both run to the end.
- **Changes:**
  - Roster edit mode (officers): Edit roster turns the table into inline controls for power, characters and stars, gear
    set/tier/level per slot, mystling and stars, and a runes-only row under the player; each change saves as you go, for
    the Expedition preset or the main build. Two-row headings, section lines, own scroll box (headings and names pin
    with the browser's sticky; the page scrolls on at the box's edge), Enter moves down a column, redraws wait while typing.
  - Player card (Roster): Previous / Next player at the top and the foot of the build, in the Roster's order.
  - Activity log: one player's Roster edits within 30 minutes join one entry (edit count, every change kept).
  - One player card for Reports and the Expedition tab (`renderPlayerCard(box, { m })`): Avg DPS shows the scope's
    average and its last 6 counted rounds (Expedition card = all rounds); lane comparison is the median of per-round
    ratios (Reports used the mean before); Best round DPS; one Rounds table (damage, DPS, damage taken, healed, time alive,
    each with ×lane = ÷ the middle of their lane that round; best round highlighted; Round column pinned; section lines on
    screen and in Copy image); What stands out (`playerTips`); power/character/gear line; bulleted tile notes; the name
    (Expedition) or the player picker (Reports) pinned while scrolling; the card opens at the top of the screen.
  - Expedition roster: the main roster's floating heading row (`buildRosterFloat("players")`) and pinned Player column;
    pinned headings on every table solid; floating headings bottom-aligned and hidden when their table is replaced.
  - Names with letters outside the Latin alphabet keep their own case in headings (`.asis`).
  - Copy image tables can draw section lines (`sep: true` on a column).
- **Platform version:** `1798713017-45e5`
- **Files** (23; 2 changed):
  - `index.html` · 984274 bytes · `9e840288a4e87b2c21b8adbfc9c351ba380e48335a2648a19017178d32a9c924`
  - `changelog.json` · 63484 bytes · `43eb786cf2092c3a4946e8a0df2706d31e5f6d5ea261f7de01fa6ce12e941981`
  - the other 21 unchanged from v12.7.0
- **Permission rules:** unchanged from v7.0.0.
- **Data:** none needed.
- **Archive:** GitHub `main`, release branch `release/v12.8.0`.

### v12.7.0 — 2026-12-30
- **Type:** minor (expands gear history and the player card; per Daby). Branches `fix/card-season-picker`,
  `feature/numbered-swaps`, `fix/swap-badges-stack`, `feature/gear-calendar-mixed`, `fix/mixed-any-piece`,
  `fix/gear-fills-mint`, `fix/fill-before-first`, `feature/join-leave`, `fix/gear-record-wording`, `fix/backfill-all`,
  `fix/unknown-tier-chip`, `fix/utc-dates`, `fix/same-day-swap`, `fix/gear-chips-set-only`, `feature/build-history`,
  `fix/card-edit-any`, `feature/char-stars` → `staging`; their 17 commits cherry-picked onto `release/v12.7.0`, cut from
  `main` (held `fix/result-name-snap` stays out) → `main`.
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** live was still v12.6.0 (platform version `1798623431-b5fe`; index.html, changelog.json and
  build-data.json matched v12.6.0's fingerprints).
- **Headless test before publish:** full suite (`tests/run_all.sh`) on `release/v12.7.0`, 42 files: 1,136 of 1,137
  counted checks passed; the one miss is run.py's "no JS errors" check, which fails offline as expected.
- **Changes:**
  - Player performance: season picker lists every season (newest first), opening on the newest with rounds.
  - DPS and gear: chart spaced by date; swap lines numbered to match the list (stacked when close); two-line key;
    shading by date with teal Mixed (pieces from more than one set) and gray not recorded; officer fills
    (`gearhist/<id>.fills`) paint a stretch with a set; rounds before the first record stay in overall averages and
    leave only the swap comparisons; a swap saved on a round's day counts from the next round; chips and text show the
    set only (tiers still saved).
  - Tracking, not shown yet: preset tier changes (flagged `tier`), character star changes (`stars`), main-build history
    in `buildhist/<member id>` (profile videos, main-build edits, members' own saves via `presets/<user id>.mainSwaps`),
    and joins/departures/returns (`joinedWeek`, `leftAfter`, dated `guildHistory`).
  - Dates saved to the database are UTC days (`dbDate`) with a time (`at`) where it matters; gear history shows each
    record on the viewer's local day.
  - Player card: officers pick from every set, tier, rune, character and mystling (no inventory limit) and set
    character stars (★0 to ★8); members editing their own card keep their inventory lists.
- **Platform version:** `1798682153-158a`
- **Files** (23; 2 changed):
  - `index.html` · 957155 bytes · `76b6f4961731454e055c8a7dd4a8d8c2292bfe72b1c55a66b558906de5abebf5`
  - `changelog.json` · 61737 bytes · `38c8c8f2869cabb7952ac5c628d14691e57b6252ee1ff3a36e4b8702772b7b04`
  - the other 21 unchanged from v12.6.0
- **Permission rules:** unchanged from v7.0.0.
- **Data:** right after publishing, all 50 `gearhist/<member id>` records replaced with the staging copy (fills before
  each first record, gap fills, Daby's tiers and swap dates for KatieCarmine, Zeuzo, Terminus323, Bazal and Lepimi,
  saved times for 47 records) and `roster/m-lepimi` preset tiers (all Chaotic Dragoon), logged in the activity log.
- **Archive:** GitHub `main`, release branch `release/v12.7.0`.

### v12.6.0 — 2026-12-30
- **Type:** minor (expands the player card and the readers; per Daby). Branches `fix/chart-panel-images`,
  `fix/no-diamonds-images`, `feature/gear-history`, `feature/gilgamesh`, `fix/no-gear-downgrade`, `fix/no-star-downgrade`,
  `feature/swap-flags`, `feature/member-gear-swaps`, `feature/track-char-changes`, `fix/hide-locks` → `staging`; their 10
  commits cherry-picked onto `release/v12.6.0`, cut from `main` (held `fix/result-name-snap` stays out) → `main`.
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** live was still v12.5.0 (platform version `1798573002-c9b6`; index.html and changelog.json
  matched v12.5.0's fingerprints).
- **Headless test before publish:** full suite (`tests/run_all.sh`) on `release/v12.6.0`, 41 files (new `gearhist.py`):
  1,059 of 1,059 counted checks passed; the one miss is run.py's "no JS errors" check, which fails offline as expected.
- **Changes:**
  - Player performance: "DPS and gear" (chart shaded by gear set, gray where not on record, dashed lines at gear swaps,
    swap list with avg DPS before/after and round counts; Copy image matches). Gear history in `gearhist/<member id>`:
    backfill from the Nov 19 roster plus the activity log's dated preset gear changes, rebuilt back from today's roster
    (`tools/gearhist/build.py`); changes undone within 14 days marked as corrections; tier upgrades aren't swaps.
  - Gear swaps and character changes (deployed; resonance pair as a set) recorded the day they're saved on every path:
    officers' saves, video and screenshot readers, players' own edits (kept on `presets/<user id>.gearSwaps`, copied
    into gear history once by an officer's dashboard). Character changes aren't shown yet.
  - Readers never lower a gear tier (same set), artifact star totals or a mystling's stars (same mystling) on file;
    noted on the review card; a different set or mystling is taken as read; hand edits win.
  - Review cards flag set swaps, character and mystling changes in gold on the "now:" line; gear opens on a set swap.
  - Played rounds' D/O chips and Dragoon counts use the gear on record for the round's date.
  - New character Gilgamesh (Legendary, Eternal Dominion) in build-data.json and the preset reader's portrait guide;
    the reader's character list comes from build-data.json.
  - Lane and preset locks hidden (`LOCKS_SHOWN = false`; the lock-time math stays): no Locked status, countdowns or
    lock times. No lane-lock gear saves.
  - Report images: charts on the table panel; no diamond pattern behind images.
- **Platform version:** `1798623431-b5fe`
- **Files** (23; 3 changed):
  - `index.html` · 941687 bytes · `6f7b4ab969c4a76dca800ec3aaa645a3cb7acc95736774d79f4eb1bb2f9c7b15`
  - `changelog.json` · 60372 bytes · `cf7448d90646fd0df54924b98bfa2f7b21155ce8932fc90d79aff9ce5066ebbb`
  - `build-data.json` · 26816 bytes · `21866c51c4e1566c0ea2b7d91c28e841fea5d01a6428becb278b7310354923a9`
  - the other 20 unchanged from v12.5.0
- **Permission rules:** unchanged from v7.0.0.
- **Data:** right after publishing, `gearhist/<member id>` for 50 players (same records as staging), logged in the
  activity log.
- **Archive:** GitHub `main`, release branch `release/v12.6.0`.

### v12.5.0 — 2026-12-29
- **Type:** minor (a new look for existing screens and images, plus fixes). Branches `fix/card-image-tiles-chart`,
  `feature/game-style-images`, `feature/dashboard-game-theme`, `fix/round-results-dupe`, `fix/no-diamonds-dashboard`,
  `fix/img-test-lanecards`, `docs/style-guide-images`, `docs/style-guide-dashboard-theme` → `staging`; their 17 commits
  cherry-picked onto `release/v12.5.0`, cut from `main` (held `fix/result-name-snap` stays out) → `main`.
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** live was still v12.4.3 (platform version `1798479385-73f4`; index.html and changelog.json
  matched v12.4.3's fingerprints).
- **Headless test before publish:** full suite (`tests/run_all.sh`) on `release/v12.5.0`, 41 files (new `gamestyle.py`):
  every check passed except run.py's "no JS errors" (fails offline, as expected). One stale check in img.py (it expected
  the removed results card) was updated and re-run: 11 of 11.
- **Changes:**
  - Dashboard in the game style, dark only (light mode option on What's next): navy-purple and gold theme with a top
    glow, plaque headings, every heading uppercase at one size, table panels with row strips (pinned player column
    included), gold column headers, stat tiles, gold selected tab, retuned recap ranking, a full-width top bar.
  - Copy images in the game style: background (diamonds, glow, sparkles kept off bare text), plaque headings, table
    panels, top-3 medals, lane tiles, result pills, stat tiles, takeaways panel; the weekly recap's final ranking drawn
    like the game's ranking screen (our guild with a white border); always dark.
  - Player report card image: eight stat tiles, DPS by round chart, Survivability by round.
  - Notes in images split at " · "; MVP scoring as bullets; lane key dropped from the report card.
  - ⚓ in reports only for players who anchored a lane that week (screen and images).
  - Rounds: no duplicate Round results card; lane cards show who was alive at the end; the posted plan folded.
  - "Player report card" → "Player performance".
- **Platform version:** `1798573002-c9b6`
- **Files** (23; 2 changed):
  - `index.html` · 914478 bytes · `0168edfaeac3c2c5c8e53a849e262ef7fdd8036be4b9e7c565ef942c752f01ea`
  - `changelog.json` · 58620 bytes · `6197a94ca22f2790e950d0cc847bbf228dab0ac0343920efa246c83847516408`
  - the other 21 unchanged from v12.4.3
- **Permission rules:** unchanged from v7.0.0.
- **Data:** roadmap item `r-lightmode` added (live and staging); release logged in the activity log.
- **Archive:** GitHub `main`, release branch `release/v12.5.0`.

### v12.4.3 — 2026-12-28
- **Type:** patch (bug fix). Branch `fix/recap-text-2000` → `staging`; its 2 commits cherry-picked onto `release/v12.4.3`,
  cut from `main` (held `fix/result-name-snap` stays out) → `main`.
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** live was still v12.4.2 (platform version `1798448777-68eb`).
- **Headless test before publish:** full suite (`tests/run_all.sh`) on `release/v12.4.3`: 1066 of 1067 checks
  passed across 40 files; the one miss is run.py's "no JS errors" check, which fails offline as expected.
- **Changes:** the weekly recap and Expedition results Copy text always fit one Discord message (2,000 characters). When
  too long: "What we learned" goes first, then round notes (3, 2, 1, none a round) in favor of the takeaways, takeaways
  from the end only if they still don't fit; standings, rounds, MVPs and top damage stay. On the current data every week
  fits whole (1,611 to 1,878 characters).
- **Platform version:** `1798479385-73f4`
- **Files** (23; 2 changed):
  - `index.html` · 885510 bytes · `8d6a71a746a5f5290a9d5ebcbc46079982ad2853d09f946bf7131f98cd0451d6`
  - `changelog.json` · 56981 bytes · `8a3946398f0e7eeb892b4894b9664e40f9cc95ebe0872e7dd49510c752b55e97`
  - the other 21 unchanged from v12.4.2
- **Permission rules:** unchanged from v7.0.0.
- **Archive:** GitHub `main`, release branch `release/v12.4.3`.

### v12.4.2 — 2026-12-28
- **Type:** patch (bug fixes; Daby chose patch: the copies were meant to match the screen all along). Branches
  `feature/copy-matches-screen`, `feature/copy-closer-to-screen`, `fix/copy-third-pass`, `fix/season-text-2000`,
  `fix/season-text-no-ladder`, `fix/ladder-start-label`, `fix/discord-limit-2000` → `staging`; their 8 commits
  cherry-picked onto `release/v12.4.2`, cut from `main` (held `fix/result-name-snap` stays out) → `main`.
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** live was still v12.4.1 (platform version `1798356915-f7d2`; `index.html` and `changelog.json`
  matched v12.4.1's fingerprints).
- **Headless test before publish:** full suite (`tests/run_all.sh`) on `release/v12.4.2`: 1065 of 1066 checks
  passed across 40 files; the one miss is run.py's "no JS errors" check, which fails offline as expected (blocked fonts
  and sign-in requests).
- **Changes:** weekly recap and Expedition results Copy text = the weekly text plus takeaways, one message. Round results
  text and image follow the lane board (same lines for both sides; text one message, image every player). Trends image:
  stat boxes, both charts, newest-first weeks, Weekly MVPs, notes; "No DPS for…" note removed. DPS by week image: heat
  colors and key. Report card image: MVP badges, Damage by round. Season Copy text: one message, short lists, no ladder.
  Fixes: Trends placements from the saved recap and one MVP-points tally with the Season recap; bench-only sign-up lists
  aren't whole lists (week 12: 33 → 44); one 2,000-character Discord limit; ladder start label and "?" note. Image
  renderer: chart sections, colored/centered cells, MVP badge tallies, sub lines, KPI boxes.
- **Platform version:** `1798448777-68eb`
- **Files** (23; 2 changed):
  - `index.html` · 884542 bytes · `892ae6ed01c5d59bd7f75d7860a04329f1d6eb252b845c43c94a6b761d08fc49`
  - `changelog.json` · 56500 bytes · `6e34d6ba2f9f4ead04f82773cce03305d065e4606d9163957df8af0b24655afb`
  - the other 21 unchanged from v12.4.1
- **Permission rules:** unchanged from v7.0.0.
- **Archive:** GitHub `main`, release branch `release/v12.4.2`.

### v12.4.1 — 2026-12-27
- **Type:** patch (bug fix + report card image fix). Branch `fix/lock-and-card` → `staging`; its commit cherry-picked onto
  `release/v12.4.1`, cut from `main` (held `fix/result-name-snap` stays out) → `main`.
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** live was still v12.4.0 (platform version `1797923547-c8e7`, unchanged since that release).
- **Headless test before publish:** skipped at Daby's request; JavaScript syntax check only. `tests/lock.py` updated to the
  new rule but not run.
- **Changes:** lanes lock at 12:00 UTC on each round's own day again (v12.4.0 wrongly locked all three rounds on Friday);
  presets lock Friday 12:00 UTC, shown in the new-week form. Player report card image: name column plus a grayed guild
  median row under Damage (Avg DPS, 1.0× vs lane median) and Survivability (now with time alive).
- **Platform version:** `1798356915-f7d2`
- **Files** (23; 2 changed):
  - `index.html` · 868706 bytes · `9871dd2f0b466935ad462cbd4a5ea60de85b5ec335b8521af2186a2bb53efc22`
  - `changelog.json` · 54887 bytes · `89dc12d695b3fcfe8aa46252731b13c678eb4ea3ee50a30de756cc443823fb8c`
  - the other 21 unchanged from v12.4.0
- **Permission rules:** unchanged from v7.0.0.
- **Archive:** GitHub `main`, release branch `release/v12.4.1`.

### v12.4.0 — 2026-12-22
- **Type:** minor (a new report; per Daby). Branches `fix/friday-lock`, `fix/anchor-mythic`, `feature/season-recap`,
  `fix/season-polish`, `feature/season-best-per-player`, `fix/season-picker-lines`, `fix/season-native-picker`; their commits
  cherry-picked onto `release/v12.4.0`, cut from `main`, so the held `fix/result-name-snap` stays out → `main`.
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** live was still v12.3.0 (platform version `1797907809-b013`, unchanged since that release).
- **Headless test before publish:** full suite on `release/v12.4.0`, all passed except the known offline "no JS errors" check
  in `run`.
- **Changes:** new Season recap report (season ladder: points chart over one chip per week with placement and tier points,
  dotted lines for the current and next tier, unknown weeks worked out from the points, officer point corrections; season at
  a glance, MVPs, top damage dealers, most improved, tanks, healers, each player's best round, record vs each opponent,
  editable takeaways; Copy text/image, .xlsx, print; round threshold min(5, max(1, ceil(rounds/2))); saved when the season's
  last week is final); lineups lock Friday 12:00 UTC for all three rounds; anchors ranked by Mythic artifact stars
  (Legendary breaks ties). Season picker stays the phone's own control (Daby).
- **Platform version:** `1797923547-c8e7`
- **Files** (23; 2 changed):
  - `index.html` · 867930 bytes · `04cac3d2b1faa02875c6792a26aa035f0f707c9bf4110f095c179b00c4f475f1`
  - `changelog.json` · 54283 bytes · `04963ef28d0a5796625f24379e357ba26da03143b37d51f176fd45b936802824`
  - the other 21 unchanged from v12.3.0
- **Permission rules:** unchanged from v7.0.0.
- **Data:** `reports/ladder-5` (Season 5 start 1000, total 1255 after Week 11) written before the release, logged in the
  activity log.
- **Archive:** GitHub `main`, release branch `release/v12.4.0`.

### v12.3.0 — 2026-12-21
- **Type:** minor (expands copying and applies the new style guide; per Daby). Branches `feature/copy-discord`,
  `feature/copy-menus`, `fix/style-pass`, `fix/rate-units`, `fix/notes-units`, `docs/style-guide`, `docs/style-guide-name`;
  their commits cherry-picked onto `release/v12.3.0`, cut from `main`, so the held `fix/result-name-snap` stays out → `main`.
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** live was still v12.2.1 (platform version `1797879121-4879`; `index.html`, `changelog.json` and
  `expedition-seed.json` shas matched).
- **Headless test before publish:** full suite on `release/v12.3.0`, all passed except the known offline "no JS errors" check
  in `run`; `lanes` expected the old "/s" DPS text, updated to "K DPS" and rerun (14/14).
- **Changes:** one copy button per report, round and table at the right end of its title row ("Copy ▾" menu when there's
  more than one option, else a single "Copy image"); rounds: Copy plan, Copy results text, Copy results image (lineup and
  plan images dropped); Discord text split at 2,000 characters; "Message to the officers" renamed "Round plan"; style guide
  pass (docs/STYLE-GUIDE.md): spelled-out dates and zoned times everywhere, breaks only at " · ", one button size, titles cut
  off with "…", row and button hover on computers, 999.6K shows as 1.00M, Roster officer buttons on their own row; units:
  tables and labeled stats "69K", sentences "69K DPS" / "12K healing/s"; seed notes rewritten "NNK DPS" (36).
- **Platform version:** `1797907809-b013`
- **Files** (23; 3 changed):
  - `index.html` · 818000 bytes · `1c5df8f62e04daf7378413ce7516f6dd9501d84ce0461070e22e2cf3356fdff5`
  - `changelog.json` · 53034 bytes · `655728f19e1f22f01938f991439122e6cf6127839502b9752f71a622385daf4e`
  - `expedition-seed.json` · 199881 bytes · `40b9c6b8b6dd1a6f5f5dc19f7967f2bb4d86834c2125439a19ae9502584404d3`
  - the other 20 unchanged from v12.2.1
- **Permission rules:** unchanged from v7.0.0.
- **Data after publishing:** none (the "NNK DPS" note fixes were written to the database before the release, logged in the
  activity log).
- **Archive:** GitHub `main`, release branch `release/v12.3.0`.

### v12.2.1 — 2026-12-21
- **Type:** patch (per Daby). Branch `feature/week-labels`; its commit cherry-picked onto `release/v12.2.1`, cut from `main`,
  so the held `fix/result-name-snap` stays out → `main`.
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** live was still v12.2.0 (platform version `1797836434-af61`, `index.html` sha matched).
- **Headless test before publish:** full suite on `release/v12.2.1`, all passed except the known offline "no JS errors" check
  in `run`; `newweek` expected the old "Week of" label, updated to the new format and rerun (28/28).
- **Changes:** week pickers in the recap and Expedition match: grouped by season, "Week 11 · Dec 15–21" (Daby picked option C,
  week number first); Expedition's list no longer tags "(in progress)" (the page says it); recap Copy as image titled
  "Season 5 · Week 11 recap" with the dates underneath; loading % no longer flickers 97/98.
- **Note:** the session's workspace was replaced mid-change; the first (unpushed) version of this branch was lost and redone.
  Branches are now pushed as soon as they reach staging.
- **Platform version:** `1797879121-4879`
- **Files** (23; 2 changed):
  - `index.html` · 808802 bytes · `425abf844be2d57ab3751b00ac3eeaa6cf3a81070582c69b1de8930ae41bf533`
  - `changelog.json` · 51495 bytes · `ae71c33de316db8ecfad515808e79da24ff991ebcde35ef20e25c2e9cde53443`
  - the other 21 unchanged from v12.2.0
- **Permission rules:** unchanged from v7.0.0.
- **Data after publishing:** none.
- **Archive:** GitHub `main`, release branch `release/v12.2.1`.

### v12.2.0 — 2026-12-21
- **Type:** minor (expands the recap; per Daby). Branches `feature/recap-tanks`, `feature/recap-extras`, `feature/weekly-mvp`,
  `feature/loading-mvp-table`: their 8 commits cherry-picked onto `release/v12.2.0`, cut from `main`, so the held
  `fix/result-name-snap` stays out → `main`.
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** live was still v12.1.2 (platform version `1797743422-33bc`, `index.html` sha matched); permission rules unchanged.
- **Headless test before publish:** full suite on `release/v12.2.0`, all passed except the known offline "no JS errors"
  check in `run`. New suites: `mvp` 15/15, `loading` 19/19 (includes a frozen database like the real one); `reports` 101/101.
- **Changes:** weekly recap / Expedition results: Top 10 damage dealers, Most improved DPS (5), Top 10 tanks (Alive x% longer,
  or Absorbed Nx damage when everyone survived; taken + healed context), Most improved tanks (5), Top healers, Personal bests,
  Lane MVPs (anchors counted), Season so far; Copy as image with ranking first and tables two to a row, colored lanes;
  officers-only Anchor check and Watch list; weekly MVPs (points: lane MVP 1, top 3 damage/tanks/healers 3/2/1, personal best 1)
  as rank chevrons on player cards, the recap, Copy text, .xlsx and a Trends leaderboard; loading screen with %. Fixes: phone
  overflow in the recap, image renderer freeze on very narrow columns.
- **Incident during development (staging only):** the first loading screen patched the database object, which is frozen
  in the real host; it stopped sign-in and every subscription on staging (officer tabs and post-Nov-24 data missing).
  Fixed with a proxy before release; the `loading` suite now uses a frozen database.
- **Platform version:** `1797836434-af61`
- **Files** (23; 2 changed):
  - `index.html` · 808120 bytes · `09649cde9cdb032c29c8cb22ee57a3d1c02a036a97c24398a070d795374d97d8`
  - `changelog.json` · 51007 bytes · `2cc089c4eb92e78eb4ff8b47062d5fde11d0e8c85b2403012186f2e21e51dda0`
  - the other 21 unchanged from v12.1.2
- **Permission rules:** unchanged from v7.0.0.
- **Data after publishing:** none needed (MVPs and recap lists are worked out from existing rounds). Same session: added
  `roadmap/r-seasonrecap` ("Season recap", idea) per Daby, logged in the Activity log.
- **Archive:** GitHub `main`, release branch `release/v12.2.0`.

### v12.1.2 — 2026-12-19
- **Type:** patch (per Daby). Branch: `feature/lanes-by-power` (its one commit cherry-picked onto `release/v12.1.2`, cut
  from `main`, so the held `fix/result-name-snap` stays out) → `main`.
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** live was still v12.1.1 (platform version `1797741579-9968`); permission rules unchanged.
- **Headless test before publish:** full suite skipped per Daby. Targeted on `release/v12.1.2`: `oppgear` 15/15 (new
  power-order checks for ours and theirs), `exp` 29/29, `lanes` 14/14. Script syntax-checked with Node.
- **Changes:** Expedition lane cards list players by power, highest first (`byPower`): ours from roster power, theirs
  from the merged profile uploads; unknown power last in saved order; edit mode keeps the draft order.
- **Platform version:** `1797743422-33bc`
- **Files** (23; 2 changed):
  - `index.html` · 769316 bytes · `3ccc79bafc22cd66e35b4559df94f876a9b6cf60298d66ef3231921bc2b246a1`
  - `changelog.json` · 49981 bytes · `2a6cdedb01fa938b60e66af6c8b102a1c673c586b310ca6530f674df2f7cc1a7`
  - the other 21 unchanged from v12.1.1
- **Permission rules:** unchanged from v7.0.0.
- **Data after publishing:** none needed.
- **Archive:** GitHub `main`, release branch `release/v12.1.2`.

### v12.1.1 — 2026-12-19
- **Type:** patch (bug fix). Branch: `fix/opp-gear-all-scans` (its one commit cherry-picked onto `release/v12.1.1`,
  cut from `main`, so the held `fix/result-name-snap` stays out) → `main`. Shipped before R3 locked (Dec 20, 6 AM CST).
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** live was still v12.1.0 (platform version `1797740373-2c26`); permission rules unchanged.
- **Headless test before publish:** full suite skipped with Daby's OK (patch-only change). Targeted suites on
  `release/v12.1.1`: `oppgear` 11/11 (new; real 繁華客棧 records, 4 uploads of 7), `uploads` 22/22, `exp` 29/29,
  `opproster` 22/22, `lanes` 14/14, `next` 29/29. Script syntax-checked with Node.
- **Changes:**
  - `oppPlayerInfo`: an opponent's profile is merged from every scan (newest value per field, as `oppRoster` does) plus
    hand-entered profiles. It read only the newest scan, so for 繁華客棧 21 of 28 players had no gear or artifacts and
    every lane card showed "+0% · gear unknown"; lane HP (and the matchup estimate) used no anchor.
  - `gearOf`: splits on spaces and commas ("Oracle, all Chaotic" kept its comma and matched no set).
  - Uploads: the opponent roster line counts distinct players across the week's scans ("28 players from 4 uploads").
- **Platform version:** `1797741579-9968`
- **Files** (23; 2 changed):
  - `index.html` · 768843 bytes · `7fbde65dcf8710ca12f52edc096802556285a75b3550569e0cac6cf1ded8d4b2`
  - `changelog.json` · 49680 bytes · `d5f3c540218e032802fc236db7df58bd7cead5629423d5b973297639dfdc3036`
  - the other 21 unchanged from v12.1.0
- **Permission rules:** unchanged from v7.0.0.
- **Data after publishing:** none needed.
- **Archive:** GitHub `main`, release branch `release/v12.1.1`.

### v12.1.0 — 2026-12-19
- **Type:** minor (expands Reports; per the versioning rules). Branches: `feature/heatmap`, `feature/season-markers`,
  `fix/season-marker-line`, `feature/toughness`, `feature/tanks-durability`, `fix/notes-and-tanks`,
  `fix/signups-note-order`, `fix/round-tabs-jitter`, `fix/round-tabs-scroll`, `fix/legends-chart-labels`,
  `fix/signups-headers`, `fix/signups-cols` → `staging` → `release/v12.1.0` → `main`. Tried on staging by Daby.
- **Held out (per Daby, 2026-12-19):** `fix/result-name-snap` (results reader snaps one-letter misreads to the roster)
  was on staging; `release/v12.1.0` reverts its merge (`48e6dfa`). Staging keeps it. Don't ship it until Daby says so.
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** live was still v12.0.1 (platform version `1797652695-21cb`); `index.html` and
  `changelog.json` fingerprints matched the v12.0.1 entry; permission rules unchanged.
- **Headless test before publish:** full suite on `release/v12.1.0`: all suites pass (`run` 66/67, the expected
  offline-only "no JS errors" check). `presets` missed 1 check once (preset 7's gear read from the video, which varies
  with the frames the finder keeps; documented in the test) and passed 41/41 on rerun. New suites added to
  `run_all.sh`: `heatmap` 27/27, `roundtabs` 8/8. `reports` 81/81.
- **Changes:**
  - Reports → DPS by week (`renderHeatmap`): per-week counted DPS on a fixed log color scale (20K red, 60K amber,
    120K+ green; colored from the rounded value), newest week first, trend arrow (last two weeks vs before, ±10%),
    season picker, Copy as image, .xlsx; 3-line legend.
  - Previous-season markers (`seasonDps`, `vsPrev`): last season's average under each Avg cell in DPS by week (image +
    .xlsx columns) and on the player card's Avg DPS tile; shows from Season 6. Test hook `window.__season0`.
  - Player card Time alive tile: "N% longer/shorter than lane-mates (N battles)" = player's total time alive ÷ their
    lane-mates' average over the same battles − 1 (battles 8s+, 4+ players, partial/noDps/offSet excluded; shown from
    3 battles). Basis: `claude/archero2-durability-test-2026-12-19.md` (consistency 0.61 vs DPS 0.92; no weekly award).
  - Trends: Top 10 tanks ranked by that number (was damage taken per round, consistency 0.20); damage taken and healing
    shown for context; phone rows are a 2-line grid (rank + name | %; details below, no wrap). Top 10 damage dealers
    count battles; both headings put their (note) on its own line.
  - `noteList()`: long notes split into one idea per line in Trends (moved under their sections), DPS by week,
    Sign-ups, Presets report, suggested lineups, Uploads, and the lanes-and-presets save notes. Sign-ups: "Weeks
    registered" / "Rounds deployed" headers on two set lines (62px / 54px columns), legend trimmed.
  - `lineChart`: x labels placed by estimated width (last label pinned right, then first, then evenly spaced, each only
    where it fits).
  - Expedition round tab strip (`rtScroll`): lines up the open round in the same draw on every redraw (and once the
    strip is measurable, via ResizeObserver); keeps a viewer's swipe. Fixes the load-time jitter and the strip opening
    on Rounds 1-2.
- **Platform version:** `1797740373-2c26`
- **Files** (23; 2 changed):
  - `index.html` · 767942 bytes · `b23286a7e7232141c30d4b270bedde4ee370ead7d29b42a576dfaa5b984849c2`
  - `changelog.json` · 49170 bytes · `4889bbe37d3d298ef8bbbcfb695cfc928cbfa7568551a434a164ab02b29b4b55`
  - the other 21 unchanged from v12.0.1
- **Permission rules:** unchanged from v7.0.0.
- **Data after publishing:** none needed.
- **Archive:** GitHub `main`, release branch `release/v12.1.0`.

### v12.0.1 — 2026-12-18
- **Type:** patch (per Daby). Branches: `feature/exp-results-recap`, `feature/exp-results-notes` → `staging` →
  `release/v12.0.1` → `main`. Tried on staging by Daby.
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** live was still v12.0.0 (platform version `1797649379-3ecf`); permission rules unchanged.
- **Headless test before publish:** full suite on `release/v12.0.1`: all suites pass (`run` 66/67, the expected
  offline-only "no JS errors" check); `weekres` 40/40 with new checks for the recap layout, round key notes, no
  duplicate report ids, and the week picker staying on the newest week until someone picks one.
- **Changes:**
  - Expedition Results drawn by the Weekly recap's renderer (`renderRecap(box, { w, md })`): ranking cards, KPI tiles,
    Rounds (with up to 3 key notes per round, Expedition only), Top performers, Most improved, Takeaways (edited in
    Reports via Edit in Reports), then the week's lessons; Copy text (Discord) kept, Print/Rebuild stay in Reports.
  - Week picker: `expWeekPicked`; until someone picks a week the newest one is shown (weeks arrive a few at a time at
    load, and the first draw stuck on Nov 24 once the dashboard opened on Expedition).
- **Platform version:** `1797652695-21cb`
- **Files** (23; 2 changed):
  - `index.html` · 749090 bytes · `cf76184c1852e8f41299dac517e138f607fa1e06aa17bce60bd79bcf27973e0b`
  - `changelog.json` · 47741 bytes · `2b73b4faaf782da656afdd0e4aba17eb4bb153f1d78b8115702b07324335e976`
  - the other 21 unchanged from v12.0.0
- **Permission rules:** unchanged from v7.0.0.
- **Data after publishing:** none needed.
- **Archive:** GitHub `main`, release branch `release/v12.0.1`.

### v12.0.0 — 2026-12-18
- **Type:** major (new feature: Reports tab; also the build card, new rune reader and icons). Branches:
  `feature/reports`, `fix/myst-stars`, `feature/inv-autosave`, `fix/exp-roster-divider`, `feature/build-card`,
  `feature/build-card-2`, `feature/rune-reader`, `feature/rune-mythic` → `staging` → `release/v12.0.0` → `main`.
  Tried on staging by Daby throughout.
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** live was still v11.3.0 (platform version `1797492209-471d`); permission rules unchanged.
- **Headless test before publish:** full suite on staging: all suites pass (`run` 66/67, the expected offline-only
  "no JS errors" check) except `brief` and `lanes`, which still expected the old Roster landing. Both fixed for the
  Expedition landing on `release/v12.0.0` and rerun: `brief` 9/9, `lanes` 14/14. Rune reader: 1,224 of 1,227 test runes
  right, 1 "wrong" is Hago's Twinborn slot (either rune counts), 2 unsure.
- **Changes:** Reports tab (seasons, weekly recap with snapshots, report cards, trends, Sign-ups grid, incomplete
  presets, .xlsx downloads); build card in player details and the Builds tab (inline editing, inventory-only pickers,
  gear level, level rune icons incl. Mythic for ability/enhancement); Edit stats only edits stats; new rune reader
  (outline glyph match); mystling star fix; inventory autosave; Expedition default tab and "you" badge; roster dividers.
- **Capability:** `downloads` declared first (platform version `1797648705-6e5e`).
- **Platform version:** `1797649379-3ecf`
- **Files** (23; 9 changed or added):
  - `index.html` · 747144 bytes · `add5aef09fc33220000e0c056a9a1da41e866bec0abacb65e3eccfb814645f4f`
  - `changelog.json` · 47097 bytes · `3564b663973d5c78231c2c64f390b33912372a68a8253a9bdfaf6b4057f130b5`
  - `build-data.json` · 26580 bytes · `ea5f7d132ee2889b2f952682e3a2279681474e2beb68afb87df2967d92da59a9`
  - `rune-glyphs.png` · 192510 bytes · `a42102e1f27b1fe6caa9cd0df16e8c7e96a0dd338e2680dd4f09c66679f9d000`
  - `rune-glyphs.json` · 21760 bytes · `02485cc6e0f07ddcc158472e1451f340a785367119fb619dc10466b4a6dbe653`
  - `rune-icons.webp` · 508632 bytes · `c2b3d74bde06297982895840bb21865311d30833264968b4e48f26a3821e0ba8`
  - `rune-icons.json` · 11424 bytes · `ec40a76e45bac7126dfdd53d17a56095a5d1ce571b1e185353166d50ac95f390`
  - `rune-icons-flat.jpg` · 45374 bytes · `63d8e89eb150672e3ed4e281213f1a4709a581134ab40a4e43588ac710c2655c`
  - `rune-icons-flat.json` · 793 bytes · `5438fb60627f3ec21ec76b6892ae96a8b5a450d6d7cdab50ed30cad3ce6003d9`
  - the other 14 unchanged from v11.3.0
- **Permission rules:** unchanged from v7.0.0.
- **Data:** written on live right before publishing (Activity log): `regAssumed` on weeks 2026-11-02, 11-09, 11-16,
  12-01, 12-08; `joinedWeek` for 6 players, `leftAfter` for 3.
- **Archive:** GitHub `main`, release branch `release/v12.0.0`.

### v11.3.0 — 2026-12-17
- **Type:** minor (page improvements to the rosters and Expedition). Branches: `feature/roster-gear-dps`,
  `feature/exp-roster-columns`, `feature/roster-columns-order`, `feature/exp-subtab-tiles`, `feature/roster-notes` →
  `staging` → `release/v11.3.0` → `main`. Tried on staging by Daby throughout.
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** live was still v11.2.1 (platform version `1797438131-ce0e`); permission rules unchanged.
- **Headless test before publish:** full suite on `release/v11.3.0`: all 28 suites pass (`run` 66/67, the expected
  offline-only "no JS errors" check), `ux2` 58/58 with new checks for column order, matching values between the two
  rosters, the image spec, collapsed keys and centered section tiles.
- **Changes:**
  - Expedition roster: Roster tab's columns in Daby's order (⚓, Power, Character, Gear chips read-only, Runes, Artifacts,
    ATK bonus, Lane HP, Avg/Best DPS, DPS history, Notable changes); titled Roster.
  - Roster tab: Daby's column order; Best DPS and DPS history added; Avg DPS only from saved round results (the seed's
    November `dps.avg5` fallback removed).
  - Copy as image on both rosters is column-driven: same columns and rows as on screen (renderer gained gear chips,
    sparklines and a wider canvas).
  - Expedition section buttons are icon tiles above the week box (option C2); guilds in a fixed 2×2 grid (4 across on
    wide screens) so the box keeps one size.
  - Both rosters: one-line summary plus a collapsed "How to read this table" key.
- **Platform version:** `1797492209-471d`
- **Files** (17):
  - `index.html` · 634,310 bytes · `94064222d469514a1547a5f955fc41452e5e7dd92593aec4c42737c40f61948b` (changed)
  - `changelog.json` · 44,776 · `0657b4b2ec63bdcf8d7ed2e7e9b5d919fc11f6f6d64f1d13e915396f31caa120` (changed)
  - the other 15 unchanged from v11.2.1
- **Permission rules:** unchanged from v7.0.0.
- **Data after publishing:** none needed.
- **Archive:** GitHub `main`, release branch `release/v11.3.0`.

### v11.2.1 — 2026-12-16
- **Type:** patch (bug fix: rune reads). Branches: `fix/rune-reads` → `staging` → `release/v11.2.1` → `main`.
  Tried on staging by Daby twice (second round caught 그게그게's Epic still reading Mythic).
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v11.2.0 exactly, platform version `1797395944-c5c1`; permission rules
  unchanged).
- **Headless test before publish:** `runes` 38/38 (new Dec 16 fixtures: four 제왕요정 profile rings and 그게그게's three
  frames at the reader's still size; the v11.2.0 code fails 10 of the new checks), `video` 56/56, `presets` 41/41
  (one gear-read flake on an earlier run, passed six reruns), `presetorder` 24/24, `editshots` 27/27, `uploads` 22/22;
  on the release branch `runes`, `staging` 6/6, `v8` 27/27.
- **Changes:**
  - Tier from frame color: purple > 30% Epic (checked first), else red > 50% Mythic, else Legendary. Measured on 519
    runes at still size: Mythic 70-85% red, Epic 44-91% purple, Legendary <= 33% red / 12% purple. Magenta Epic
    frames used to pass the old Mythic test (red > 170, green < 80, 35%).
  - Profile ring icons widened 8% a side before matching (`RUNE.PAD.profile`), to the reference cells' framing:
    Star of Time 0.60 -> 0.92, Sword of Time 0.69 -> 0.94, Sprite Link 0.76 -> 0.98 (beats Sprite Multishot).
  - Recording vote: tier is the most-seen one (tie: higher); a slot is empty when no frame read a rune and half or
    more saw it empty.
  - 13 popup reference icons added (Sprite Link, Star of Time, Sword of Time in several tiers).
- **Platform version:** `1797438131-ce0e`
- **Files** (17):
  - `index.html` · 624,105 bytes · `ab329adc808e4a906fa537b24da7c3cdc506d1bcb1338f3424fd83da0a94fa99` (changed)
  - `changelog.json` · 43,248 · `3c751b6ea18ae88973e3374563c01db312087bd1ebd9684f0788023afdeeaa9a` (changed)
  - `rune-refs.jpg` · 1,089,368 · `b511ba0a76cd4b43e473ad55c29dc040f42e4a9b50c6174b2e31bf7b93ae5887` (changed)
  - `rune-refs.json` · 14,818 · `a432ec55600f1d7b3b5e1edbd0009e787e319d3e2bccf045f27ee906e1ef1700` (changed)
  - the other 13 unchanged from v10.0.0
- **Permission rules:** unchanged from v7.0.0.
- **Data after publishing:** none. Profiles saved with the old reader keep any wrong tiers until re-recorded.
- **Archive:** GitHub `main`, merge commit "Release v11.2.1" (`4cf07f2`).

### v11.2.0 — 2026-12-15 — live
- **Type:** minor (expands existing features). Branches: `feature/opponent-rosters`, `feature/presets-all-subs`,
  `feature/mark-week-complete`, `feature/artifact-totals`, `test/artifact-totals`, `docs/v11.2.0-draft` → `staging` →
  `release/v11.2.0` → `main`. Tried on staging by Daby first.
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v11.1.1 exactly, platform version `1797368861-c17e`; permission rules
  unchanged). Parked `fix/uploads-redraw` confirmed not included.
- **Headless test before publish:** full suite on staging: all pass except the known offline `run` font check (presets
  gear-read flake passed 41/41 on rerun). On the release branch: `weekres` 34/34, `staging` 6/6, `v8` 27/27.
- **Changes:**
  - Opponent rosters: one roster per guild across all weeks, from round results and roster scans; results never
    overwrite uploaded profiles; Same player / Different players checks for near-identical names; officers can edit
    profiles.
  - Separate DPS leave-out switches for us and the opponent per round; watched matches can be left out too.
  - Week results: officers can mark a week complete without round results (`final`, `finalAt`, `finalBy`), and reopen it.
  - Profile reader: Mythic/Legendary artifact stars come from the game's new totals under the Artifact grid (red and
    gold trophies); per-artifact counting removed (Daby: too time consuming; the in-game totals are accurate).
  - Lanes and presets reader: all-subs recordings work; the viewer's pinned bottom row no longer swaps presets.
- **Platform version:** `1797395944-c5c1`
- **Files** (17):
  - `index.html` · 622,719 bytes · `a28285566ae1aaca81d10fa6beb59c3694d48e8d1efc140408a6b8579099f39b` (changed)
  - `changelog.json` · 42,289 · `c5b502c5cf6088adb024239a4eaa9c81e6913bebf12d2d220db699750c915daa` (changed)
  - the other 15 unchanged from v10.0.0
- **Permission rules:** unchanged from v7.0.0.
- **Data after publishing** (logged): Week of Nov 24 R1 vs Unity `theirNoDps: true`, as planned.
- **Archive:** GitHub `main`, merge commit "Release v11.2.0" (`7de85bd`).

### v11.1.1 — 2026-12-15 — live
- **Type:** patch (fix). Branches: `fix/auto-final-week` → `release/v11.1.1` → `main`. Daby asked for it to go straight to
  live as a patch (no staging round).
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v11.1.0 exactly, platform version `1795837897-a129`; permission rules unchanged)
- **Headless test before publish:** full suite: all pass except the known offline `run` font check; `weekres` 24/24 (new:
  all rounds played but never marked final → final; a round still to play → in progress).
- **Fix:** nothing in the page ever set a week's `final`, so finished weeks (Nov 24) stayed "(in progress)" with "so far"
  standings. `weekIsFinal(w)`: final once every round has a result; used by the week picker and `weekResults`.
- **Platform version:** `1797368861-c17e`
- **Files** (17; sha256 confirmed against live):
  - `index.html` · 605,891 bytes · `bf9a4b0919445878bb190ab795bc319a9f5e87cf9e2714970ffb7b817b6842e5` (changed)
  - `changelog.json` · 40,658 · `4ef89ea0561a343fc5b57e2cc872648809d224a32036be41d1573da94d507590` (changed)
  - the other 15 unchanged from v10.0.0
- **Permission rules:** unchanged from v7.0.0.
- **Data after publishing** (logged): Week of Nov 24 `final: false → true`, per Daby.
- **Archive:** GitHub `main`, commit "Release v11.1.1: a week is final once all its rounds have results" (`ee36825`).

### v11.1.0 — 2026-11-27 — live
- **Type:** minor (page improvement: a switch on an existing feature). Branches: `feature/dps-leave-out` →
  `release/v11.1.0` → `main`. Tried on staging by Daby first (button first on Uploads, moved to the Rounds tab at his
  request).
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v11.0.0, platform version `1795822130-bdd3`; permission rules unchanged)
- **Headless test before publish:** full suite before the button move: all pass except the known offline `run` font
  check; after the move: `resreader` 42/42, `uploads`, `exp`, `weekres` all pass.
- **Platform version:** `1795837897-a129`
- **Files** (17; sha256 confirmed against live):
  - `index.html` · 605,473 bytes · `a0a67806d984c7ed92368edc18c70e05447fcc01e9b1f97a0202ed55c7e1b3b0` (changed)
  - `changelog.json` · 40,238 · `5443bcd20c44d8816f431e9dd9c15d4c27854755fb0f611288d0fc445e26b173` (changed)
  - the other 15 unchanged from v10.0.0
- **Permission rules:** unchanged from v7.0.0.
- **Changes:** see the v11.1.0 entry in `app/changelog.json` (2 items). Round field `noDps: true` = left out of DPS
  averages (player averages, week top DPS, lane planning); the round still shows on player histories, marked.
- **Data after publishing** (logged): Week of Nov 24 R1 set to `noDps`, its DPS-averages note and first key note
  reworded to match (same as staging).
- **Archive:** GitHub `main`, commit "Release v11.1.0: leave a round out of DPS averages" (`7fe6959`).

### v11.0.0 — 2026-11-27 — live
- **Type:** major (new feature: round results from screenshots). Branches: `feature/results-reader` → `release/v11.0.0`
  → `main`. Tested on staging first with Daby's real R1 upload (13 screenshots, checked value by value).
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v10.0.0 files exactly, platform version `1795744763-2645`; permission rules
  same as staging's)
- **Headless test before publish:** full suite (`tests/run_all.sh`): all pass except the known offline `run` "plain: no
  JS errors" check (font unreachable in sandbox). `resreader` 36/36.
- **Fix found in staging testing:** the first R1 upload dropped screen 13 (그랑 Right). Screens went to Claude in batches
  of 6 (6, 6, 1) and Claude answered the lone 13th screen as "screen 1". Now: answers are matched by order when the
  numbers don't line up, batches are even (13 → 5, 4, 4; also used by the profile and preset video readers), and the
  round's Results row names gaps in the other battle too. Re-upload on staging saved all 13.
- **Platform version:** `1795822130-bdd3`
- **Files** (17; all sha256 confirmed against live):
  - `index.html` · 603,886 bytes · `13818495b5c762011258b6570e076d1d2ba2cda90a6da1e6fd20ad74b789d787` (changed)
  - `changelog.json` · 39,640 · `4e7cc2bc451c363eb63f44fe9270c05dfb49372ddbe65b3bf514b39625dd0aed` (changed)
  - the other 15 unchanged from v10.0.0 (see its entry)
- **Permission rules:** unchanged from v7.0.0.
- **Changes:** see the v11.0.0 entry in `app/changelog.json` (6 items).
- **Data copied from staging after publishing** (logged in Claude's audit doc): Week of Nov 24 R1 results (0-3 vs
  Unity: lane results, our 24 players' stats, Unity's lanes and stats) and the other battle's observations (용기사 L 1-2,
  그랑 W 2-1). 그랑 names 할퀴기 and 그랑씌망치 use the screenshot spelling (the re-read had 할쿼기 and 그랑씨망치).
- **Archive:** GitHub `main`, commit "Release v11.0.0: round results from screenshots" (`8d1ffc3`).

### v10.0.0 — 2026-11-26 — live
- **Type:** major (new features: profile and lanes-and-presets video uploads, Expedition Uploads tab, edit builds from
  screenshots). Branches: `feature/expedition-uploads` (which already held `feature/video-import`,
  `feature/staging-env` and `feature/next-areas-arena`) → `release/v10.0.0` → `main`.
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v9.1.0 files exactly, platform version `1795454866-4ac8`; permission rules
  same as staging's)
- **Headless test before publish:** full suite (`tests/run_all.sh`): all pass except the known offline `run` "plain: no
  JS errors" check (font unreachable in sandbox) and `presets` preset 7, which fails about 1 run in 3 (Archerojj's
  weapon read as Dragoon when only one frame catches it; the review card lets you fix it).
- **Platform version:** `1795744763-2645`
- **Files** (17; all sha256 confirmed against live):
  - `index.html` · 575,719 bytes · `af34857a0df22751fc4590fe383ad9c005376aabbda0f2c7c61f4e416aa1fdd3` (changed)
  - `changelog.json` · 38,375 · `68682166b938069df248a539f69e323856bdc8c9f3903a3fac842ef9e1b5bfe7` (changed)
  - `build-data.json` · 26,487 · `0280d6f7fb9b1ba9c0190e65f05d4da031e9a5c19fda85518a480a6a0246901f` (changed)
  - `env.js` · 24 · `42b55c06…` (new, `AA_ENV = "live"`)
  - `rune-refs.jpg` `3b27158d…`, `rune-refs.json` `acd60aba…`, `gear-refs.jpg` `84e71296…`, `gear-refs.json`
    `83d57b83…`, `gear-digits.json` `961e9a23…`, `mystling-refs.jpg` `3b33dbd0…`, `mystling-refs.json` `f09ae1de…`,
    `examples/matchup-main.jpg` `9d2daa0f…`, `matchup-r1.jpg` `93c324ce…`, `matchup-r2.jpg` `2972a780…`,
    `matchup-r3.jpg` `0b3d76c3…` (new)
  - `expedition-seed.json` `009ef9b9…`, `roster-seed.json` `9e63aecd…` (unchanged)
- **Permission rules:** unchanged from v7.0.0.
- **Changes:** see the v10.0.0 entry in `app/changelog.json` (25 items).
- **Data copied from staging after publishing** (logged in Claude's audit doc): 43 roster members' video-read fields
  (power, artifacts, mystling, main build, Expedition preset; live-only fields such as the account link and DPS history
  kept), new members jamzai, Jess19 and sles, 46 shared inventories, the Week of Nov 24 with its 3 rounds and 3
  opponents. Daby's corrections applied on both: daybee's player-entered preset kept (blessing Rabbit's Foot), Gaga94's
  mixed gear, Tw3aKZ ★5, Abr0 ★5, slenderu ★2, sles ★0, TylerG ★0, taz96's preset gear = main build. MHARU renamed мнαяυ.
- **Archive:** GitHub `main`, commit "Release v10.0.0" (`200751a`).

### v9.1.0 — 2026-11-23 — live
- **Type:** minor (page improvement). First release under the branch workflow: `feature/help-first-visit` →
  `release/v9.1.0` → `main`.
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v9.0.0 files exactly, platform version `1795450144-c32b`)
- **Headless test before publish:** Help 22/22 (first visit with a plain link opens Help with the welcome line; second
  visit opens the Roster; a first visit straight to a tab isn't redirected; Roster hint); What's next 28/28; weekly
  results 22/22; Expedition UX 49/49; expedition 27/27; v8 27/27; activity 24/24; shared inventories 21/21; lanes 14/14;
  image/notes 11/11; results 11/11; message 9/9; full regression 66/67 (font unreachable in sandbox).
- **Platform version:** `1795454866-4ac8`
- **Files:**
  - `index.html` · 392,448 bytes · sha256 `a1b4c2c043e68d09732db9589fd11fddcbb147cb0cfc5e59c696cab37ab448ce` (changed)
  - `changelog.json` · 33,226 bytes · sha256 `698108f6843906600c1a9638fb1c59c07e6931716bdd0287501fefe5e88ff955` (changed)
  - `expedition-seed.json` `009ef9b9…`, `roster-seed.json` `9e63aecd…`, `build-data.json` `6fd7eeda…` (unchanged)
- **Permission rules:** unchanged from v7.0.0.
- **Changes:** First visit per browser with no tab in the link → Help with a welcome line ("Next time, the dashboard
  opens on the Roster."), marked with the existing `aa-help-seen` localStorage flag; later visits open on the Roster;
  tab links never redirected; no redirect when storage is unavailable. Getting Started step 1 updated.
- **Archive:** GitHub `main`, commit "Release v9.1.0".

### v9.0.0 — 2026-11-23 · first stable release
- **Type:** major (new feature: What's next). **Marked the first stable release** (per Daby, 2026-11-23). From here on, work
  happens on feature branches and releases ship in batches (see the repo README, "Branches").
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v8.2.1 files exactly, platform version `1795443035-eb42`)
- **Headless test before publish:** What's next 28/28 (tab last after Help; sub-tab names; plain planner names and roles
  idea; one-time copy of 25 items; officer add/edit/done/delete with confirm, logged; member sends idea + bug under their
  own record, edits, withdraws; officer reply + status in triage; Add/Remove from Upcoming features buttons; filters;
  phone width); weekly results/tabs 22/22; Expedition UX 49/49; expedition 27/27; v8 27/27; activity 24/24; shared
  inventories 21/21; lanes 14/14; image/notes 11/11; results 11/11; message 9/9; Help 14/14; full regression 66/67 (font
  unreachable in sandbox).
- **Platform version:** `1795450144-c32b`
- **Files:**
  - `index.html` · 391,654 bytes · sha256 `aa4112f1ec40ae55849a6a61a07fb3b9fc312863a09ebf779196b5937bbf23ef` (changed)
  - `changelog.json` · 32,790 bytes · sha256 `33aa286ae9e5acef9d2fc6c9d36695dd22596c964019b0e59952b5e311eceaea` (changed)
  - `expedition-seed.json` `009ef9b9…`, `roster-seed.json` `9e63aecd…`, `build-data.json` `6fd7eeda…` (unchanged)
- **Permission rules:** unchanged from v7.0.0. New paths fit the existing rules: `roadmap/<id>` and `triage/<uid>__<id>`
  (root rule: everyone reads, officers write), `meta/roadmap` (seed marker), `presets/<uid>/tickets/<id>` (member's own).
- **Changes:** New last tab "What's next" with sub-tabs Upcoming features (roadmap grouped by status; officers add, edit,
  delete; 25 starting items from the project docs and chats, copied in once by the first officer) and Ideas & bug reports
  (anyone sends; edit/withdraw while New; officers reply with status and public note; Add/Remove from Upcoming features
  buttons, credited to the sender; filters Open, Ideas, Bugs, Closed, Everything). All actions in the activity log. Help
  and both Claude Docs guides updated.
- **Archive:** GitHub `main`, commit "Release v9.0.0".

### v8.2.1 — 2026-11-23
- **Type:** patch (readability and wording)
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v8.2.0 files exactly, platform version `1795407371-681d`)
- **Headless test before publish:** Expedition UX 49/49 (roster key as bullets with bold labels); expedition 27/27 (new-week
  check no longer hard-codes the date); v8 data model 27/27; activity 24/24; shared inventories 21/21; weekly results
  22/22; lanes 14/14; image/notes 11/11; results 11/11; message 9/9; Help 14/14; full regression 66/67 (font unreachable
  in sandbox).
- **Platform version:** `1795443035-eb42`
- **Files:**
  - `index.html` · 363,914 bytes · sha256 `d1a4291adfeddce826549ce412d2800986ee79bd1492aedfcf75b7df363e6736` (changed)
  - `changelog.json` · 31,631 bytes · sha256 `b746f77acfb0961bac216a61da7197cf2831d78a067f34ac4cfd6168a67b426d` (changed)
  - `expedition-seed.json` `009ef9b9…`, `roster-seed.json` `9e63aecd…`, `build-data.json` `6fd7eeda…` (unchanged)
- **Permission rules:** unchanged from v7.0.0.
- **Changes:** Expedition roster intro paragraph → bold summary (`#players-summary`, "Most players have no note…" removed)
  plus a bulleted key with bold labels (`#players-key`), no hover hints. "on (their/your) current gear (set)" → "using
  (their/your) current build preset" everywhere (key, Best DPS tooltip, image footer, "1 round using current build
  preset", lane-comparison notes, Help); both Claude Docs guides match.
- **Archive:** GitHub `main`, commit "Release v8.2.1".

### v8.2.0 — 2026-11-22
- **Type:** minor (page improvements)
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v8.1.1 files exactly, platform version `1795406494-015d`)
- **Headless test before publish:** weekly results/changelog 22/22 (Change log and Activity log tabs, names, #changelog,
  #activity, old #changes, link follows the tab); Expedition UX 48/48 (player page spells out mixed gear); activity 24/24;
  expedition 27/27; v8 data model 27/27; shared inventories 21/21; lanes 14/14; image/notes 11/11; results 11/11;
  message 9/9; Help 14/14; full regression 66/67 (font unreachable in sandbox).
- **Platform version:** `1795407371-681d`
- **Files:**
  - `index.html` · 363,509 bytes · sha256 `1ffd9aeb23b8194f711e94ee5649685472f924b8d3d324e8073c8b9d337e24d4` (changed)
  - `changelog.json` · 31,069 bytes · sha256 `6ffd1de1d446a323db44cc4e187fdd8ab3680b1499f88eb3b19a3864af04bee5` (changed)
  - `expedition-seed.json` `009ef9b9…`, `roster-seed.json` `9e63aecd…`, `build-data.json` `6fd7eeda…` (unchanged)
- **Permission rules:** unchanged from v7.0.0.
- **Changes:** Version badge opens two sub-tabs (`#changes-sub`): Change log and Activity log; links `#changelog` and
  `#activity` (old `#changes` still routes), tab switches update the link via replaceState. Activity log description
  updated for v8 storage and "by Claude" entries. Expedition player page "Gear now" spells out mixed gear. Help tab
  brought up to date with v8.0.0–v8.2.0 (round cards, Back button, Mixed, roster search, opponent tiles, the two tabs, who
  changed something, officer inventory edits, 3 opponents a week, "by Claude" results, inventory visibility); both
  Claude Docs guides updated to match.
- **Archive:** GitHub `main`, commit "Release v8.2.0".

### v8.1.1 — 2026-11-22
- **Type:** patch (fixes)
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v8.1.0 files exactly, platform version `1795404579-7efd`)
- **Headless test before publish:** Expedition UX 47/47 (week scope in round order; Show all: selected week first with no
  heading, then other weeks newest first with headings, each in round order; older week selected; Back to Expedition
  roster restores scroll); expedition 27/27 (Back to Rounds); v8 data model 27/27; activity 24/24; shared inventories 21/21;
  weekly results 16/16; lanes 14/14; image/notes 11/11; results 11/11; message 9/9; Help 14/14; full regression 66/67
  (font unreachable in sandbox).
- **Platform version:** `1795406494-015d`
- **Files:**
  - `index.html` · 359,915 bytes · sha256 `b9fa530fbae896612afb7d7f7cbc4052e25958b30b5447bd64543aafecb3be36` (changed)
  - `changelog.json` · 30,031 bytes · sha256 `6502e47ff49c6d74b877afa6e5fa5efa1a2de075ff07c75f3863ec4b9327fc94` (changed)
  - `expedition-seed.json` `009ef9b9…`, `roster-seed.json` `9e63aecd…`, `build-data.json` `6fd7eeda…` (unchanged)
- **Permission rules:** unchanged from v7.0.0.
- **Changes:** Opponents: tiles sorted by round faced within a week; Show all puts the selected week first (no heading;
  the panel title names it), then other weeks newest first with week headings (per Daby); a guild opened by link opens
  its selected-week tile, else its latest. Player pages: "← Back to …" at the top (Expedition roster, Rounds, Opponents,
  Week results or Roster) via `openPlayer`/`expBack`, restoring scroll; the old "All players" button removed.
- **Archive:** GitHub `main`, commit "Release v8.1.1".

### v8.1.0 — 2026-11-22
- **Type:** minor (page improvements)
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v8.0.0 files exactly, platform version `1795400020-ba15`)
- **Headless test before publish:** Expedition UX 41/41 (one week per opponent tile incl. Happiness Nov 2 tile, tile order;
  Mixed gear tooltip; Character heading with Resonance under it on both rosters; Expedition roster search by name,
  resonance, "mixed"; focus kept while typing); expedition 26/26; v8 data model 27/27; activity 24/24; shared
  inventories 21/21; weekly results 16/16; lanes 14/14; image/notes 11/11; results 11/11; message 9/9; Help 14/14; full
  regression 66/67 (font unreachable in sandbox).
- **Platform version:** `1795404579-7efd`
- **Files:**
  - `index.html` · 358,041 bytes · sha256 `e96dd7b62b09d32731f3a295bedda9c9f8020116dcd19a6999916e5026f45a6c` (changed)
  - `changelog.json` · 29,461 bytes · sha256 `f04615b179666c56145a1dd6d6366502c31fb1c32b811e36d3aab13be6ff6681` (changed)
  - `expedition-seed.json` `009ef9b9…`, `roster-seed.json` `9e63aecd…`, `build-data.json` `6fd7eeda…` (unchanged)
- **Permission rules:** unchanged from v7.0.0.
- **Changes:** Opponents: every tile is one guild in one week (`data-guild`/`data-week`); Show all adds a tile per other
  week each guild appeared in (faced, in our group, or seen in other guilds' matches), this week's guilds' earlier weeks
  first; week power from that week's group; editor on each guild's first tile. Expedition roster: `gearMix()` → "Mixed"
  with sets and piece counts in the tooltip; one Character column with resonance under it (both rosters' headings read
  Character / Resonance via `sub`); search (`pSearch`, `#players-search`). Images: "Character / resonance" column. Help
  text updated.
- **Archive:** GitHub `main`, commit "Release v8.1.0".

### v8.0.0 — 2026-11-22
- **Type:** major (new data model: guild data in the database)
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v7.4.0 files exactly, platform version `1795393250-9fc3`)
- **Database backup before publish:** `data/db-exports/2026-11-22/` (audit 1 doc, presets 1, roster 2).
- **Headless test before publish:** v8 data model 27/27 (one-time copy, member page with seed files removed, pre-v8
  records, older-tab saves, member record split, the published v7.4.0 page on v8 data); activity 24/24; shared
  inventories 21/21; expedition 26/26; Expedition UX 28/28; weekly results 16/16; lanes 14/14; image/notes 11/11;
  results 11/11; message 9/9; Help 14/14; full regression 66/67 (font unreachable in sandbox). Dress rehearsal on a copy
  of the live database: clean.
- **Platform version:** `1795400020-ba15`
- **Files:**
  - `index.html` · 353,498 bytes · sha256 `9a6b3b3a9e3ecedd65537dd9a0e2d37e6796dcb95b515497e8a884dda658af8f` (changed)
  - `changelog.json` · 28,527 bytes · sha256 `edca673722c8197e55f2d210e47d2d7f27b4e53931771755d6562b6103a39327` (changed)
  - `expedition-seed.json` `009ef9b9…`, `roster-seed.json` `9e63aecd…`, `build-data.json` `6fd7eeda…` (unchanged; the
    seeds are now only the one-time copy source and the fallback)
- **Permission rules:** unchanged from v7.0.0.
- **Changes:** see `docs/DATA-MODEL.md`. Rounds, opponents, scans, other guilds' matches, findings and the roster are
  separate database records (first officer to open v8 copies the seeds in once; `meta/migration` records it). Members'
  `presets/<id>` split into preset, `meta/link`, `meta/inventory`, `log/<yyyy-mm>` (append-only in the page; officers'
  copies flag edits/removals). Officers' log is `audit/<id>/months/<yyyy-mm>`; "Load older entries" removed. Fallbacks
  to the old records everywhere. Rounds tab keeps choosing the current round until one is tapped. Versions note points
  at GitHub. Numbering: patch now means maintenance and bug fixes (per Daby).
- **Known limit:** a v7.4 tab still open won't show rounds of weeks saved in v8 until it updates (automatic at its next
  quiet moment).
- **Archive:** GitHub `main`, commit "Release v8.0.0".

### v7.4.0 — 2026-11-22
- **Type:** minor (page adjustments)
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v7.3.0 files exactly, platform version `1795391812-44ce`)
- **Headless test before publish:** Expedition UX suite 28/28 (incl. Notable heading left-aligned); expedition 26/26 (main
  Roster Avg DPS shows "165 K/s"); shared inventories 20/20; activity 19/19; weekly results 16/16; lanes 14/14;
  image/notes 11/11; message 9/9; results 11/11; Help 14/14; full regression 66/67 (favicon/font unreachable in sandbox).
- **Platform version:** `1795393250-9fc3`
- **Files:**
  - `index.html` · 338,668 bytes · sha256 `1bcf978bd8a3960166fd6a0951b863a62d5eac3d968a5a7f8957d50d7eb635d4` (changed)
  - `changelog.json` · 27,470 bytes · sha256 `45b55347623dc0e72319f6125016e87a2c3417a62ae1623df04c9244bcb7da22` (changed)
  - `expedition-seed.json` `009ef9b9…`, `roster-seed.json` `9e63aecd…`, `build-data.json` `6fd7eeda…` (unchanged)
- **Permission rules:** unchanged from v7.0.0.
- **Changes:** "DPS avg"/"DPS Avg" → "Avg DPS" in every visible label (both rosters, player pages, image exports, Help,
  Findings); main Roster Avg DPS cells show "N K/s" and the heading is one line; Expedition roster Notable heading
  left-aligned (`left: true` on the column).
- **Archive:** GitHub `main`, commit "Release v7.4.0".

### v7.3.0 — 2026-11-22
- **Type:** minor (page fixes)
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v7.2.0 files exactly, platform version `1795389525-60c2`)
- **Headless test before publish:** Expedition UX suite 27/27 (incl. multi-week guild shows only the selected week; Show
  all guilds shows every week; phone roster floating heading pinned left and under the top bar); expedition 26/26; shared
  inventories 20/20; activity 19/19; weekly results 16/16; lanes 14/14; image/notes 11/11; message 9/9; results 11/11;
  Help 14/14; full regression 66/67 (favicon/font unreachable in sandbox).
- **Platform version:** `1795391812-44ce`
- **Files:**
  - `index.html` · 338,655 bytes · sha256 `3b09840cd2414dc53c9db41dc079b9685cbff4fd71c89e84f1fc9f13d8c62201` (changed)
  - `changelog.json` · 27,102 bytes · sha256 `4522bd2ef5ca3c14215a09ac5f9adc50d3278fdbd407a07c9f5878dc51515dec` (changed)
  - `expedition-seed.json` · sha256 `009ef9b9…` (unchanged, `v7.1.0/`) · `roster-seed.json` · sha256 `9e63aecd…`
    (unchanged, `v6.7/`) · `build-data.json` · sha256 `6fd7eeda…` (unchanged, `v6.7/`)
- **Permission rules:** unchanged from v7.0.0.
- **Changes:**
  - Main Roster: the real heading row is no longer moved (its Player cell is sticky-left again). `buildRosterFloat()`
    makes a separate fixed copy (`#roster-float`: cloned thead + a corner copy of the Player cell), shown by
    `syncRosterFloat()` once the headings scroll under the top bar; widths and padding copied from the real cells,
    side-scroll synced with translateX; clicks forwarded to the real heading buttons. Rebuilt on every header render.
  - Opponents: `weekOnly` (selected week, Show all off) limits the summary week label, "Week of …:" lane habits, lane
    history, player results and the roster scan (scan dated within the week) to the selected week; Show all lists every
    week and the latest scan.
- **Archive:** `dashboard/releases/v7.3.0/` (index.html, changelog.json; sha256 verified) + expedition-seed.json from
  `v7.1.0/`, roster-seed.json and build-data.json from `v6.7/`

### v7.2.0 — 2026-11-22
- **Type:** minor (page improvements and fixes)
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v7.1.0 files exactly, platform version `1795385946-d5f0`)
- **Headless test before publish:** Expedition UX suite 25/25 (columns, DPS avg tooltip, perf-dot tooltip, header sort +
  chips + reset, phone: opponent details stay in the screen, roster Player heading pinned left and under the top bar);
  expedition 26/26 (6-round roster DPS; 3-opponent cap: 0 of 3 → form closes at 3; existing guild attached to the week
  without duplicating); shared inventories 20/20; activity 19/19; weekly results 16/16; lanes 14/14; image/notes 11/11;
  message 9/9; results 11/11; Help 14/14; full regression 66/67 (favicon/font unreachable in sandbox). Phone widths checked
  in Chrome at 390px; iPhone Safari not available in the sandbox (Daby to confirm the roster heading fix on device).
- **Platform version:** `1795389525-60c2`
- **Files:**
  - `index.html` · 334,356 bytes · sha256 `90de00dfbd058fd9a9f0e18ae37b94d71c77bdb4452c3a0c95c1f9bf42777a56` (changed)
  - `changelog.json` · 26,476 bytes · sha256 `4072694d1dbe794c73cea00524a70a6f8853ef4e7777cf87cf0d9d1dad0851a7` (changed)
  - `expedition-seed.json` · sha256 `009ef9b9…` (unchanged, `v7.1.0/`) · `roster-seed.json` · sha256 `9e63aecd…`
    (unchanged, `v6.7/`) · `build-data.json` · sha256 `6fd7eeda…` (unchanged, `v6.7/`)
- **Permission rules:** unchanged from v7.0.0.
- **Changes:**
  - `dpsAvg5` now averages the last 6 counted rounds (current gear, full stats); help and labels updated; main Roster uses it.
  - Expedition roster (`PCOLS`, `pSortStack`): Player, Gear, DPS avg, Best DPS, Performance, Notable; vs lane, Alive at end,
    Rounds and the trend sparkline removed (vs lane stays on player pages). Header sorting like the main Roster with sort
    chips and "Reset to DPS avg"; Notable sorts by signed weight; Performance not sortable. DPS avg tooltip "Based on last X
    played rounds". `perfChart()`: last 6 played rounds per player, own scale, right-aligned, hollow dots for other gear set
    or partial rounds, `.perftip` tooltip "Week of … · Round N: X K/s", latest value after the line.
  - Opponents: officers' add form attaches the guild to the week on screen ("New opponent guild name", "Add to this week",
    "x of 3 added"); closes with a note at 3. Fixed: seed opponents have no `name`, so "Edit this opponent" (and adding)
    saved to a nameless doc; `name` is now filled in.
  - Phones: header cells shift individually instead of the whole thead (iPhone Safari dropped the sticky Player heading
    inside a transformed row); the roster's Player heading follows the side-scroll in code (`translate(scrollLeft, shift)`),
    scroll listener in capture mode. `.stack > *` and opponent card bodies get `min-width: 0` so wide tables scroll inside
    their wrapper instead of widening the page. Round cards 178px under 560px; countdown chip "Locks 12h 46m"; lane-dot
    labels don't wrap.
- **Archive:** `dashboard/releases/v7.2.0/` (index.html, changelog.json; sha256 verified) + expedition-seed.json from
  `v7.1.0/`, roster-seed.json and build-data.json from `v6.7/`

### v7.1.0 — 2026-11-22
- **Type:** minor (page fixes plus round-note data)
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v7.0.0 files exactly, platform version `1795384098-1448`)
- **Headless test before publish:** Expedition UX suite 20/20 (incl. show/hide all guilds, notes as bullets in the
  results card, R1/R3 test-result notes, pinned Builds bar); expedition 23/23; shared inventories 20/20; activity 19/19;
  weekly results 16/16; lanes 14/14; image/notes 11/11; message 9/9; results 11/11; Help 14/14; full regression 66/67
  (favicon/font unreachable in sandbox).
- **Platform version:** `1795385946-d5f0`
- **Files:**
  - `index.html` · 328,216 bytes · sha256 `256af5dbcb9d3fedbb32be2f3e3ec44d5b54c194eaf93d82f2c77928fccedaf0` (changed)
  - `changelog.json` · 25,257 bytes · sha256 `b37ba9f547796bd6450b2c161e6976301c9103785d496edaf9223aec72117400` (changed)
  - `expedition-seed.json` · 199,809 bytes · sha256 `009ef9b925f67cdda83ca2475ff1e3c9944df3f70970dec1a800b3379f77a781`
    (changed: Nov 16 R1–R3 notes with test results)
  - `roster-seed.json` · sha256 `9e63aecd…` (unchanged, `v6.7/`) · `build-data.json` · sha256 `6fd7eeda…` (unchanged,
    `v6.7/`)
- **Permission rules:** unchanged from v7.0.0.
- **Changes:**
  - `noteLines()` shared by round notes, Round details, Week results and the Round results card; the card's markdown
    (and Copy text) now has a "📝 **Notes**" heading with "- " bullets and bold "Label:" prefixes.
  - Week of Nov 16 notes (make_expedition.py): R1 healing + 5 test results (KatieCarmine gear switch, bench Dragoon,
    weak-anchor stack, MHARU Helix, artifacts deferred to R3); R2 plan, healing, lesson, "no tests"; R3 Lineup/Change/
    Power/Prediction/Result + results for all 8 tests (from `claude/archero2-expedition-2026-11-16-r3-results.md` and the
    R3 officer message), inconclusive ones marked as such.
  - Opponents: v7.0.0's search, faced/seen filter and highlighting removed. Header "<week> opponents" + `#opp-all`
    toggle ("Show all guilds (N)" / "Hide other weeks"); earlier guilds listed below this week's under "Other weeks".
    This week's guild cards show that week's lane history and player results; other guilds show all weeks. Opening an
    off-week guild by link turns the toggle on.
  - Builds: `.buildsbar` (heading, New custom build, Save, build picker, build meta) pinned under the top bar.
- **Archive:** `dashboard/releases/v7.1.0/` (index.html, changelog.json, expedition-seed.json; sha256 verified) +
  roster-seed.json and build-data.json from `v6.7/`

### v7.0.0 — 2026-11-22
- **Type:** major (new features: shared inventories, roster indicators, Opponents search and player results)
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v6.9.0 files and rules exactly, platform version `1795373623-5e55`;
  `expedition/` empty, so the seed drives every week)
- **Headless test before publish:** shared inventories 20/20; new Expedition UX suite 17/17 (default round, no goal,
  Roster order, no Rounds column, "245 K/s" no-wrap, one-line headers, pinned round bar and table headers, Opponents
  week scope / search / filters, lane history stats, notes bullets); expedition 23/23; activity 19/19; weekly results
  16/16; lanes 14/14; image/notes 11/11; message 9/9; results 11/11; Help 14/14; full regression 66/67 (favicon/font
  unreachable in sandbox). Round cards checked at desktop and 390px phone width in played, in-progress and upcoming
  states.
- **Platform version:** `1795384098-1448`
- **Files:**
  - `index.html` · 329,432 bytes · sha256 `ed886c5762737aa4050f2385bb352b50d17a6e56bc0fe47f3eeb4c6165755047` (changed)
  - `changelog.json` · 24,441 bytes · sha256 `84cb490d17e61ee58fd3308d4fa4cc3a6250a325d23a98d3391f34319fcc17ed` (changed)
  - `expedition-seed.json` · 197,788 bytes · sha256 `1e49be0cd47c017a2a852f1cb48a9179c862d2691e9499f582ebd6490906f59a`
    (changed: Nov 16 R3 note split into labeled lines)
  - `roster-seed.json` · sha256 `9e63aecd…` (unchanged, `v6.6/`) · `build-data.json` · sha256 `6fd7eeda…` (unchanged,
    `v6.6/`)
- **Permission rules:** unchanged. The planned `inventory/{self}` rule was refused by the platform (this artifact holds
  writing from outside the org, so its declaration can't be changed from here). Workaround: a player's own shared
  inventory lives on `presets/<user id>.shared` (already self-writable); officers' edits for a player go to
  `inventory/<member id>` (`byOfficer: true`, admin write under the root rule). `invSubs` merges both.
- **Changes:**
  - Shared inventories: everyone can view; players edit their own (saving also updates `presets/<id>.shared`); officers
    edit anyone's from the roster ("Save to <IGN>", logged before → after). Officer edits are pulled into the player's
    own inventory on their next visit with a note. Existing private inventories are shared on the player's next visit,
    with a one-time notice. Builds stay private except the Expedition preset.
  - Roster: Account linked (incl. members' own links via `presets/<id>.memberId`) and Inventory columns ("✓ Filled"
    opens the read-only view; officers see "Empty · add").
  - Expedition rounds: fixed-size round cards (220px; round, date, opponent, L/M/R lane dots, status chip with a lock
    countdown) replace the R1/R2/R3 pills; pinned under the top bar (`.stickybar`); open on the first unplayed round,
    or the last round once the week is over (also on week change). Phones scroll the row to the open round.
  - Round notes render as bullets (`notesList`: one per line, else per sentence; "Label:" lines get a bold label).
  - Week header: goal line removed.
  - Players sub-view renamed Roster and moved before Opponents. Rounds column removed; DPS average tooltip gives the
    round count, grey under 3 rounds.
  - `fmtRate()`: DPS reads "92 K/s" everywhere; `td.num` never wraps.
  - Opponents: selected week by default (`#opp-scope`), All weeks option, faced / seen filter (`#opp-kind`), guild or
    player search (`#opp-q`, tags and opens matches, highlights the player). Lane history lists each player's DPS ·
    seconds survived (✓ alive at the end; fight length from lane results or the longest survivor of both sides), plus a
    Player results table (lanes by round, avg / best DPS, avg survived, alive at end, total damage).
  - All tables: headers stay under the top bar (and the round bar) while scrolling, via the generalized
    `syncRosterHead` transform; `th` never wraps.
- **Archive:** `dashboard/releases/v7.0.0/` (index.html, changelog.json, expedition-seed.json; sha256 verified) +
  roster-seed.json and build-data.json from `v6.6/`

### v6.9.0 — 2026-11-22
- **Type:** minor (page fix: player notes)
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v6.8.0 files and rules exactly, platform version `1795371680-98e2`; no new
  activity since v6.8.0)
- **Headless test before publish:** activity 19/19; weekly results 16/16; expedition 21/21; lanes 14/14; image/notes
  11/11; message 9/9; results 11/11; Help 14/14; full regression 66/67 (favicon/font unreachable in sandbox). Player
  pages for Terminus323, Hago26 and KatieCarmine checked by hand.
- **Platform version:** `1795373623-5e55`
- **Files:**
  - `index.html` · 304,364 bytes · sha256 `445dad5ddc206d98010ed1eda03b364a04c94e559e4527cca8dc7d934d171ede` (changed)
  - `changelog.json` · 23,908 bytes · sha256 `4139ff6cc41b46af7a15bb10726a11f2bb3e0047d15eac4b02a597a41943bd42` (changed)
  - `expedition-seed.json` · sha256 `71c83975…` (unchanged, `v6.7/`) · `roster-seed.json` · sha256 `9e63aecd…` (unchanged,
    `v6.5/`) · `build-data.json` · sha256 `6fd7eeda…` (unchanged, `v6.6/`)
- **Permission rules:** unchanged from v6.8.0.
- **Changes (reported by Daby on Terminus323's page):** "new: 1 round" contradicted the 8 rounds listed (7 Oracle rounds
  are shown but not counted) and "Consistently out-damages lanemates" rested on his single Dragoon round (4.89× lane
  median; 0.27–0.70× on Oracle). Now: "1 round on current gear" with the count of uncounted earlier rounds;
  "consistently"/"usually" notes need 3+ counted rounds and state median + count; 1–2 rounds → "too early to call it
  a pattern"; players who switched gear get their lane-relative median on the earlier set; the duplicate ⚑ lane line
  is skipped under 3 counted rounds.
- **Archive:** `dashboard/releases/v6.9.0/` (index.html, changelog.json; sha256 verified) + expedition-seed.json from
  `v6.7/`, roster-seed.json from `v6.5/`, build-data.json from `v6.6/`

### v6.8.0 — 2026-11-22
- **Type:** minor (page changes; first release under the three-part numbering, each part starting at 0)
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v6.7 files and rules exactly, platform version `1795369347-28f5`; no
  `expedition/`, `notes/` or `presets/` docs; `audit/` holds Daby's 6 entries from v3.2–v3.3, which display fine)
- **Headless test before publish:** activity suite 19/19 (officer before→after + how; 400-entry monthly archive;
  filters, search, CSV; member log in `presets/<id>`; officer copy + tamper flags for edited/removed entries; no
  double copies); weekly results 16/16 (incl. tab order, version badge opens the changelog, `#changes` still works);
  expedition 21/21; lanes 14/14; image/notes 11/11; message 9/9; results 11/11; Help 14/14; full regression 66/67
  (favicon/font unreachable in sandbox). Test mock gained `get()` on collections and `__fire()`.
- **Platform version:** `1795371680-98e2`
- **Files:**
  - `index.html` · 303,043 bytes · sha256 `e03ca708ef81f757e21177ff4e210ba0e73b65bedb5f7613f245c1b1043ecbc5` (changed)
  - `changelog.json` · 23,053 bytes · sha256 `59833465c88f8dbb743b2698a2bc9e12642df2d352299cadf2285fee1602230f` (changed)
  - `expedition-seed.json` · sha256 `71c83975…` (unchanged, `v6.7/`) · `roster-seed.json` · sha256 `9e63aecd…` (unchanged,
    `v6.4/`) · `build-data.json` · sha256 `6fd7eeda…` (unchanged, `v6.6/`)
- **Permission rules:** unchanged from v6.7. Untested against the live database: whether `audit/{self}` covers
  `audit/<id>/months/...`. If not, archiving fails safe (entries stay in the main doc).
- **Changes:**
  - Tabs: Inventory, Builds, Roster, Expedition, Training Ground, Help. Changelog tab removed; the version badge (gold,
    `.vbtn`) opens it (`#changes` still routes there). Help text and both Claude Docs guides updated.
  - Expedition: Week results moved to its own sub-view (`#exp-results`, data-sub `results`).
  - Activity log: `logEvent(action, detail, {changes, src})` with `diffObj` before→after (empty lists/objects ignored;
    `updatedAt/updatedBy/v/presetUpdatedAt` skipped) on saveMember, saveWeek, saveOpponent, notes; `src` typed /
    screenshot / builds. Monthly archive past 400. Members' changes (preset push, Training Ground posts/deletes) →
    `presets/<id>.log` (≤300); preset push keeps the existing log. Officers' pages copy new member entries into their
    own `audit/<id>` (`mirrorOf`); the view shows the copy and flags later edits/removals. Training Ground posts from
    `tg-results` (newest 300) shown too. Filters (who, type), search (incl. changes), Load older entries, CSV export.
  - Versions panel text: only the last 5 releases are archived.
- **Archive:** `dashboard/releases/v6.8.0/` (index.html, changelog.json; sha256 verified) + expedition-seed.json from
  `v6.7/`, roster-seed.json from `v6.5/`, build-data.json from `v6.6/`

### v6.7 — 2026-11-22
- **Type:** sub-version (improvement to the Expedition tab)
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v6.6 files and rules exactly, platform version `1795363298-647e`; no
  `expedition/` or `notes/` overrides)
- **Headless test before publish:** new weekly-results suite 11/11 (empty before R1, mid-week with R3 hidden, final;
  week note saved to `notes/<week>-week`; copy as image); expedition 21/21; lanes 14/14; image/notes 11/11;
  message 9/9; results 11/11; Help 14/14; full regression 66/67 (favicon/font unreachable in sandbox). Older tests
  re-scoped to the round notes / round panel where the new card's notes and layout overlapped.
- **Platform version:** `1795369347-28f5`
- **Files:**
  - `index.html` · 289,369 bytes · sha256 `30b7833c3e35cc56bcf0e4884bcaeb72d3becdfc9e1706399f8c92ebb733bc96` (changed)
  - `expedition-seed.json` · 197,747 bytes · sha256 `71c83975b250fc400502e1b107f00722b8a33803723556911772d0ee403ac237` (changed)
  - `changelog.json` · 21,831 bytes · sha256 `0e33ee4fdd0d19cb6901e056c90c9f2ded0046929230169929b90ba2507c7345` (changed)
  - `roster-seed.json` · sha256 `9e63aecd…` (unchanged, `v6.1/`) · `build-data.json` · sha256 `6fd7eeda…` (unchanged, `v6.6/`)
- **Permission rules:** unchanged from v6.6 (week notes at `notes/<week>-week` are covered by the root rule).
- **Changes:**
  - Rounds view: weekly results card above the round tabs (`weekResults`, `weekResultsMd`, `weekResultsCard`).
    Empty before R1; then record, flags of N, points, damage, place, standings so far (our rounds + logged
    observations; 3 pts a win; lists matches not yet logged), each round as a block (result, lanes won + damage,
    up to 3 `keyNotes`, falling back to `notes`), top 3 DPS for the week (2+ counted rounds). Final (w.final and all
    rounds played): game standings and damage total, plus `lessons` as "What we learned this week". Copy text /
    Copy as image. Week notes (officers) at `notes/<week>-week`.
  - Week header: standings chips removed (now in the card).
  - Data: week of Nov 16 `keyNotes` (3 per round) and `lessons` (7 conclusions), written 2026-11-22 after R3.
  - `changelog.json` numbering note updated with the patch rule.
- **Archive:** `dashboard/releases/v6.7/` (index.html, expedition-seed.json, changelog.json; sha256 verified) +
  roster-seed.json from `v6.5/`, build-data.json from `v6.6/`

### v6.6 — 2026-11-22
- **Type:** sub-version (data backfill)
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v6.5 files and rules exactly, platform version `1795360870-950f`; no
  `expedition/`, `opponents/` or `notes/` overrides)
- **Headless test before publish:** results 11/11; expedition 21/21; lanes 14/14; image/notes 11/11; message 9/9;
  Help 14/14; full regression 66/67 (favicon/font unreachable in sandbox). Test bounds raised: notable badges ≤12
  (was 6/8) because Nov 2 R2/R3 now count toward DPS; player-detail check no longer pins a specific week.
- **Platform version:** `1795363298-647e`
- **Files:**
  - `expedition-seed.json` · 194,839 bytes · sha256 `20d38fda3bc28de9923ac247a00e707d7da460566db74594efe90e90a22ed595` (changed)
  - `changelog.json` · 20,862 bytes · sha256 `e7efe62a52e09a46925f0721312e061931c6067ca3c5cd79b7a8378e54e76594` (changed)
  - `index.html` · sha256 `7998be8ca9ebc044db6e995792e9b0bcd9886db89b39acb0678df2f4012ff450` (unchanged, archived in `dashboard/releases/v6.5/`)
  - `roster-seed.json` · sha256 `9e63aecd…` (unchanged, `v6.1/`) · `build-data.json` · sha256 `6fd7eeda…` (unchanged, `v3.1/`)
- **Permission rules:** unchanged from v6.5.
- **Changes:** Nov 9 week R1–R3 and Nov 2 week R1 (partial), R2, R3 backfilled from Details screens (Daby,
  2026-11-22): our damage/survival/healing, opponent damage/survival/DPS, full opponent lineups. Observations added
  or completed: おぶんぐさん/Moonfall/Whispers all 3 rounds; BlockMagic vs PWNZ R2; Happiness vs PWNZ R3 (both sides).
  Nov 2 R2/R3 no longer `partialStats`. Lane totals matched to screens (≤0.05M changes).
- **Archive:** `dashboard/releases/v6.6/` (expedition-seed.json, changelog.json, and build-data.json re-archived
  here after v3.1's folder was pruned; all sha256 verified) + index.html from `v6.5/`, roster-seed.json from `v6.1/`.
  (First attempt to archive the seed was refused because the project was full; it went in after the pruning below.)

### v6.5 — 2026-11-22
- **Type:** sub-version (minor adjustment + data backfill)
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v6.4 files and rules exactly, platform version `1795359716-9203`; no
  `expedition/` or `opponents/` overrides)
- **Headless test before publish:** results 11/11; expedition 21/21; lanes 14/14; image/notes 11/11; message 9/9;
  Help 14/14; full regression 66/67 (the one "fail" is the favicon and Google font being unreachable from the test
  sandbox). Backfilled opponent DPS (damage ÷ survival) matched every previously logged DPS value.
- **Platform version:** `1795360870-950f`
- **Files:**
  - `index.html` · 282,212 bytes · sha256 `7998be8ca9ebc044db6e995792e9b0bcd9886db89b39acb0678df2f4012ff450` (changed)
  - `expedition-seed.json` · 141,612 bytes · sha256 `fa4ced6373fdf8c070ae7dcd19d2c9456b68d24732afdecdce6a112b2e9e7ffd` (changed)
  - `changelog.json` · 19,770 bytes · sha256 `2f8d57acce03e24913cc4b8f6d0ab92f5793d444bec839ea91a38d65b25550c8` (changed)
  - `roster-seed.json` · sha256 `9e63aecd9280931fccc37123ac0fb0f0bcea01c0d6280220f14721494554c77a` (unchanged, archived in `dashboard/releases/v6.1/`)
  - `build-data.json` · sha256 `6fd7eeda6ff9c542bad0a6123c3a601f8f4ac6f8224b751b2786a9eeabb6722c` (unchanged, archived in `dashboard/releases/v3.1/`)
- **Permission rules:** unchanged from v6.4.
- **Changes:**
  - Lane cards: opponent rows show damage · survival · DPS when logged (same as ours).
  - Week of Nov 16 backfill from Details screens (Daby, 2026-11-22): R1 and R2 opponent damage + survival for all
    players (new `oppfull` helper in make_expedition.py derives DPS); our R1 healing and exact damage; lane totals
    adjusted ≤0.01M to match. Observations: Happiness vs Holymoly R1 full stats; UkraineArchers vs Holymoly R2 full
    stats and full Middle/Right lineups; Holymoly R2 full stats.
  - Results confirmed from schedule screens: R1 AA 2–1 UA (won L, R), Happiness 3–0 Holymoly; R2 AA 2–1 Happiness
    (won L, R), UA 3–0 Holymoly.
- **Archive:** `dashboard/releases/v6.5/` (index.html, expedition-seed.json, changelog.json; sha256 verified) +
  roster-seed.json from `v6.1/`, build-data.json from `v3.1/`

### v6.4 — 2026-11-22
- **Type:** sub-version (minor adjustment + data)
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v6.3 files and rules exactly, platform version `1795358172-dc6e`; no
  `expedition/` override)
- **Headless test before publish:** results suite 10/10; expedition 21/21; lanes 14/14; image/notes 11/11;
  message 9/9 (now tested on an unplayed round); Help 14/14; full regression 66/67 (the one "fail" is the favicon and
  Google font being unreachable from the test sandbox).
- **Platform version:** `1795359716-9203`
- **Files:**
  - `index.html` · 282,045 bytes · sha256 `772d5b46700229daf039d2aad6346b6d11bbc22b7100deffc573d17379cea58d` (changed)
  - `expedition-seed.json` · 133,952 bytes · sha256 `25dcd32478011a5d488666891b8b8c0894cc82a70958628009b4d9d05c151a87` (changed)
  - `changelog.json` · 18,777 bytes · sha256 `ea000349e575d3e1928b2cb83679f10961cd3b8682e2996d30586b63beb0e81f` (changed)
  - `roster-seed.json` · sha256 `9e63aecd9280931fccc37123ac0fb0f0bcea01c0d6280220f14721494554c77a` (unchanged, archived in `dashboard/releases/v6.1/`)
  - `build-data.json` · sha256 `6fd7eeda6ff9c542bad0a6123c3a601f8f4ac6f8224b751b2786a9eeabb6722c` (unchanged, archived in `dashboard/releases/v3.1/`)
- **Permission rules:** unchanged from v6.3.
- **Changes:**
  - Played rounds: "Round results" card (Discord markdown built from the round data: score, each lane L/M/R with anchor
    + lane HP, result, damage both sides, fight length, alive count, every player's gear + DPS sorted) with Copy text
    and Copy as image. Replaces the message to the officers on played rounds; the pre-round message stays folded
    under it.
  - Happiness 2–1 UkraineArchers (R3) confirmed from the round schedule screen; final standings confirmed.
  - Terminus323 R3 power 9.24M (main profile, per Daby; deployment screen not captured).
- **Archive:** `dashboard/releases/v6.4/` (index.html, expedition-seed.json, changelog.json; sha256 verified) +
  roster-seed.json from `v6.1/`, build-data.json from `v3.1/`

### v6.3 — 2026-11-22
- **Type:** sub-version (data sync: R3 results)
- **Requested by:** Daby ("go ahead and sync it with the dashboard") · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v6.2 files and rules exactly, platform version `1795330442-e2c5`; no
  `expedition/` or `opponents/` overrides)
- **Headless test before publish:** expedition 21/21 (now runs against R3 with its result stripped, to keep testing an
  unplayed round); lanes 14/14; image/notes 11/11; message/landing 9/9; Help 14/14; full regression 66/67 (the one
  "fail" is the favicon and Google font being unreachable from the test sandbox). Lane damage totals and every
  opponent DPS cross-checked against damage ÷ survival.
- **Platform version:** `1795358172-dc6e`
- **Files:**
  - `expedition-seed.json` · 133,918 bytes · sha256 `133389f58769d45fe7afe41c372481514f8b34cd0b64d67e4d04515c069ca3aa` (changed)
  - `changelog.json` · 17,925 bytes · sha256 `d93226db1016b0c2b3562e45f947d3966bbca370dae9a5ac5c4b9edd062e2752` (changed)
  - `index.html` · sha256 `c813f9b01571464fa8448ec68cedd9554e0e445c3cabecb1fc171701d319a108` (unchanged, archived in `dashboard/releases/v6.2/`)
  - `roster-seed.json` · sha256 `9e63aecd9280931fccc37123ac0fb0f0bcea01c0d6280220f14721494554c77a` (unchanged, archived in `dashboard/releases/v6.1/`)
  - `build-data.json` · sha256 `6fd7eeda6ff9c542bad0a6123c3a601f8f4ac6f8224b751b2786a9eeabb6722c` (unchanged, archived in `dashboard/releases/v3.1/`)
- **Permission rules:** unchanged from v6.2.
- **Changes:**
  - R3 vs Holymoly: won 3–0 (all 24 alive; Left 9s, Middle 11s, Right 9s); both sides' per-player damage/survival (ours
    with healing); Holymoly lanes no longer marked predicted (same 24, same lanes, third time).
  - Observations: Happiness vs UkraineArchers R3, both sides (lanes + damage/survival/DPS). Happiness W 2–1 is
    **derived** from survivors at fight end (see `claude/archero2-expedition-2026-11-16-r3-results.md`).
  - Week of Nov 16 final; standings derived: ArchAcademy 9 pts / 7 flags, Happiness 6 / 6, UkraineArchers 3 / 5,
    Holymoly 0 / 0. Confirm against the final standings screen.
- **Archive:** `dashboard/releases/v6.3/` (expedition-seed.json, changelog.json; sha256 verified) + index.html from
  `v6.2/`, roster-seed.json from `v6.1/`, build-data.json from `v3.1/`

### v6.2 — 2026-11-22
- **Type:** sub-version (minor adjustments)
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v6.1 files and rules exactly, platform version `1795329354-8e34`; no
  `expedition/` override)
- **Headless test before publish:** lanes/sort suite 16/16 (desktop + phone); expedition 21/21; image/notes 11/11;
  message/landing 9/9; Help 14/14; full regression 66/67 (the one "fail" is the favicon and Google font being
  unreachable from the test sandbox).
- **Platform version:** `1795330442-e2c5`
- **Files:**
  - `index.html` · 278,514 bytes · sha256 `c813f9b01571464fa8448ec68cedd9554e0e445c3cabecb1fc171701d319a108` (changed)
  - `expedition-seed.json` · 119,909 bytes · sha256 `662382c2a3532b75eee85724b5e71506031367de2c7880aa583fea39e96c5698` (changed)
  - `changelog.json` · 17,256 bytes · sha256 `4a8d7d6f001879f6667f57616d9c6874f2006f91fc7060595ed6843b7e1fefda` (changed)
  - `roster-seed.json` · sha256 `9e63aecd9280931fccc37123ac0fb0f0bcea01c0d6280220f14721494554c77a` (unchanged, archived in `dashboard/releases/v6.1/`)
  - `build-data.json` · sha256 `6fd7eeda6ff9c542bad0a6123c3a601f8f4ac6f8224b751b2786a9eeabb6722c` (unchanged, archived in `dashboard/releases/v3.1/`)
- **Permission rules:** unchanged from v6.1.
- **Changes:**
  - Roster: sort chips with ✕ per sort; "Reset to power" whenever the sort isn't the default (Daby couldn't undo a
    single non-power sort before).
  - Rounds: status from the lock time (12:00 UTC on round day = 4:00 AM PT): "Preparing · locks …" before, "Locked"
    after, until results. R3 seed status `locked` → `planned` (lanes were set in game, not locked).
  - Rounds: our players show DPS avg (last 5 counted) or a gear estimate before a round is played; lanes are rows with
    ArchAcademy and the opponent side by side (stacked under 640px).
  - Terminus323's Oracle rounds added to `offSet` (via `SWITCHED` in make_expedition.py), so his average waits for
    Dragoon data (shows est. 60K/s). offSet wording: "a different gear set than they use now".
  - Help: "Editing permissions" section + heads-up under the quick start.
- **Archive:** `dashboard/releases/v6.2/` (index.html, expedition-seed.json, changelog.json; sha256 verified) +
  roster-seed.json from `v6.1/`, build-data.json from `v3.1/`

### v6.1 — 2026-11-22
- **Type:** sub-version (data update)
- **Requested by:** Daby (lineup change agreed in the weekly chat; "sync it now") · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v6 files and rules exactly, platform version `1795325595-8e58`;
  no `expedition/` override, no `roster/m-terminus323` doc)
- **Headless test before publish:** expedition 21/21; image/notes 11/11; message/landing 9/9; Help 14/14; full
  regression 65/66 (the one "fail" is the favicon and Google font being unreachable from the test sandbox).
- **Platform version:** `1795329354-8e34`
- **Files:**
  - `expedition-seed.json` · 119,729 bytes · sha256 `5b2ea748bd17a6f30a55cc0f539d31ccf3b11941e4b3d2001b0e33a93bd6f4c9` (changed)
  - `roster-seed.json` · 75,025 bytes · sha256 `9e63aecd9280931fccc37123ac0fb0f0bcea01c0d6280220f14721494554c77a` (changed)
  - `changelog.json` · 15,928 bytes · sha256 `861aa4040ee3431218b398d9d10995ff58f809ef4940c4513af8d8eb3bb1c33b` (changed)
  - `index.html` · sha256 `3f134362ac9dd9f357205464fbcb4e10f6599dd5beb3db11850d890a6ab9db48` (unchanged, archived in `dashboard/releases/v6/`)
  - `build-data.json` · sha256 `6fd7eeda6ff9c542bad0a6123c3a601f8f4ac6f8224b751b2786a9eeabb6722c` (unchanged, archived in `dashboard/releases/v3.1/`)
- **Permission rules:** unchanged from v6.
- **Changes:**
  - R3 vs Holymoly: Terminus323 replaces DrFuko in Middle (Heynow stays; DrFuko to subs). Terminus323's deployment
    power pending the new Middle screen.
  - R3 officer message: lanes ordered Left, Middle, Right (Daby); Terminus323 line, DrFuko in subs, tests #2/#3/#4
    updated, new test #8 (Oracle to Dragoon), long-fights DPS note. Source: weekly chat + 11-16 log (revised 11-22).
  - Roster: Terminus323 preset now Chaotic Dragoon, Phynx + Rolla + Otta, Mid / Balanced, status Complete (preset
    screen 11-22). Applied as a patch in `tools/make_seed.py`; every other member unchanged (verified: unpatched output
    matches v3.4's sha256).
- **Why it was published here:** the weekly chat couldn't update the dashboard (artifact tools there run with
  network access off and can only change artifacts made in that chat). Sync process: `dashboard/SYNC.md`.
- **Archive:** `dashboard/releases/v6.1/` (expedition-seed.json, roster-seed.json, changelog.json; sha256 verified)
  + index.html from `v6/`, build-data.json from `v3.1/`

### v6 — 2026-11-21
- **Type:** major version (new feature: Help tab)
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v5.1 files and rules exactly, platform version `1795323518-ed1a`)
- **Headless test before publish:** Help suite 14/14 (desktop + phone); message/landing suite 9/9; expedition suite
  21/21; full regression 65/66 (the one "fail" is the favicon and Google font being unreachable from the test sandbox).
- **Platform version:** `1795325595-8e58`
- **Files:**
  - `index.html` · 273,883 bytes · sha256 `3f134362ac9dd9f357205464fbcb4e10f6599dd5beb3db11850d890a6ab9db48` (changed)
  - `changelog.json` · 15,190 bytes · sha256 `63790742dbc454c0bd2b0b8200682dcca6c26452bd624e74ef15623c621f7efd` (changed)
  - `expedition-seed.json` · sha256 `a0eebd1727011bd7d7b625f2fb800bf7b3ea5e6796407e49c6be4d3a3f8796b3` (unchanged, archived in `dashboard/releases/v5.1/`)
  - `roster-seed.json` · sha256 `311bffc810ed67dfd3058ed4274dcbf69767837f6720ab0a30619c6ef232f5b7` (unchanged, archived in `dashboard/releases/v3.4/`)
  - `build-data.json` · sha256 `6fd7eeda6ff9c542bad0a6123c3a601f8f4ac6f8224b751b2786a9eeabb6722c` (unchanged, archived in `dashboard/releases/v3.1/`)
- **Permission rules:** unchanged from v5.1.
- **Changes:**
  - New Help tab (`#help`): Quick start (from the "ArchAcademy Dashboard: Quick Start" doc) with links that jump to
    tabs, plus the full guide (from "ArchAcademy Dashboard: Getting Started") in collapsible sections: tabs in detail,
    common tasks, for officers, key terms, FAQ.
  - First-visit hint on the Roster pointing to Help; dismissed per browser (localStorage `aa-help-seen`, wrapped in
    try/catch).
  - "Changes" tab renamed "Changelog" (the `#changes` link still works).
- **Archive:** `dashboard/releases/v6/` (index.html, changelog.json; sha256 verified) + expedition-seed.json from
  `v5.1/`, roster-seed.json from `v3.4/`, build-data.json from `v3.1/`

### v5.1 — 2026-11-21
- **Type:** sub-version (minor adjustments)
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v5 files and rules exactly, platform version `1795322092-2d2c`;
  `expedition/` and `notes/` collections empty, so the seed messages aren't overridden)
- **Headless test before publish:** message/landing suite 9/9; image/notes suite 11/11; expedition suite 21/21; full
  regression 65/66 (the one "fail" is the favicon and Google font being unreachable from the test sandbox).
- **Platform version:** `1795323518-ed1a`
- **Files:**
  - `index.html` · 261,321 bytes · sha256 `8ff1d91d7cb5567cb539b8cfc8f158c2a660857b5219d5055132b7744bf48cfa` (changed)
  - `expedition-seed.json` · 118,587 bytes · sha256 `a0eebd1727011bd7d7b625f2fb800bf7b3ea5e6796407e49c6be4d3a3f8796b3` (changed: officer messages)
  - `changelog.json` · 14,573 bytes · sha256 `daf96aaee5ac40647c940763be70d15621f9b94fee76dbb87ac63c9e865a9348` (changed)
  - `roster-seed.json` · sha256 `311bffc810ed67dfd3058ed4274dcbf69767837f6720ab0a30619c6ef232f5b7` (unchanged, archived in `dashboard/releases/v3.4/`)
  - `build-data.json` · sha256 `6fd7eeda6ff9c542bad0a6123c3a601f8f4ac6f8224b751b2786a9eeabb6722c` (unchanged, archived in `dashboard/releases/v3.1/`)
- **Permission rules:** unchanged from v5.
- **Changes:**
  - Message to the officers renders Discord markdown (bold, italics, bullets incl. nested and numbered, bold lane
    headers, emoji section headers with dividers) in the card and in its image. Long messages are clamped with
    "Show the full message". New "Copy text" button copies the raw Discord markdown.
  - Seed briefings for 11-16 R1-R3 replaced with the exact officer messages posted in Discord (R1 week plan, final R2
    plan with About Happiness, final R3 plan with the 7 tests), from `tools/briefs/` via make_expedition.py.
  - Lineup image no longer includes the message (it has its own image).
  - Default landing view is Roster (was Builds) when the link has no tab.
- **Archive:** `dashboard/releases/v5.1/` (index.html, expedition-seed.json, changelog.json; sha256 verified) +
  roster-seed.json from `v3.4/`, build-data.json from `v3.1/`

### v5 — 2026-11-21
- **Type:** major version (new features: officer messages + round notes, copy-as-image)
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v4 files and rules exactly, platform version `1795319546-d693`;
  `expedition/` and `notes/` collections empty, so seed briefings aren't overridden)
- **Headless test before publish:** image/notes suite 11/11; expedition suite 21/21; full regression 65/66 (the one
  "fail" is the favicon and Google font being unreachable from the test sandbox).
- **Platform version:** `1795322092-2d2c`
- **Files:**
  - `index.html` · 255,231 bytes · sha256 `6a8875f801d94aa3dcd36710f170c36362a281181c80865c039db4225578c3e6` (changed)
  - `expedition-seed.json` · 106,794 bytes · sha256 `e4d5040ee04bfc21298f555658e831018111b90c18e61ae341395d20cef9b8c0` (changed: round briefings)
  - `changelog.json` · 13,678 bytes · sha256 `17b1570c012603b91d7a160a4e94fc1f0101079c73a5c17506025b0799f6d587` (changed)
  - `roster-seed.json` · sha256 `311bffc810ed67dfd3058ed4274dcbf69767837f6720ab0a30619c6ef232f5b7` (unchanged, archived in `dashboard/releases/v3.4/`)
  - `build-data.json` · sha256 `6fd7eeda6ff9c542bad0a6123c3a601f8f4ac6f8224b751b2786a9eeabb6722c` (unchanged, archived in `dashboard/releases/v3.1/`)
- **Permission rules:** unchanged from v4 (new collection `notes/<week id>-r<n>` is covered by the root rule:
  everyone views, Editors write).
- **Changes:**
  - Rounds: "Message to the officers" card (latest `briefing` entry in `notes/`, else the seed's `round.briefing`).
    Seed briefings written for 11-16 R1-R3 by Daby (with Claude). Officers post new messages; older ones stay in notes.
  - Rounds: "Notes & reasoning" log per round (append-only). Claude can add notes from regular chats via db_write
    after Daby confirms the text; every post is logged in the activity log ("expedition").
  - Copy as image (canvas PNG; clipboard first, else preview + Download): lineup (both sides, anchors with lane HP%,
    gear color bars), round results, player history, Players table, Roster table.
  - Players: "Notable" column shows only major items (gear switch ≥2×, last round ≥+75%/≤−50%, personal best ≥25%,
    trend ≥+50%/≤−40%), max one per player; minor notes on the player page. Trend is sparkline only.
  - Rounds: "Group" → "Guilds", guild names link to Opponents (ArchAcademy → Roster), player names link to Players.
    Standings are plain text. Played rounds read-only (Round details stays, read-only); lineup editing only for
    unplayed rounds; results maintained by Claude from screenshots.
- **Archive:** `dashboard/releases/v5/` (index.html, expedition-seed.json, changelog.json; sha256 verified) +
  roster-seed.json from `v3.4/`, build-data.json from `v3.1/`

### v4 — 2026-11-21
- **Type:** major version (new feature: Expedition tab)
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v3.4 files and rules exactly, platform version `1795317038-6cd8`)
- **Headless test before publish:** expedition suite 17/17; full regression 65/66 (the one "fail" was the favicon
  and Google font being unreachable from the test sandbox). Seed check: all 141 derived per-player DPS values match
  the tracker sheet's DPS History.
- **Platform version:** `1795319546-d693`
- **Files:**
  - `index.html` · 236,865 bytes · sha256 `043b47af64c66a9e899678c69641e9b74676b3c0765eb71b9148cf12eff20669` (changed)
  - `expedition-seed.json` · 104,742 bytes · sha256 `339e9e800d2fd3b1bdef5157dc82bb11363953ce48f64b7b992e50dcf75b038e` (new)
  - `changelog.json` · 12,058 bytes · sha256 `9253a9f756a90a50d66161f577cb407a7335d8c55a34722c97d67fa3343e5d2a` (changed)
  - `roster-seed.json` · sha256 `311bffc810ed67dfd3058ed4274dcbf69767837f6720ab0a30619c6ef232f5b7` (unchanged, archived in `dashboard/releases/v3.4/`)
  - `build-data.json` · sha256 `6fd7eeda6ff9c542bad0a6123c3a601f8f4ac6f8224b751b2786a9eeabb6722c` (unchanged, archived in `dashboard/releases/v3.1/`)
- **Permission rules:** unchanged from v3.3 (new collections `expedition/<week id>` and `opponents/<id>` are covered
  by the root rule: everyone views, Editors write).
- **Changes:**
  - Expedition tab, seeded (`expedition-seed.json`) from the Nov 2 / 9 / 16 logs, post-mortems and scans: 9 rounds
    (both sides' lanes, lane results, durations, per-player damage/survival/healing), 8 opponents (scans, habits),
    10 opponent-vs-others observations, findings, mechanics.
  - Rounds: lane board with live lane math and a per-lane win estimate (DPS × effective HP pool); officer lineup
    editor (slot selects, copy previous round), round details (opponent, status, their lanes), results editor
    (manual + Details screenshot reading via `sample` images), saved to `expedition/<week>` and logged ("expedition").
  - Suggested lineups on request: spread vs stack-two-concede-one, expected flags, reasons; officers can apply.
  - Opponents: lane history, roster scans, habits; officers add/edit (`opponents/<id>`).
  - Players: per-player history, 5-match DPS, best, alive-at-end rate, lane-relative index, trend, notes.
  - Findings: findings, mechanics, estimate sanity check (14/16 past clear-cut lanes), and "Assumptions and limits".
  - Roster DPS Avg now computed from logged Expedition rounds (last 5 counted matches; raw average, can differ ~1K
    from the sheet); profiles link to the player's history.
- **Archive:** `dashboard/releases/v4/` (index.html, expedition-seed.json, changelog.json; sha256 verified) +
  roster-seed.json from `v3.4/`, build-data.json from `v3.1/`

### v3.4 — 2026-11-21
- **Type:** sub-version (minor adjustments)
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v3.3 files and rules exactly, platform version `1795316107-2563`)
- **Headless test before publish:** 65/66 checks passed (the one "fail" was the favicon and Google font
  being unreachable from the test sandbox)
- **Platform version:** `1795317038-6cd8`
- **Files:**
  - `index.html` · 168,973 bytes · sha256 `12fd85e145d5b296c0071b6bd03c2fbbc147295ffd4a4ff085cea3fd5d43f314` (changed)
  - `roster-seed.json` · 74,750 bytes · sha256 `311bffc810ed67dfd3058ed4274dcbf69767837f6720ab0a30619c6ef232f5b7` (changed)
  - `changelog.json` · 10,159 bytes · sha256 `280aeffaf9f6cfd04939d59576813ebab9abff44efe78a6438b337335a6f825b` (changed)
  - `build-data.json` · 25,592 bytes · sha256 `6fd7eeda6ff9c542bad0a6123c3a601f8f4ac6f8224b751b2786a9eeabb6722c` (unchanged, archived in `dashboard/releases/v3.1/`)
- **Permission rules:** unchanged from v3.3.
- **Changes:**
  - Roster multi-column sort: the newest header tap is the primary key, earlier taps (up to 4) break ties;
    subscript numbers on the arrows show the order; "Reset sort" returns to power only.
  - Gear filled from the weapon is treated as known (per Daby): no `gearAssumed` in the seed, any older
    marks ignored, no dashed chips. Accurate data to come from officers/imports before next week's Expedition.
  - Inventory: "Load example" and "Clear inventory" ask for confirmation (inline, not a browser pop-up).
- **Archive:** `dashboard/releases/v3.4/` (index.html, roster-seed.json, changelog.json; sha256 verified) +
  build-data.json from `dashboard/releases/v3.1/`

### v3.3 — 2026-11-21
- **Type:** sub-version (Expedition preset sync fix, runes column, full-set gear assumption)
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v3.2 files and rules exactly, platform version `1795314715-14bf`).
  Roster collection had one officer doc: `roster/m-daybee` (Daby's link, saved under v3.2).
- **Headless test before publish:** 62/63 checks passed (the one "fail" was the favicon and Google font
  being unreachable from the test sandbox)
- **Platform versions:** `1795316099-1725` (rules: added `presets` read:view write:admin and
  `presets/{self}` read:view write:interact) → `1795316107-2563` (files published)
- **Files:**
  - `index.html` · 166,771 bytes · sha256 `17e670c82cbe3ecb0a3d27553fbaa8fd29bf931dc8690021688e4faa3f707f56` (changed)
  - `roster-seed.json` · 79,006 bytes · sha256 `79c5bcdb91632af1cbd55a06688bc253c96f4998c851e470af3f61c21df6da70` (changed)
  - `changelog.json` · 9,467 bytes · sha256 `32125af9fcebe065530f88ac730ec8b1a1bcc749afd6fbca12e8b4195289ea06` (changed)
  - `build-data.json` · 25,592 bytes · sha256 `6fd7eeda6ff9c542bad0a6123c3a601f8f4ac6f8224b751b2786a9eeabb6722c` (unchanged, archived in `dashboard/releases/v3.1/`)
- **Permission rules (db):** root read:view write:admin · `data/users/{self}` write:interact ·
  `audit` read:view write:self · `audit/{self}` read:view write:admin · **new** `presets` read:view
  write:admin · **new** `presets/{self}` read:view write:interact. `sample` images, `user` profile.
- **Changes:**
  - Fixed (reported by Daby): saving the Builds-tab Expedition preset didn't update the linked roster
    profile. Two-way sync now, newest wins by time (`presetUpdatedAt` on roster docs; build `updatedAt`).
    Officers push to `roster/<id>` (logged "updated own preset"); members publish to `presets/<their id>`
    (one doc each, shown when newer than the roster's copy and only from the officer-linked account if any;
    the Activity log lists each player's latest update). Roster → Builds pull updates the Expedition build
    and copies the pieces' stars/qualities into the Inventory (assumed gear never overwrites a real entry);
    never overwrites unsaved Builds-tab edits.
  - Players can edit their own preset on the Roster tab ("Edit my preset"; own gear chips tappable).
  - Runes column (filled slots out of 13, list on hover). Rune editing stays in the profile editors (inline
    rune editing judged too dense: 13 slots × name + quality).
  - Gear: complete-set assumption (per Daby). Unknown set/quality on any slot = the weapon's, marked
    `gearAssumed` and drawn dashed until confirmed. Applied in the seed and at display time, so older saved
    entries (e.g. `roster/m-daybee`) get it too. Inline/officer edits and imports clear the mark per slot.
  - Roster table tightened to fit desktop width (smaller type, "Last updated" as MM-DD with full date on hover).
- **Archive:** `dashboard/releases/v3.3/` (index.html, roster-seed.json, changelog.json; sha256 verified) +
  build-data.json from `dashboard/releases/v3.1/`

### v3.2 — 2026-11-21
- **Type:** sub-version (Roster adjustments + scrolling bug fix)
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v3.1 files and rules exactly, platform version `1795313516-3ad4`);
  roster collection empty
- **Headless test before publish:** 52/53 checks passed (the one "fail" was the favicon and Google font
  being unreachable from the test sandbox)
- **Platform version:** `1795314715-14bf`
- **Files:**
  - `index.html` · 154,235 bytes · sha256 `75bf281b527472e04f4c4851b7260f7604dad2dfe834e4d0d93411afa4067f97` (changed)
  - `roster-seed.json` · 72,298 bytes · sha256 `511b999764dc8ab30d9493bc5930c7e083b924a67a8ad390d8087df11ceb582e` (changed)
  - `changelog.json` · 8,322 bytes · sha256 `718c3a5fdf55e8c643c056f52386ea770d23b8a4b3ba08eb460ba9ce5aeae82f` (changed)
  - `build-data.json` · 25,592 bytes · sha256 `6fd7eeda6ff9c542bad0a6123c3a601f8f4ac6f8224b751b2786a9eeabb6722c` (unchanged, archived in `dashboard/releases/v3.1/`)
- **Permission rules:** unchanged from v3.
- **Changes:**
  - Fixed (reported by Daby as "Gaga94 missing"): v3.1's roster scrolled inside its own 75vh box, so
    low-power rows (Gaga94 at ~row 38) were hidden unless you scrolled inside the table. Data was never
    lost. Now the page scrolls; the column headings are translated to sit under the pinned top bar
    (works with the table's horizontal scroll on phones). Slimmer top bar on phones.
  - Gear by slot: six chips per row (slot icon, set letter on set color, short quality; tooltip has full text),
    with a key under the table.
  - Officers: tap a gear chip to change that slot's set and quality inline (either may be "unknown"); saved
    to `roster/<id>` and logged ("edited roster: <ign>: <slot> <old> → <new>").
  - ⚓ on the top 5 anchors (highest calculated Lane HP among active members).
  - Mystling stars: "blue" on old captures = teal (per Daby). Newly filled: Tuup ★8, daybee ★6, Zeuzo ★6,
    KevinShock ★6, Tw3aKZ ★10. Still blank: taz96 ("2 blue", incomplete), DrShabz ("2 red / 3 yellow",
    non-adjacent), DrFuko (no mystling name).
- **Archive:** `dashboard/releases/v3.2/` (index.html, roster-seed.json, changelog.json; sha256 verified) +
  build-data.json from `dashboard/releases/v3.1/`

### v3.1 — 2026-11-21
- **Type:** sub-version (Roster and Training Ground adjustments)
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v3 files and rules exactly, platform version `1795311563-d292`);
  roster collection empty (no officer edits masking the seed changes)
- **Headless test before publish:** 46/47 checks passed (the one "fail" was the favicon and Google font
  being unreachable from the test sandbox)
- **Platform version:** `1795313516-3ad4`
- **Files:**
  - `index.html` · 146,869 bytes · sha256 `a3290f12b7f38678432cd3feb1734037b01038c5a50839b20102bb4a9f1444be` (changed)
  - `roster-seed.json` · 72,322 bytes · sha256 `75b1c252ee9a91fd1a13a9efdc86e78bf1243207bc12e42a1f485ad2664e810e` (changed)
  - `build-data.json` · 25,592 bytes · sha256 `6fd7eeda6ff9c542bad0a6123c3a601f8f4ac6f8224b751b2786a9eeabb6722c` (changed)
  - `changelog.json` · 7,411 bytes · sha256 `1006b7c3498639f15530d3f9c7e7863d8342cd514a0ed14bb5bb734b46f8158f` (changed)
- **Permission rules:** unchanged from v3 (db rules as v2; `sample` images; `user` profile).
- **Changes:**
  - Title and tabs stay pinned at the top while scrolling. Roster table scrolls in its own box with
    pinned headings (two lines max, sort arrow never wraps) and a pinned Player column on phones.
  - Mystlings seeded from guild nicknames (reaper=Death Mage, jester=The Fool, snake=Queen Medusa,
    goblin witch=Witch, dragon=Nian Beast, owl=Snowy Owl). Star colors (per Daby): yellow, teal, red,
    purple/pink/blue fade, dark red, 5 stars each. Stars only where the capture was complete and in
    adjacent colors (Hago26 ★18; MuffinKnight, Hansi218, MsPoppycorn ★15; TylerG, Bazal, Legitkit ★0).
    Captures mentioning "blue" left blank (ambiguous). build-data adds `mystlingStarColors`.
  - Gaga94 preset corrected: Godforge ★5 Oracle weapon, Mythic Dragoon armor, Chaotic Oracle ring,
    Mythic+3 Dragoon helmet, Mythic+2 Griffin amulet, Chaotic Dragoon boots.
  - Training Ground: "Someone else's build" → "Custom build" with a name field; saves as a named build.
  - Preset import: one card per screenshot, each REQUIRES a roster player name (no owner guessing; the
    old guessing code was removed). Same name = one preset read together (shared color, "Same as
    previous"). Up to 8 screenshots / several players per batch; Apply or Apply all. Import section
    moved to the bottom of the Roster tab.
  - Linking: any member can link their account to one roster profile (members' links stored privately as
    `linkedMemberId`; officers' links also shared on the roster doc). Linking fills the Inventory and an
    empty Expedition preset from the profile without overwriting entries; unknown stars stored as `null`
    (shown ★?). One profile per account (page-enforced).
- **Archive:** `dashboard/releases/v3.1/` (all four files; sha256 verified)

### v3 — 2026-11-21
- **Type:** major version (new feature: Roster)
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v2.3 files and rules exactly, platform version `1795310454-f7af`)
- **Headless test before publish:** 31/32 checks passed (the one "fail" was the favicon and Google
  font being unreachable from the test sandbox). Found and fixed a live v2.3 bug: Training Ground
  kept a stale copy of the Main build after it was edited on the Builds tab.
- **Platform versions:** `1795311556-4be5` (capability change: `sample` now `{images: true}` for
  screenshot import) → `1795311563-d292` (files published)
- **Files:**
  - `index.html` · 135,088 bytes · sha256 `0ccd568fb9fa15a31afe19d50e9e6dbe96db2ef114963aafd778d61b57a2da4b` (changed)
  - `roster-seed.json` · 70,718 bytes · sha256 `e12a6dd54cc60dc46888ea9dc5cc080ab0877ac1d41d850d6702229f14d5d543` (new)
  - `changelog.json` · 5,506 bytes · sha256 `7efaf82c26a2f10450ce1c46c2f23b7684d5d90d98cb1ec49e6df29dff46b370` (changed)
  - `build-data.json` · 25,324 bytes · sha256 `06e5930ab0124a93493427cf85d711c59932bff70e9ef993f525fd64368cdde9` (unchanged, archived in `dashboard/releases/v2.3/`)
- **Permission rules (db):** unchanged from v2 (roster docs live at `roster/<id>`, covered by the root
  rule: everyone views, Editors write). **Changed:** `sample` declares images. `user` scope profile unchanged.
- **Changes:**
  - New Roster tab, seeded from `claude/archero2-expedition-log-2026-11-16.md` (snapshot 11-19, R3
    deployment powers 11-21) and the tracker sheet (ranks 11-06, DPS History). 44 members: Failwyn and
    Lodt excluded, Lepimi inactive. Gear = weapon set, all six slots Chaotic for "C" players (other
    sets unknown). Resonances only where trusted (blank for Heynow, Yullong). Runes and mystlings blank;
    mystling nickname + star colors kept as text (`mystlingSeen`).
  - Columns: Player, Rank, Power, Character, Gear, Mythic / Leg Artifacts, ATK bonus, Lane HP (if anchor),
    DPS Avg (K/s), Last updated, Preset. Sortable, searchable, status filter.
  - Profiles: preset, gear, runes, mystling, DPS history, notes. ATK bonus (0.25%/Mythic ★ + 0.025%/Leg ★),
    Lane HP (18%/Mythic ★ + 1.8%/Leg ★) and DPS Avg are calculated, never stored, read-only for everyone.
  - Officers: edit profiles, add members, mark inactive/left, link own Claude account to an IGN
    ("This is me"). Each save logged to the activity log (`edited roster`, `added member`,
    `linked account`, `imported preset`).
  - Preset screenshot import (officers, uses their Claude usage): Claude reads 1–3 screenshots, values
    validated against the game data (unknown names dropped; runes only if clearly readable); owner guessed
    by character/resonance/gear/power similarity; officer confirms and sees old vs new before applying.
  - Training Ground: player field suggests roster names; fixed stale Main build (see above).
  - Build editors: entering someone else's build allows a gear quality without a set.
  - Example-account banner only shows on Inventory, Builds and Training Ground.
- **Archive:** `dashboard/releases/v3/` (index.html, roster-seed.json, changelog.json; sha256 verified) +
  build-data.json from `dashboard/releases/v2.3/`

### v2.3 — 2026-11-21
- **Type:** sub-version (minor adjustments)
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v2.2 files and rules exactly, platform version `1795309070-3159`)
- **Platform version:** `1795310454-f7af`
- **Files:**
  - `index.html` · 97,891 bytes · sha256 `33b914b2de38886d3058e8bbdce7cc88475cc7d6a27dc0d48b129784f448cb98` (changed)
  - `build-data.json` · 25,324 bytes · sha256 `06e5930ab0124a93493427cf85d711c59932bff70e9ef993f525fd64368cdde9` (changed)
  - `changelog.json` · 4,174 bytes · sha256 `c4b26ba404c6fbd50d56a7373c2e3cdfb56140a130bee55082aea8ad28d5e4cc` (changed)
- **Permission rules:** unchanged from v2.
- **Changes:**
  - Runes renamed to in-game names: Fairy Multishot → **Sprite Multishot**, Fairy Combo →
    **Sprite Link** (build-data `runeRenames`; Elemental DPS template updated). Saved accounts and
    builds with the old names migrate on load.
  - Build editors (Builds tab and Training Ground): a rune or character picked in one slot is
    removed from the other slots' lists; clearing a slot returns it.
- **Known bug at release (fixed in v3):** Training Ground showed a stale Main build after edits on the Builds tab.
- **Archive:** `dashboard/releases/v2.3/` (all three files; sha256 verified)

### v2.2 — 2026-11-21
- **Type:** sub-version (Builds and Training Ground fixes; Roster deferred to v3)
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v2.1 files and rules exactly, platform version `1795303959-c825`)
- **Platform version:** `1795309070-3159`
- **Files:**
  - `index.html` · 96,472 bytes · sha256 `e01736405e03f2570cf07d549bd92d36b76dea4a227c0819297be6adc2cd66f5` (changed)
  - `build-data.json` · 25,067 bytes · sha256 `00e75f481bd177281dcd2d58a6c48f720e6bf176ecd8578a2eefe9506fc38fca` (changed)
  - `changelog.json` · 3,699 bytes · sha256 `7cc487a2625b2d4db04753578b9767428a5f4104534ae987f3280570c58f5d78` (changed)
- **Permission rules:** unchanged from v2 (no new storage paths; saved accounts still live at
  `data/users/<id>/builds-account`, now schema v3).
- **Changes:**
  - New Inventory tab, separate from Builds: in-game name, characters, gear, runes (with etched
    slots), mystlings with ★0–25 stars and read-only skill level (Lv up at ★4/9/14/19/24).
  - Builds tab: labeled builds. "Main build" and "Expedition preset" always exist; custom named
    builds can be created, renamed, deleted. Editor offers only inventory items; stars and
    qualities follow the inventory (read-only). One equipped mystling per build. Range/Movement
    behavior. Live check: warnings, synergies, notes, tips.
  - Suggestions now on request only (collapsed "Want a suggestion?" + button). Partial matches
    name the missing piece. A suggestion can be saved as a custom build. Ask Claude explainer kept.
  - Training Ground: player defaults to the IGN; tested build pre-fills from a saved build (Main
    by default) including runes with quality, mystling stars, character stars; "Save to my builds"
    writes it back; "Someone else's build" option. Suggested/current choice removed. Tests now
    store the full build (`build`, `buildName`, test doc v2); older entries still display.
  - build-data.json: added mystling star/skill-level data, `equippedMystlings: 1`, behavior options.
  - Saved v2.1 accounts migrate automatically (mystlings come in at ★0).
- **Known quirk:** the build check's synergy/tip filtering follows the PvP/PvE toggle in the
  suggestion box (defaults to PvP).
- **Archive:** `dashboard/releases/v2.2/` (all three files; sha256 verified)

### v2.1 — 2026-11-21 (published as "r2.1")
- **Type:** sub-version (bug fix)
- **Requested by:** Daby · **Published by:** Claude
- **Pre-publish audit:** clean (live matched v2 files and rules exactly)
- **Platform version:** `1795303959-c825`
- **Files:**
  - `index.html` · 73,927 bytes · sha256 `39f5d5be48a46cee892d315038cfde1309731e30b2ddd31a9e5d4dd1e356158e` (changed)
  - `changelog.json` · 2,551 bytes · sha256 `258150f46e34232f5166900bd576f254fb3ecb6a6290bc8fba670f8c9b4a4d5c` (changed)
  - `build-data.json` · 24,512 bytes · sha256 `e33661676711b5e89257d748a0536eae6993a9c609abd7f2c4b559ff773444ba` (unchanged, archived in `dashboard/releases/v2/`)
- **Permission rules:** unchanged from v2.
- **Changes:**
  - Fixed: all tabs' content showed at once as one long page and tapping tabs did nothing
    (desktop and mobile). Cause: layout classes (`.stack`, `display:grid`) overrode the `hidden`
    attribute. Added a global `[hidden] { display: none !important; }`.
  - Fixed: Training Ground "Their current build" fields were always visible (same cause).
  - Tabs (and the release badge, and "Test this build in Training Ground") now switch views
    directly on tap instead of relying only on the URL hash, and scroll back to the tab bar.
- **Archive:** `dashboard/releases/v2.1/` (index.html, changelog.json; sha256 verified) +
  build-data.json from `dashboard/releases/v2/`

### v2 — 2026-11-21 (published as "r2")
- **Type:** major version
- **Requested by:** Daby · **Published by:** Claude
- **Platform versions:** `1795302794-8729` (permission rules updated) → `1795302803-c15e` (files published)
- **Files:**
  - `index.html` · 73,238 bytes · sha256 `bdbab192bf9765309de59e0591f23d24621ba8b37d27fd4a469e85063baa6ff2`
  - `build-data.json` · 24,512 bytes · sha256 `e33661676711b5e89257d748a0536eae6993a9c609abd7f2c4b559ff773444ba`
  - `changelog.json` · 1,878 bytes · sha256 `c9812471be5fceb243379920360923b783981d92fdd447f6888b6138d1083d0c`
- **Permission rules (db):** root read:view write:admin · `data/users/{self}` write:interact ·
  `audit` read:view write:self · `audit/{self}` read:view write:admin. Also declares `user`
  (scope profile) and `sample` (no images).
- **Changes:**
  - Builds: all three abilities count equally; deployed slot goes to a ★6+ character (or the
    highest-star one). "Deploy" picker replaced by "Build around".
  - Builds: full gear quality ladder (Epic to +3, Legendary to +3, Mythic to +4, Chaotic,
    Godforge ★1–10).
  - Builds: per-rune quality (Common → Mythic, Twinborn). Affects score, substitutes, upgrade tips.
  - Builds: Griffin + Circle requires Thor anywhere in the lineup; Dragoon + Element + Meteor
    requires Cleo and Otta (inferred, unconfirmed).
  - New Training Ground tab: standard 3 × 1-minute Dummy test, movement tips, shared leaderboard
    (`tg-results`), private tracker (`data/users/<id>/tg/tests`).
  - New Changes tab: release notes + activity log (`audit/<id>`, one doc per officer).
  - Fix: PvP/PvE switch crashed when the data file failed to load.
- **Known bug at release (fixed in v2.1):** tabs didn't hide/switch.
- **Archive:** `dashboard/releases/v2/` (all three files verified against sha256; index.html and
  changelog.json rebuilt from v2.1 by reversing v2.1's three edits during the rename, and
  matched the original fingerprints exactly)

### v1 — 2026-11-21 (published as "r1")
- **Type:** major version (first)
- **Requested by:** Daby · **Published by:** Claude
- **Platform versions:** `1795293417-4d35` (files) → `1795293421-c5e7` (capabilities declared)
- **Files:**
  - `index.html` · 47,395 bytes · sha256 `1627793a23cc4fe04d2c93b8b181c1fac9a9e623950a7ce27489c63c35922329`
  - `build-data.json` · 22,706 bytes · sha256 `99ca392124501c5dc1c0576287b1fb73430e2bdae74132913f476a54e3ea7b5b`
- **Permission rules (db):** root read:view write:admin · `data/users/{self}` write:interact.
  Also declares `user` (scope profile) and `sample`.
- **Changes:** first release. Builds tab (account entry, one best PvP/PvE build with reasoning,
  upgrade list, optional Ask Claude explainer), private saved account.
- **Archive:** `dashboard/releases/v1/` (sha256 verified)
