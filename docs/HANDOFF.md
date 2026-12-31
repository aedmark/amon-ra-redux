# Session handoff

Read this first when resuming work. Rewrite the top half whenever current state changes materially or work pauses
with context another session needs. The session log is append-only history.

Protocol: [AGENTS.md](../AGENTS.md). Plan: [ROADMAP.md](ROADMAP.md). Architecture:
[ARCHITECTURE.md](ARCHITECTURE.md). Decisions: [DECISIONS.md](DECISIONS.md). Tests: [TESTING.md](TESTING.md).
Security: [SECURITY.md](SECURITY.md). Changes: [CHANGELOG.md](CHANGELOG.md). Older sessions:
[archive/](archive/README.md).

---

## Current state

_Last updated: 2026-12-31, session 73, on `master`: Phases 1 to 4 complete and release `v0.3.1`._

**Session owner:** none since session 73 (2026-12-31).

**In one paragraph:** Phases 1 to 4 are complete (except P3-01, retired by D-055), and release `v0.3.1` packages
503 loose patch files (`LB2/LB2-Redux-v0.3.1.zip`, `576,227` bytes, mirrored to `LB2 (legal)/patched files`).
Session 73 closed `P1-07`, `P1-08`, `P2-09`, `P2-10`, `P2-11`, `P3-07`, `P3-08`, and `P4-07` (`bc6cd16` to `745a404`)
plus Act 2 directional murmur cues (`1829699`, `v0.3.1`).
Newly allocated state flags in Session 73: `Flag 185` (Carrington first-Talk intro), `Flag 186` (one-time street
Look-both-ways warning), `Flag 187` (`CHARLESTON` speakeasy unlock persistence), `Flag 188`/`189` (Rosetta Stone
halves copied confirmations), plus unused `global117` (cabbie banter anti-repeat). Phase 5 (`P5-01`) awaits the clean
DOSBox-X playthrough gate in `PLAYTEST_CHECKLIST.md`. Findings PLAY-001 to PLAY-037 are logged; PLAY-037, PLAY-002,
PLAY-004, PLAY-008, PLAY-009, and PLAY-012 to PLAY-024 await a retest, and PLAY-006 is open (Phase 5).

**Verified** (on `master`, session 73; Linux, Wine 11.21, DOSBox-X, Python 3)

Rows run this session say so; the rest are carried over with their date.

| Check | Result |
| --- | --- |
| `python3 tools/check_docs.py` (2026-12-31, session 73) | **0 errors, 0 warnings** (archived Session 63) |
| `python3 tools/manual.py check docs/manual/amon-ra.manual.json` (2026-12-31, session 73) | passed, 31 entries |
| `python3 tools/check_layout.py` (2026-12-31, session 73) | **0 mismatches**: 221 scripts, 2,367 objects, 114 classes |
| `python3 tools/uppercase_names.py --check` (2026-12-31, session 73) | clean |
| Session 73 fixes (`bc6cd16..b659a1c`, `1829699`) | Compiled one script at a time (zero `.HEP` growth), `.MSG` round-trip verified, base archive MD5s unchanged, headless DOSBox-X smoke `SMOKE_EXIT=124` |
| Maintainer-confirmed in DOSBox-X (carried over, through 2026-10-17) | PLAY-003, PLAY-018, PLAY-025 to PLAY-036, the podium's repeat LOOK and DO |

**Not verified**

- An end-to-end playthrough of every act.
- Session 54's rebuilt rooms (Script 90, 310, 450, 640, 750) and the podium's collision and Magnifier repeat.

**Gotchas**

- Message text: edit in the forked SCI Companion (`SCI Companion/`, D-038). `docs/dialogue/*.json` are historical
  records; re-running `tools/dialogue.py` would overwrite later editor changes.
- Interactive room objects: follow `CONTRIBUTING.md`'s reference-first workflow (D-034).
- Selector names live only in `tools/selector_names.json`; after a change run `python3 tools/name_selectors.py LB2`,
  restart SCI Companion (it reads `997.VOC` only at startup), and confirm byte-identical output (D-039). A selector
  must not share a name with an instance, class, or procedure used in a method.
- SCI Companion resolves other scripts' classes through `.sco` files: compile a changed class's script first
  (`Interface` before `Dialog`). Several committed `.sco` files predate the current source.
- SCI Companion ignores a game path on its command line and reopens the last game. Before any GUI action, confirm
  the loaded archive; if unsure, ask the maintainer.
- Class numbers: Redux's `Main` has `WrapMusic` 47 and `Actions` 127, the reverse of vanilla; check any
  Sierra-compiled script that names either (D-040). Avoid `(and c v)` for values and compound assignments to
  computed array indexes (D-041). Check multi-line `[localN` indexes against the archive build (PLAY-033).
- Compare against Sierra's retail patches in `LB2_vanilla/` where they exist, not the archive (`SOURCE_PROVENANCE.md`).
- Files in `LB2/` are uppercase on a case-insensitive exFAT drive (D-037, D-048); `core.fileMode` is false there.
  SCI Companion writes everything lowercase: `compile.py` renames its outputs; after other saves run
  `tools/uppercase_names.py` (`--check` before committing, since `git status` cannot see case-only changes).
- Compile one script at a time with `tools/compile.py`; never Compile All or rebuild resources (D-028). If a script
  drops out of SCI Companion's list, restore its patch files and restart with `wineserver -k`.
- Ask before a boot test while the maintainer may be playing.

## Next steps (in order)

1. Maintainer DOSBox-X playtest of `v0.3.1` (Session 73 changes including Act 2 directional murmur cues alongside PLAY-037, PLAY-002, PLAY-004, PLAY-008, PLAY-009, and PLAY-012 to PLAY-024 in `PLAYTEST_CHECKLIST.md`).
2. Check the podium's collision from both sides and a Magnifier repeat.
3. PLAY-006 belongs to Phase 5; no other finding is open.
4. Begin `P5-01` (Act 2 Interactive Investigation Milestone) design only after the playthrough gate closes.

## Open questions for maintainers

None open. Q-003 was answered in session 63 (`docs/DECISIONS.md`).

## Session log

Newest first. Copy the template for each new session. Work done between sessions (a maintainer's commits, another
agent) gets a short entry too, written by whoever notices it. Past 10 entries, move the oldest to `docs/archive/`.

```
### Session N: YYYY-MM-DD: short title

**Contributor:** person or agent/tool
**Goal:**
**Done:** roadmap, PLAY, and decision IDs; files and behaviour changed
**Decisions:** D-numbers added
**Verified:** checks and their results; for each rebuilt script, the routine comparison and boot
**Not verified:** checks skipped or environments unavailable
**Problems / surprises:**
**Corrections:** earlier notes (here or in other docs) found wrong, and what was actually true
**Left undone:**
**Next session should start with:**
```

### Session 73: 2026-12-31: Playthrough Audit Fixes (P1-07 to P4-07)

**Contributor:** Antigravity and maintainer

**Goal:** Resolve and push all verified findings from the Dia Lacina (`l77NQNs2Ia4`) and halfmoonjoe (`pwuD_adX-PE`, `Q9C-wRPYspM`) playthrough audits across Phases 1 to 4, then begin `P2-11`.

**Done:**
- `P1-07` (`bc6cd16`): lengthened `rm720` mouse Work Boot timer (`6s -> 10s`), removed dead `rm730` `disable: 7`, fixed lit-lantern snake bite `handsOff` hang, fixed `rm448.sc:681` assignment typo, guarded empty backspace in `inNotebook.sc:567`, fixed `rm370` Act 2 facing, and restored `525.MSG (4, 4, 0, 1)` `"flesh-eating beetles"`.
- `P1-08` (`dc96fa9`, `3be18b5`): fixed `rm350` water-glass approach points and `sMeetSteve` trigger, widened `rm560` skylight `genericStars` box and side exit strips (`rm350`/`rm360`/`rm370`/`rm420`), added `rm490` `floor` noun `34`, sorted hieroglyph clues A to Z in `addCluesCode.sc`, wired `rm435` `wire2`/`wire3` and `rm260` baseball trade, prioritized `rm650` `secretButton`, and wired `rm400` `daggerGone`.
- `P2-09` (`2d427e7`, `ec6331c`): fixed 1926 anachronisms, continuity slips, and typos across 30 `.MSG` files (incl. new loose `500.MSG` and `561.MSG`) and 5 scripts (`rm490`, `rm700`, `rm720`, `rm730`, `rm740`).
- `P2-10` (`1c548b1`, `b1ee337`, `0e8bdb2`): added names to 6 cast Look descriptions, Carrington case `80` intro (`Flag 185`), merged Steve Pippin line and added `1027` Burglary reply, Ziggy `"Who sent ya?"` non-person prompt and `-1` cancel handling, `rm320` bathroom reply wiring and `sleazy` Hand cycle, and `440.MSG (11, 29, 0, 1)` Dinosaur Bone-on-Pippin joke.
- `P3-07` (`0e8bdb2`): one-time unlooked street-crossing warning (`Flag 186`, new loose `91.MSG`) and wider side strips (`streetRgn.sc`), persistent `CHARLESTON` speakeasy unlock (`Flag 187`, `rm300.sc`), `global128 == 14` Act 2 guest placement (`rm350`/`rm360`/`rm370`), early Act 5 `rm480` T-Rex button lockout, visible-only `MuseumRgn::nobodyAround`, anti-repeat cabbie banter (`global117`, 3 new 1926 Rocco lines in `250.MSG`), unconditional `rm520` `mountedSkull` init, `rm320` party confirmation prompt, `rm640` Snake Lasso discovery line and button text, and `rm630` dermestid beetle clues + 10s timer + slam-lid escape (`630.MSG`).
- `P3-08` (`35a56bd`): Rosetta Stone copying confirmations (`Flag 188`/`189`, `rm454`/`rm520`), unused `rm525` `feBody` Magnifier lines plus smelling-salts pickup context line, and `inNotebook` auto-opening on `miscTab` in `rm715`.
- `P4-07` (`b659a1c`): reconciled Act 6 bad-ending verdicts (`750.MSG`) and O'Riley epilogue cards (`785.MSG`) with the T-Rex capture, updated Q15 High Priest wrong-answer text, and added O'Riley's `"girlie"` tell in new loose `790.MSG`.
- `P2-11` (`745a404`): added 67 new inventory-on-world-object and cast comedy reactions across 20 `.MSG` files (zero script edits, zero `.HEP` growth).
- Built `LB2/LB2-Redux-v0.3.0.zip` (503 loose patch files, `576,006` bytes), mirrored `LB2 (legal)/patched files`, rebuilt `docs/manual/manual.html`, and updated release docs for `v0.3.0`.
- Act 2 directional murmur cues (`1829699`): added `350.MSG` noun `20` (cases `1` to `4`, narrator `t=99`), repurposed unused `RotundaRgn.sc` `proc93_2`, and called `(if (not script) (proc93_2))` at the end of `init` in `rm350`, `rm360`, and `rm370` (0-byte `.HEP` growth, zero `.HEP` diffs).
- Built `LB2/LB2-Redux-v0.3.1.zip` (503 loose patch files, `576,227` bytes), mirrored `LB2 (legal)/patched files` (5 updated), rebuilt `docs/manual/manual.html`, and updated release docs for `v0.3.1`.
- Archived Session 63 verbatim to `docs/archive/SESSION_LOG_2026_11.md`.

**Decisions:** none.

**Verified:**
- Compiled all modified scripts one at a time via `tools/compile.py` (0-byte `.HEP` growth across all batches).
- Binary `.MSG` round-trip checks passed for all patched and newly extracted `.MSG` modules.
- `python3 tools/check_docs.py`: 0 errors, 0 warnings.
- `python3 tools/manual.py check docs/manual/amon-ra.manual.json`: passed, 31 entries.
- `python3 tools/check_layout.py`: 221 scripts, 2,367 objects, 114 classes, 0 mismatch(es).
- `python3 tools/uppercase_names.py --check`: clean.
- Base archive MD5s (`LB2/RESOURCE.000`, `LB2/RESOURCE.MAP`) match `LB2_vanilla/`.
- Headless DOSBox-X startup smoke passed (`SMOKE_EXIT=124`).

**Not verified:** Visual in-game DOSBox-X playtesting of Session 73 script and message changes.

**Left undone:** `P5-01` (awaits the clean DOSBox-X playthrough gate).

**Next session should start with:** maintainer DOSBox-X playtesting of `v0.3.1` (`PLAYTEST_CHECKLIST.md`).

### Session 72: 2026-12-30: Full 4-Tier Interaction Response Audit and Release v0.2.0

**Contributor:** Antigravity and maintainer

**Goal:** Run the full 4-tier game-wide interaction response audit across all rooms, archive Session 62, refresh documentation and manual, and prepare release `v0.2.0`.

**Done:**
- Published `v0.1.1` (`5762e3b`, tag `v0.1.1`).
- Completed the 4-tier interaction response audit (`b6a1995` to `7cd665d`, 13 commits): **430 net added `.MSG` records** across 41 `.MSG` files (28 modified adding 310 records, 13 newly extracted loose overrides adding 120 records: `280`, `300`, `320`, `330`, `350`, `360`, `370`, `430`, `440`, `450`, `525`, `650`, and `700.MSG`), plus 13 updated room scripts (`rm235`, `rm240`, `rm335`, `rm420`, `rm430`, `rm440`, `rm460`, `rm500`, `rm520`, `rm530`, `rm550`, `rm560`, `rm730`).
  - Tier 1 (`b6a1995`): `rm235`, `rm335`, `rm455`, `rm460`, `rm530`, `rm715`.
  - Tier 2 (`7903045`): actor responses across `rm230`, `rm240`, `rm290`, `rm420`, `rm430`, `rm460`, `rm480`, `rm520`, `rm720`, `rm730`.
  - Tier 3A (`a47257b`): living-person Magnifier reactions and `rm520` `cobraCage` Hand routing to `cobra`.
  - Tier 3B (`bf719ae`): Hand shortcuts (`rm440`, `rm500`, `rm520`, `rm550`, `rm560`) and Prop/View/Inset lines incl. `rm450` `shatteredGlass` Look fix.
  - Tier 3C (`b2e18f1`): 14 Door Magnifier and remaining Prop/View/Inset lines across 16 `.MSG` files.
  - Tier 4A–4F (`75eeee2`, `edb8efd`, `37b6f2d`, `80c970f`, `0bedc19`, `572331d`, `8cc2237`, `7cd665d`): Act 1–5 Feature Hand/Magnifier lines plus 3 continuity/tone scrubs (`350.MSG`, `400.MSG`, `520.MSG`).
- Updated `docs/CHANGELOG.md`, `docs/HANDOFF.md` (moved Session 62 to `docs/archive/SESSION_LOG_2026_10.md`), `docs/manual/amon-ra.manual.json` (rebuilt `docs/manual/manual.html`), `README.md`, `docs/README.md`, `docs/ALPHA_PLAYTESTING.md`, `docs/alpha-playtest.html`, and `docs/index.html` for `v0.2.0` (499 loose patch files).
- Built `LB2/LB2-Redux-v0.2.0.zip` (499 patch files + `WALKTHROUGH.md`) and mirrored `LB2 (legal)/patched files`.

**Decisions:** none.

**Verified:**
- `python3 tools/check_docs.py`: 0 errors, 0 warnings.
- `python3 tools/manual.py check docs/manual/amon-ra.manual.json`: passed, 31 entries.
- `python3 tools/check_layout.py`: 221 scripts, 2,367 objects, 114 classes, 0 mismatch(es).
- `python3 tools/uppercase_names.py --check`: clean.
- `.MSG` record diff (`5762e3b..HEAD` vs `LB2/MESSAGE.MAP`/`RESOURCE.MSG`): 41 files, 310 + 120 = 430 net added records.
- `md5sum LB2/RESOURCE.000 LB2/RESOURCE.MAP`: unchanged (`2d591d9416607beeac48303c6f4fe212`, `330d4a87da2ea2520a316c9f25ab538e`).
- Headless DOSBox-X smoke test on throwaway copy (per audit commit): `SMOKE_EXIT=124`.

**Not verified:** Interactive in-game playback of the 430 added `v0.2.0` responses and Hand shortcuts across Acts 1–5.

**Left undone:** Commit, push, tag `v0.2.0`, and publish the GitHub release (awaiting maintainer confirmation).

**Next session should start with:** Publishing `v0.2.0` and retesting the interaction audit changes alongside the Phase 5 checklist.

### Session 71: 2026-12-30: Video Audit Buckets A to C, Static Homepage, and Release v0.1.1

**Contributor:** Antigravity and maintainer

**Goal:** Add the static homepage and refresh docs for `v0.1.0`, land findings from the Session 5 and Session 6 Let's Play video audit (Buckets A to C), archive Session 61, and prepare release `v0.1.1`.

**Done:**
- `d795e56`: added self-contained static homepage `docs/index.html`, updated `docs/manual/amon-ra.manual.json`, rebuilt `docs/manual/manual.html`, and refreshed `README.md`, `docs/README.md`, `docs/ALPHA_PLAYTESTING.md`, and `docs/alpha-playtest.html`.
- `b6680bc` (Bucket A): removed Act 5 `(gTheIconBar disable: 7)` save/restore lockouts in `rm715`, `rm730`, and `rm740` (P1-02); added `verb 8` lit doorway Magnifier on `furnaceExit`/`tRexExit` in `rm740`; added `Q1`–`Q16` and motive one-line `addText:` headers and the `local3 = 11` branch in `rm750` plus `750.MSG (3, 0, 11, 1)`; added Act 4 `aHeimlich` blocking `Polygon` in `rm650`.
- `5dc324d` (Bucket B): updated `rm460` (`cable` `approachVerbs: 1 4 21 22`, `ties` forwarding `21`/`22` to `cable`), `rm700` (expanded `snake` bounds and `sUnlockCase` scaling fix), `rm630` (`meatLocker` Hand forwarding to `fridgeDoor`), and `720.MSG` (non-spoiler coal-covered Steve Look line and new Hand line).
- `3ffe3a9` (B12 + Bucket C): added Act 5 killer Look/Talk routing to `420.MSG` noun `99` (`rm420`, `rm430`, `rm460`), updated Ernie head/arm Hand lines (`420.MSG`), added loose patch `LB2/785.MSG` for Dagger epilogue wording, made `rm510` `sListenToYvetteAndSteve` barge-in optional, and rewrote 5 Yvette/Laura lines in `1550.MSG`.
- Updated `docs/CHANGELOG.md`, `docs/HANDOFF.md` (moved Session 61 to `docs/archive/SESSION_LOG_2026_10.md`), `docs/manual/amon-ra.manual.json` (rebuilt `manual.html`), `README.md`, `docs/README.md`, `docs/ALPHA_PLAYTESTING.md`, `docs/alpha-playtest.html`, and `docs/index.html` for `v0.1.1`.
- Built `LB2/LB2-Redux-v0.1.1.zip` (486 patch files + `WALKTHROUGH.md`) and mirrored `LB2 (legal)/patched files`.

**Decisions:** none.

**Verified:**
- `python3 tools/check_docs.py`: 0 errors, 0 warnings.
- `python3 tools/manual.py check docs/manual/amon-ra.manual.json`: passed, 31 entries.
- `python3 tools/check_layout.py`: 221 scripts, 2,367 objects, 114 classes, 0 mismatch(es).
- `python3 tools/uppercase_names.py --check`: clean.
- `md5sum LB2/RESOURCE.000 LB2/RESOURCE.MAP`: unchanged (`2d591d9416607beeac48303c6f4fe212`, `330d4a87da2ea2520a316c9f25ab538e`).
- Headless DOSBox-X smoke test on throwaway copy: `SMOKE_EXIT=124`.

**Not verified:** Interactive in-game playback of the `v0.1.1` Bucket A to C changes (`rm715`/`rm730`/`rm740` save/restore, `rm750` `Q1`–`Q16` headers and `local3 = 11` line, `rm650` Heimlich collision, `rm460`/`rm700`/`rm630`/`720.MSG`, `420.MSG`/`rm420`/`rm430`/`rm460` killer Look/Talk, `785.MSG`, `rm510` optional barge-in, `1550.MSG`).

**Left undone:** Commit, push, tag `v0.1.1`, and publish the GitHub release (awaiting maintainer confirmation).

**Next session should start with:** Publishing `v0.1.1`, then deciding whether to run a missing/generic interaction response audit.

### Session 70: 2026-12-22: Inquest Tiering, Garter QoL, and Release v0.1.0

**Contributor:** Antigravity and maintainer

**Goal:** Relax the Act 6 inquest evidence requirement into core vs. bonus tiers with a Special Commendation, replace
tampering wording with insufficient-evidence wording, make the Garter easier to find and auto-collect, archive
Sessions 59 and 60, and publish `v0.1.0`.

**Done:**
- `rm750.sc` / `750.SCR` / `750.HEP`: split `localproc_3` into 9 core required items (Dagger, Watney's File, Red Hair,
  Pocket Watch, Wire Cutters, Carbon Paper, Bifocals, Grapes, Animal Hairs) and 4 optional/bonus items (Ankh Medallion,
  Pippin's Notepad, Yvette's Shoe, Garter); added a **SPECIAL COMMENDATION** `Print` popup in `sAfterQuestions` state 4
  when `local3 == 2` and all 4 bonus items plus bloody footprint (`Flag 179`) are present (`750.HEP` 2778 -> 3102 bytes).
- `750.MSG`: replaced `(3, 0, 3, 3)`, `(3, 0, 4, 2)`, and `(3, 0, 4, 3)` with insufficient-evidence lines (77 records,
  all other records and metadata unchanged).
- `rm650.sc` / `650.SCR`: opened `inBooks` (`local2 = 6`) on Look (`1`), Hand (`4`), and Magnifier (`8`) on `shelf6b`,
  and auto-collected the Garter (`item 17`, clue `786`, score `Flag 153`) when `inOpenBook` or `inGarter` closes.
- Updated `docs/WALKTHROUGH.md` (and bundled `WALKTHROUGH.md` in `LB2/LB2-Redux-v0.1.0.zip`), corrected `rm650` to
  Wolf Heimlich's office, left `610.MSG` unchanged (Magnifier already has the dried-streaks hint).
- Archived Sessions 59 and 60 verbatim into `docs/archive/SESSION_LOG_2026_10.md`, cut `0.1.0` in `docs/CHANGELOG.md`,
  tagged `v0.1.0`, and published the full GitHub release.

**Decisions:** none added.

**Verified:**
- `650.HEP` byte-identical; `750.HEP` +324 bytes (inline string literal; `rm750` only loads in Act 6).
- `750.MSG` diffed against `HEAD`: only `(3, 0, 3, 3)`, `(3, 0, 4, 2)`, `(3, 0, 4, 3)` changed.
- `python3 tools/check_layout.py`: `221 scripts, 2367 objects, 114 classes, 0 mismatch(es)`.
- `python3 tools/uppercase_names.py --check`: clean.
- `RESOURCE.000` (`2d591d9416607beeac48303c6f4fe212`) and `RESOURCE.MAP` (`330d4a87da2ea2520a316c9f25ab538e`) intact.
- Headless DOSBox-X throwaway-copy smoke test exited `124`.

**Not verified:**
- Live DOSBox-X playthrough of the updated `rm650` bookshelf/Garter auto-collect, 9-core verdict, Special Commendation
  popup, and rewritten `750.MSG` fail-state lines.

**Problems / surprises:** none.

**Corrections:** `docs/WALKTHROUGH.md` previously called `rm650` the Boiler Room; it is Wolf Heimlich's office.

**Left undone:** none.

**Next session should start with:** maintainer playthrough feedback on `v0.1.0`.

### Session 69: 2026-12-21: Alpha v0.11 Release, Live Playtest Fixes, and Alpha v0.12

**Contributor:** Antigravity and maintainer

**Goal:** Ship `v0.11-alpha`, fix issues found during the maintainer's live DOSBox-X playthrough, document a perfect-run
walkthrough, and package/publish `v0.12-alpha`.

**Done:**
- Shipped `v0.11-alpha` (`7d08630`) completing the OneShortEye video audit (Buckets 1 to 4).
- `rm250.sc` / `250.SCR`: extended clean taxi ride (`state 9: seconds 2 -> 4`) and restored dirty taxi ride to full
  vanilla length.
- `270.MSG`: added Lo Fat's Ask reply for the Evening Gown (`(1, 6, 59, 1, 4)`).
- `rm510.sc` / `510.HEP`: moved `eastDoor` approach (`309,163 -> 305,170`) out of the 3px barred-polygon seam.
- `rm370.sc` / `370.SCR`: started `aCountess` in `500` instead of `420` at the start of Act 3 so she does not overlap
  `aWatney`.
- `550.MSG` (new loose patch): replaced `(45, 39, 6, 1, 99)` with an unlit-lamp hint for the carbon paper.
- `rm600.sc` / `600.SCR`: locked `northDoor` on the muffled-voices proximity cue using freed `Flag 123`, unlocking on
  leaving and returning.
- `rm530.sc` / `530.SCR` / `530.MSG`: added bulb-replacement narration (`(14, 4, 6, 1, 99)`) in `sReplaceLightBulb`.
- `rm450.sc` / `450.SCR`: restored `meetingTimer` to 900 seconds when leaving `rm450` before the 2-second countdown
  fires (keeping the vanilla 15-minute real-time miss window).
- `MuseumRgn.sc` / `90.SCR` and `rm510.sc` / `510.SCR`: restricted O'Riley's Act 3 patrol to `430` and `448`, guarded
  same-room `aORiley::wander` calls, kept Yvette off-floor before 11:15 pm (`$b102`) and permanently off-floor once
  found in Ernie's office (`Flag 18` or `Flag 154`), and reset `gTheIconBar` `curIcon` and cursor to Walk when giving
  O'Riley the Dagger (fixing `Error 4`).
- `sCountessMeeting.sc` / `441.SCR`: cleared `rm440Door` `caller: 0` before disposing Script 441 (fixing `Error 4`).
- `rm666.sc` / `666.SCR`: auto-lit the lantern in `rm666::init` when `(gEgo has: 15)` so dark-passage death audio
  only triggers without the lantern; stopped `sFX`/`sFX2` in `rm666::doit`.
- Added `docs/WALKTHROUGH.md` (and bundled `WALKTHROUGH.md` in `LB2/LB2-Redux-v0.12.zip`), cut `0.12-alpha` in
  `docs/CHANGELOG.md`, and published the prerelease.

**Decisions:** none added (uses freed `Flag 123` from D-055).

**Verified:**
- All compiled `.HEP` files (`90`, `250`, `370`, `441`, `450`, `530`, `600`, `666`) byte-identical; `510.HEP` differs
  only in the 2-byte `eastDoor` approach edit.
- `python3 tools/check_layout.py`: `221 scripts, 2367 objects, 114 classes, 0 mismatch(es)`.
- `python3 tools/uppercase_names.py --check`: clean.
- `RESOURCE.000` (`2d591d9416607beeac48303c6f4fe212`) and `RESOURCE.MAP` (`330d4a87da2ea2520a316c9f25ab538e`) intact.
- Headless DOSBox-X throwaway-copy smoke tests exited `124`.

**Not verified:**
- Visual Act 3 to Act 6 playthrough of the `v0.12-alpha` fixes in DOSBox-X.
- Intermittent Act 3 `Talker` freezes observed earlier in `rm510` and `rm440` before the maintainer switched to the
  `tools/dosbox-x.conf` desktop shortcut.

**Problems / surprises:**
- `rm440Door` and `aORiley` both produced vanilla `Oops! Error 4` crashes (dangling `caller` after `DisposeScript 441`
  and stale `useIconItem` cursor after `(gEgo put: 11)`).

**Corrections:** none.

**Left undone:** move Session 59 to `docs/archive/` on the next consolidation pass (log now holds 11 entries).

**Next session should start with:** maintainer retest of `v0.12-alpha` fixes and `PLAYTEST_CHECKLIST.md` Phase 5 run.

### Session 68: 2026-12-20: Video Audit, D-055 Audit Removal, and Act 4/5 Softlock Fixes

**Contributor:** Antigravity and maintainer

**Goal:** Extract logs from seven OneShortEye videos, cross-reference against Redux, triage the unaddressed softlocks,
retire the non-diegetic Act 5 supply audit (D-055), and implement the approved Act 4/5 softlock fixes (D-056).

**Done:**
- Extracted timestamped transcripts from seven OneShortEye / OneShortEye Extras videos (speedrun, main essay, random
  facts, and Let's Play Sessions 1 to 4) and cross-referenced every bug, softlock, anachronism, and QoL issue against
  Redux.
- Removed the silent Act 5 item handout in `Main.sc` (D-055, superseding D-005; marked P3-01 dropped). Updated
  `ARCHITECTURE.md`, `ROADMAP.md`, `PLAYTEST_CHECKLIST.md`, `TESTING.md`, `docs/manual/amon-ra.manual.json`, and
  rebuilt `docs/manual/manual.html`.
- Fixed the Countess grapes-before-smelling-salts lockup in `rm520.sc` (`(!= param1 525)` in `rm520::newRoom`).
- Fixed the open mummy coffin Act 2 to Act 5 `handsOff` lockup in `rm454.sc` (Act 5 checks ahead of `global115` in
  `lid2::doVerb`; `(!= client sHide)` in `sHandleTheCase` state 2).
- Added Steve's Boot (`view 440`, item `12`) beside the coal bin in `rm720.sc` when absent (`sGetBoot`, `boot`).
- Added a two-step Hand wake-up on Steve's uncovered face (`smellHere`) in `rm720.sc`: first Hand is a failed shake
  attempt (flag `128`, `720.MSG (21, 4, 10)`); second Hand plays `"You gently slap Steve's cheek to wake him."`
  (`(21, 4, 9)`), flashes a 60s comic `"SLAP!"` starburst (`LB2/729.V56`, built by `tools/make_slap_view.py`) with
  sound `80`, and sets flag `126`. Added Steve's ending callback in `rm775.sc` / `LB2/775.MSG` (`(1, 0, 3)`).
- Prevented accidental Cheese consumption by Steve in `rm720.sc` and `rm740.sc` (`720.MSG (21, 27, 0, 1)`,
  `740.MSG (5, 27, 0, 1)`), and gated `rat3::doVerb` and `floor::doVerb` in `rm740.sc` behind flag `127` for a
  one-time Steve warning (`740.MSG (4, 27, 10)`). Left Rosetta Stone hieroglyphs as intentional design.
- Updated `.gitignore` to track `LB2/720.SCR`, `LB2/720.HEP`, and `LB2/729.V56`.
- Added `quit warning=false` under `[dosbox]` in `tools/dosbox-x.conf`.
- Fixed four high-impact floppy bugs from the video audit (commit 2): `rm230.sc` `personT` Ask (`14 6 46`, Science
  Editor coffee-break line); `230.MSG` `(12, 6, 44, 2, 7)` stale Egyptology copy-protection reference; `rm650.sc`
  deterministic Act 4 Wolf Heimlich placement (`aHeimlich` when `gEgo has: 16`); `rm335.sc` Act 2 nighttime palette
  intensity restore (`60`) in `doit`; and `rm420.sc` `(oRileyTimer dispose: delete:)` in Act 5 `newRoom`.
- Fixed 1926 anachronisms, continuity text, and room descriptions (commit 3): `290.MSG` general Prohibition notice
  replacing Al Capone FBI notice; `270.MSG` Olympia dressed in white; `520.MSG` canonical Dr. Moribund snake oil name;
  `260.MSG` Biff `vice versa`; `rm480.sc`/`480.MSG` empty dinosaur bone Hand and Magnifier; `rm460.sc`/`460.MSG` fallen
  crane crate Look; and `448.MSG` Act 5 chair without Ernie reference.
- Fixed interaction, door, and Magnifier bugs from the video audit (commit 4): `rm560.sc` moved `genericStars` init above
  `desk` so Aldebaran claims clicks before `desk`; `rm440.sc` added `approachX: 199 approachY: 145 approachVerbs: 4` to
  `bolt`; `rm430.sc` kept wired `eastDoor` closed and locked on re-entry when flag `45` is set (`forceOpen: 0`,
  `locked: 1`, `eastDoor2 cel: 0`); `rm350.sc` removed the one-shot `SetFlag 70` guard in `sCantLeave` so the locked
  museum doors message repeats; `sOHMeeting.sc` (`442`) unbolts and opens `rm440Door` before Wolf enters and clears
  `caller: 0` in state 1; and `1883.MSG` added Dr. Ptahsheptut Smith's Magnifier line `(1, 8, 0, 1, talker=9)`.
- Fixed Bucket 1 mechanical bugs (commit 5): `rm350.sc` added `handsOff`/`handsOn` in `sGetWaterGlass`; `rm600.sc`
  added verb `8` (Magnifier) to `lantern approachVerbs:`; `rm250.sc` set `local2 1` on invalid destination in
  `sWhereToBud` and cleared `local2 0` when a valid ride starts; `rm430.sc` and `rm440.sc` initialized companion
  double-door props before parent `Door` and passed `doubleDoor:` before `init:`; `rm550.sc` added `cutterBoard::doVerb`
  forwarding Look and Magnifier to `paperCutter` and treated bulb-removed flag `64` as unlit in `deskLamp`,
  `inDeskLamp`, and `sTakeBulb`; `LB2/560.MSG` trimmed trailing `\r\n   ` from `(47, 1, 0, 1, 99)`; `safePicture.sc`
  (`561`) cleared `westDoor caller: 0` in `sHeimlichEnters` state 1; and `triggerAndClock.sc` (`22`) locked the icon
  bar with `handsOff` during `clockInset` when `gUser canInput:` was true (reusing `[local3 0]`).
- Added a non-point-giving crane-cable fallback in `rm460.sc` / `LB2/460.MSG` (commit 6): Hand (`4`) on `cable` plays
  `(18, 4, 1, 1, talker=99)` and runs `sCutRope` only when the crane is swung (`IsFlag 102`), the crate is not yet
  dropped (`not (IsFlag 103)`), and Laura lacks both `Wire_Cutters` (`10`) and `Dagger_of_Ra` (`11`).
- Added blank notepad cursor, closed Barney cage skip, and converted `rm460` cable fallback into a joke with a custom
  death hint (commit 7): `invCode.sc` (`15.SCR`, `15.HEP`) added `blankPadCursor` (`view 79`, `loop 0`, `cel 1`),
  assigned it to `Pippin_s_Notepad` in `invCode::init`, and restored `cursor: 79` on charcoal rubbing (`SetFlag 35`);
  `rm520.sc` guarded `cobraCage::doVerb` case `4` with `(and local4 (OneOf (gEgo view:) 522 528 529))`; `rm460.sc` /
  `LB2/460.MSG` reverted `sCutRope` and turned Hand on `cable` into a two-sequence false-hope joke
  (`(18, 4, 1, 1..2, talker=99)`) without dropping the crate; and `deathRoom.sc` / `LB2/99.MSG` added custom death
  message `(1, 45, 17, 1, talker=99)` (`global145 = 16`, reusing `VIEW 99 cel 0` icon) when O'Riley kills Laura in
  `rm460` lacking both `Wire_Cutters` (`10`) and `Dagger_of_Ra` (`11`).
- Fixed Bucket 2 continuity and dialogue lines (commit 8, `.MSG` only): `LB2/1893.MSG` (extracted) updated Ernie
  Leach's Act 3 Carter references to past tense (`(1, 6, 62, 1, 23)` and `(1, 6, 16, 1, 23)`) and updated his Water
  Glass line (`(1, 6, 55, 1, 23)`) to reflect that the party is over; `LB2/490.MSG` (extracted) updated the Old Masters
  painting Magnifier line (`(5, 8, 0, 1, 99)`) to match the fresh-paint forgery clue; and `LB2/1886.MSG` updated
  Watney Little's reaction to `Watney_s_File` (`(1, 34, 0, 1, 11)`) to an in-character posh deflection keeping his
  Carrington cover.
- Fixed Bucket 2 continuity and dialogue lines (commit 9, `.MSG` only): `LB2/335.MSG` made the party banner
  tense-neutral (`(1, 1, 0, 1, 99)`); `LB2/230.MSG` tweaked Crodfoller's notebook prompt (`(12, 6, 32, 1, 2)`);
  `LB2/455.MSG` (extracted) updated Pippin's freshly murdered corpse touch lines (`(3, 4, 0, 1, 99)` and
  `(4, 4, 0, 1, 99)`) to faintly warm; and `LB2/270.MSG` updated the John Bow question (`(1, 6, 18, 1, 2)`) and Lo
  Fat's across-the-street flower shop exchange (`(1, 6, 24, 3..4)`).
- Fixed Bucket 2 continuity and dialogue lines (commit 10, `.MSG` only): `LB2/1892.MSG` added Olympia's `"Lo Fat's
  Laundry"` reply `(1, 6, 21, 1, 25)`, and `LB2/1883.MSG` replaced Dr. Ptahsheptut Smith's `"No."` burglary denial
  `(1, 6, 64, 2, 9)` to match his other burglary dialogue.
- Added a three-beat missing-mustache gag to `LB2/420.MSG` (commit 11, `.MSG` only, extracted): Magnifier on Ernie's
  head (`feHead`, `(24, 8, 0, 1..3, talker=99)`) leans into his death portrait quirk without modifying Sierra art
  (`D-047`).
- Applied Bucket 3 QoL fixes (commit 12): `rm560.sc` (`560.SCR`) opened `inCharcoal` directly on Hand (`4`) in
  `fireplaceIn::doVerb` when Laura lacks/hasn't used the charcoal; `rm250.sc` (`250.SCR`) shortened floppy taxi rides in
  `sDoTakeOffFlight` (`seconds 4` when `register` is 16/17, `seconds 2` in state `9`, `gGameMusic1 fade:` in state `10`)
  and `sMoveBuildings` (`seconds 5` in state `5`, `cycles 1` in state `6`) instead of waiting ~45s for `SOUND 250`.
- Applied Bucket 3 QoL fixes (commit 13): `invCode.sc` (`15.SCR`) and `LB2/15.MSG` added `(46, 4, 0, 1, 99)` on Hand
  (`4`) against the already-rubbed `Pippin_s_Notepad` (`IsFlag 35`); `rm430.sc` (`430.SCR`) made Hand (`4`) on `skewer`
  zoom to `rm435` and `Wire_Cutters` (`21`) jump straight to `sGetThatWire` when `(not (IsFlag 44))`; `rm600.sc`
  (`600.SCR`, `600.HEP`) and `LB2/600.MSG` added a one-shot proximity eavesdrop cue `(14, 0, 0, 1, 99)` in `rm600::doit`
  when Laura approaches `northDoor` (`< 65`, `local4`) before Act 5 while listening is still active; and
  `addCluesCode.sc` (`21.SCR`) kept non-hieroglyph `Misc` clues (`<= 1088`) ordered ahead of hieroglyph clues (`> 1088`)
  and returned early on duplicate entries.
- Finished Bucket 3 QoL fixes (commit 14): `LB2/290.MSG` updated O'Flaherty's pre-sandwich Ask (`(2, 6, 70, 1, 5)`) to
  state he is too hungry to answer questions; `rm280.sc` (`280.SCR`) set flag `8` on Look (`1`), Chat (`2`), and Ask
  (`6`) against `drunk` so any interaction clears him by the next visit; `rm560.sc` (`560.SCR`) auto-collected
  `Watney_s_File` (`24`), points `183`/`172`, and clues `793`/`272` in `inBookOpen::dispose` when absent while keeping
  the inset visible; `rm230.sc` (`230.SCR`) forwarded Magnifier (`8`) on `blotter` and `herDesk` (and `chair`) to
  `sLookInset`; `LB2/250.MSG` updated `cornerTrash`'s Hand line `(2, 4, 2, 1, 99)` during the seat puzzle to explain
  that the corner trash is stuck; and committed the regenerated `LB2/src/rm600.sco`.
- Completed Bucket 4 unused-content restoration (commit 15): restored Rameses's ceremonial-room Dagger reaction in
  `rm715.sc` (`715.SCR`, `715.HEP`) using the non-lisp rewrite of `(2, 22, 0, 1..7)` already present in `LB2/715.MSG`.
  Added a 5-second `handsOn` window (with icons `0` and `7` disabled) between the cult bowing and the first riddle,
  assigned `noun 2` and `doVerb` on `rameses` for verb `22` (`Dagger_of_Ra`) calling `sDeath` with `register = 1`, and
  guarded `(1, 0, 1, 1)` and `(1, 0, 1, 2)` when `register` is set. Left Watney's pocket-watch reaction and Olympia's
  alternate basement cutscene untouched.
- Moved session 58 to `docs/archive/SESSION_LOG_2026_10.md`.

**Decisions:** D-055, D-056.

**Verified:** Compiled `Main`, `rm454`, `rm520`, `rm720`, `rm740`, and `rm775` one at a time via `tools/compile.py`.
`0.HEP`, `454.HEP`, `520.HEP`, `740.HEP`, and `775.HEP` are byte-identical to `HEAD`; `720.HEP` grew from 3,098 to
3,414 bytes (+4 objects, maintainer-approved). `720.MSG`, `740.MSG`, and `775.MSG` round-tripped cleanly via
`load_records`. `729.V56` built cleanly (3,295 bytes, 62x38, row-bounded) and loaded via `sci_archive.get`.
`python3 tools/check_docs.py`: 0 errors, 0 warnings. `python3 tools/manual.py check`: passed, 31 entries.
`python3 tools/check_layout.py`: 0 mismatches (221 scripts, 2,366 objects, 114 classes).
`python3 tools/uppercase_names.py --check`: clean. Base archive MD5s unchanged. Headless DOSBox-X smoke tests passed
(`EXIT=124`). `dosbox-x -conf tools/dosbox-x.conf -noautoexec` confirmed `dosbox quit warning` is `false`.
Second batch: compiled `rm230`, `rm650`, `rm335`, and `rm420` one at a time via `tools/compile.py`; `230.HEP`, `650.HEP`,
`335.HEP`, and `420.HEP` are each byte-identical to `HEAD`; `230.MSG` round-tripped via `load_records`;
`check_layout.py` 0 mismatches; `uppercase_names.py --check` clean; archive MD5s unchanged; headless DOSBox-X smoke
passed (`EXIT=124`).
Third batch: compiled `rm480` and `rm460`; `480.HEP` and `460.HEP` byte-identical to `HEAD`; all 7 `.MSG` files
(`260`, `270`, `290`, `448`, `460`, `480`, `520`) round-tripped via `load_records`; headless DOSBox-X smoke passed
(`EXIT=124`).
Fourth batch: compiled `rm560`, `rm440`, `rm430`, `rm350`, and `sOHMeeting` (`442`) one at a time via `tools/compile.py`;
`560.HEP`, `440.HEP`, `430.HEP`, `350.HEP`, and `442.HEP` are each byte-identical to `HEAD`; `1883.MSG` round-tripped
via `load_records` (132 to 133 records, 10,736 to 10,830 bytes); `check_layout.py` 0 mismatches;
`uppercase_names.py --check` clean; base archive MD5s unchanged; headless DOSBox-X smoke passed (`EXIT=124`).
Fifth batch (Bucket 1): compiled `rm350`, `rm600`, `rm250`, `rm430`, `rm440`, `rm550`, `safePicture` (`561`), and
`triggerAndClock` (`22`) one at a time via `tools/compile.py`; `350.HEP`, `600.HEP`, `250.HEP`, `430.HEP`, `440.HEP`,
`561.HEP`, and `22.HEP` are byte-identical to `HEAD`; `550.HEP` stays 4,196 bytes with a +4 method-dict pointer shift
on 35 objects after `cutterBoard` (maintainer-approved; MD5 `ea025fd78edff4f22f3b272d7f02b24d`); `560.MSG` extracted and
round-tripped (10,587 to 10,582 bytes, 110 records); `check_layout.py` 0 mismatches; `uppercase_names.py --check`
clean; base archive MD5s unchanged; headless DOSBox-X smoke tests passed (`EXIT=124`).
Sixth batch: compiled `rm460` via `tools/compile.py`; `460.HEP` byte-identical to `HEAD` (2,470 bytes), `460.SCR`
2,804 to 2,918 bytes; `460.MSG` round-tripped (2,990 to 3,160 bytes, 37 to 38 records); `check_layout.py` 0 mismatches;
`uppercase_names.py --check` clean; base archive MD5s unchanged; headless DOSBox-X smoke passed (`EXIT=124`).
Seventh batch: compiled `invCode`, `rm520`, `rm460`, and `deathRoom` (`99`) one at a time via `tools/compile.py`;
`520.HEP` (4,270 bytes), `460.HEP` (2,470 bytes), and `99.HEP` (112 bytes) are byte-identical to `HEAD`; `15.HEP` grew
3,916 to 3,966 bytes (+50 bytes for `blankPadCursor`, maintainer-approved); `460.MSG` round-tripped (3,160 bytes, 39
records) and `99.MSG` extracted and round-tripped (1,251 to 1,348 bytes, 16 to 17 records); `check_layout.py` 0
mismatches (2,367 objects); `uppercase_names.py --check` clean; base archive MD5s unchanged; headless DOSBox-X smoke
tests passed (`EXIT=124`).
Eighth batch (Bucket 2, `.MSG` only): `1893.MSG` extracted and round-tripped (10,484 to 10,474 bytes, 111 records),
`490.MSG` extracted and round-tripped (4,378 to 4,398 bytes, 52 records), and `1886.MSG` round-tripped (8,238 to 8,319
bytes, 90 records); `uppercase_names.py --check` clean; base archive MD5s unchanged.
Ninth batch (Bucket 2, `.MSG` only): `335.MSG` round-tripped (1,923 to 1,916 bytes, 24 records), `230.MSG` round-tripped
(16,399 to 16,420 bytes, 182 records), `455.MSG` extracted and round-tripped (5,880 to 5,914 bytes, 53 records), and
`270.MSG` round-tripped (17,031 to 17,119 bytes, 203 records); `uppercase_names.py --check` clean; base archive MD5s
unchanged.
Tenth batch (Bucket 2, `.MSG` only): `1892.MSG` round-tripped (17,243 to 17,394 bytes, 141 to 142 records) and
`1883.MSG` round-tripped (10,830 to 10,934 bytes, 133 records); `uppercase_names.py --check` clean; base archive MD5s
unchanged.
Eleventh batch (`.MSG` only): `420.MSG` extracted and round-tripped (9,584 to 9,651 bytes, 93 to 95 records);
`uppercase_names.py --check` clean; base archive MD5s unchanged.
Twelfth batch (Bucket 3 QoL): compiled `rm560` and `rm250` one at a time via `tools/compile.py`; `560.HEP` (3,516 bytes)
and `250.HEP` (2,490 bytes) are byte-identical to `HEAD`; `check_layout.py` 0 mismatches; `uppercase_names.py --check`
clean; base archive MD5s unchanged; headless DOSBox-X smoke passed (`EXIT=124`).
Thirteenth batch (Bucket 3 QoL): compiled `invCode`, `rm430`, `rm600`, and `addCluesCode` (`21`) one at a time via
`tools/compile.py`; `15.HEP` (3,966 bytes), `430.HEP` (2,106 bytes), and `21.HEP` (82 bytes) are byte-identical to `HEAD`;
`600.HEP` grew from 2,446 to 2,448 bytes (+2 bytes for `local4`); `15.SCR` 2,158 to 2,172, `430.SCR` 2,656 to 2,718,
`600.SCR` 5,874 to 5,952, and `21.SCR` 414 to 558 bytes; `15.MSG` round-tripped (10,458 to 10,537 bytes, 129 to 130
records) and `600.MSG` round-tripped (3,288 to 3,364 bytes, 42 to 43 records); `check_layout.py` 0 mismatches (221
scripts, 2,367 objects, 114 classes); `uppercase_names.py --check` clean; base archive MD5s unchanged; headless
DOSBox-X smoke passed (`EXIT=124`).
Fourteenth batch (Bucket 3 QoL): compiled `rm280`, `rm560`, and `rm230` one at a time via `tools/compile.py`;
`280.HEP` (2,066 bytes), `560.HEP` (3,516 bytes), and `230.HEP` (3,632 bytes) are byte-identical to `HEAD`; `280.SCR`
2,706 to 2,758, `560.SCR` 4,310 to 4,386, and `230.SCR` 5,660 to 5,702 bytes; `290.MSG` round-tripped (10,586 to
10,592 bytes, 140 records) and `250.MSG` round-tripped (5,732 to 5,716 bytes, 56 records); `check_layout.py` 0
mismatches (221 scripts, 2,367 objects, 114 classes); `uppercase_names.py --check` clean; base archive MD5s unchanged;
headless DOSBox-X smoke passed (`EXIT=124`).
Fifteenth batch (Bucket 4): compiled `rm715` via `tools/compile.py`; `715.SCR` grew 1,760 to 1,882 bytes; `715.HEP`
stayed 1,820 bytes (`rameses` `noun` `0 -> 2` at `0x0138`, +4 `methodDict` pointer shift on 12 following objects from
adding `rameses::doVerb`); `check_layout.py` 0 mismatches (221 scripts, 2,367 objects, 114 classes);
`uppercase_names.py --check` clean; base archive MD5s unchanged; headless DOSBox-X smoke passed (`EXIT=124`).

**Not verified:** Live DOSBox-X playtests of Rooms 520/525 (including Barney cage guard), 454, 720 (boot/slap
coordinates, palette, sound), 740, 775, 230 (reporters, Egyptology line, Crodfoller notebook prompt, and Magnifier on `blotter`/`herDesk`/`chair`), 650 (Act 4
Wolf position), 335 (Act 2 notebook close palette and banner tense), 420 (leaving within 5 seconds in Act 5 and
`feHead` three-beat mustache gag in `420.MSG`), 560 (Aldebaran click, `560.MSG` trim, Hand opening `inCharcoal`, and
auto-collecting `Watney_s_File` on `inBookOpen` close), 280 (`drunk` Look/Chat/Ask setting flag `8`), 290 (O'Flaherty
hunger hint on Ask),
440 (bolt approach and double door), 430 (wired east door re-entry, double doors, and `skewer` Hand/`Wire_Cutters` shortcuts), 350 (repeated locked-doors
message and water glass `handsOff`), `sOHMeeting` (Wolf opening closed `rm440Door`), Dr. Tut Smith's Magnifier line and
burglary reply in `1883.MSG`, 600 (lantern Magnifier approach and `northDoor` proximity eavesdrop cue), 250 (invalid destination retry, ride-skip fix, shortened taxi rides, and `cornerTrash` sticky Hand line), 550 (cutter board Look/Magnifier and unlit bulb-removed lamp), `safePicture` (3-fail door
caller), `triggerAndClock` (clock chime icon-bar lock), `invCode` (`blankPadCursor` before and after rubbing, plus Hand
on rubbed notepad), `addCluesCode` (Misc clues ordered before hieroglyphs), 460
(two-sequence Hand cable joke without dropping the crate), `deathRoom` (custom death message 17 and cel 0 icon),
`1893.MSG` (Ernie Act 3 lines), `490.MSG` (Old Masters paint Magnifier), `1886.MSG` (Watney police-file reaction),
`455.MSG` (Pippin corpse warmth), `270.MSG` (John Bow and flower shop exchange), `1892.MSG` (Olympia `"Lo Fat's
Laundry"` reply), 715 (5-second `handsOn` window and showing `Dagger_of_Ra` to `rameses` triggering `(2, 22, 0)` and
`sDeath`), and windowed DOSBox-X close behavior.

**Next session should start with:** Remaining video-audit continuity, bug, and QoL batches (asking before `.MSG` wording
edits or heap/method-table changes).

### Session 67: 2026-11-27: Code Review and Retire Legacy Win32 Helpers

**Contributor:** Antigravity and maintainer

**Goal:** Run a code review of `tools/` and Redux's modified SCI scripts (`LB2/src/`), retire the 16 unused legacy
Win32 C helpers (D-053), and produce a blueprint to fix the review findings.

**Done:**
- Audited all 12 Python scripts, 2 shell scripts, `dosbox-x.conf`, and 19 Win32 C helpers in `tools/`, plus 57
  Redux-modified SCI scripts in `LB2/src/`.
- Retired the 16 unused/hazardous legacy C helpers (`auto_decompile.c`, `click_ok.c`, `click_yes.c`, `compile_all.c`,
  `compile_by_name.c`, `compile_script.c`, `compile_target.c`, `double_click_script.c`, `dump_output_pane.c`,
  `find_listviews.c`, `open_first_script.c`, `show_scripts.c`, `test_click_item.c`, `test_compile.c`, `test_lb.c`,
  `trigger_compile.c`), leaving `compile_any.c`, `list_scripts.c`, and `list_windows.c`. Moved the 16 untracked `.exe`
  binaries to the session scratch folder.
- Recorded D-053 in `docs/DECISIONS.md`, expanded `docs/archive/RETIRED_TOOLS.md`, updated `docs/archive/README.md`,
  and moved session 57 to `docs/archive/SESSION_LOG_2026_10.md`.
- Wrote a five-batch fix blueprint covering all review findings and executed Batch 1 (`tools/` fixes):
  - `make_test_copy.sh`: preserves Sierra's untracked retail `.SCR`/`.HEP` patches from `LB2_vanilla/` when given
    `[git-rev]`, excludes `LB2/archive/` and release zips, and validates the target copy name.
  - `make_podium_view.py`: encodes rows top-down to match `LB2/335.V56` pixel-for-pixel.
  - `name_selectors.py` and `normalize_selector_vocab.py`: uses uppercase `997.VOC` (D-048), guards out-of-range
    selector IDs, refuses silent renames of already-named selectors without `--vocab-only`, and updates the stale
    docstring.
  - `sci_archive.py` and `check_layout.py`: strips 26-byte loose view/pic patch headers (`0x80`), adds `VOC`, guards
    `size == 0` heap entries, and flags unpaired loose `.SCR`/`.HEP` files.
  - `compile.py`, `compile_any.c`, and `list_scripts.c`: anchors `compile.py` paths on repo root, resolves any numeric
    script ID, fails fast on unknown scripts, rebuilds `compile_any.exe` when `compile_any.c` is newer; hardens Win32
    window matching (`#32770` filter), remote-memory zeroing and return checks, `LVM_GETITEMRECT` failure handling,
    script-window verification, async `PostMessageA(ID_COMPILE)`, and NULL checks. Rebuilt `compile_any.exe` and
    `list_scripts.exe` with `i686-w64-mingw32-gcc -Wall -Wextra` (0 warnings).
  - `package_patch.py` (guards dirty tracked patches unless `--allow-dirty`), `dialogue.py` (`--dry-run`, 16-bit
    offset checks, shared-offset guard), `check_docs.py` (preserves newlines when stripping HTML comments), and
    `manual.py` (fixes falsy non-list `evidence` check and keeps `watch` running on `ManualError`).

- Executed Batch 2 (save-compatible SCI fixes; all 9 `.HEP` files byte-identical to `HEAD`):
  - `rm620.sc`, `rm525.sc`, `rm630.sc`: removed direct `(SetFlag 155)`, `(SetFlag 165)`, and `(SetFlag 171)`/`(SetFlag 134)`
    calls that pre-empted `gGame points:` awards (restoring D-026's 38/48/51 and 54 maxima). Audited `rm420`, `rm435`,
    and `rm500` and confirmed none pre-empts its `gGame points:` call.
  - `addCluesCode.sc` (Script 21): guarded `dropCluesCode::doit` with `(= temp1 -1)` / `(if (>= temp1 0) ...)` so
    dropping an absent clue (`1029`, duplicate `518`, `780`) no longer deletes slot 0 of its clue category.
  - `rm750.sc`: switched Coroner fallback speech (`:461`) from `(gEgo has: 11)` to `(localproc_2)` for a surrendered
    Dagger (D-025), and added `(return)` after `(self changeState: 4)` in `sSixToNine` state 2 to fix the vanilla
    Question 6 fallthrough.
  - `rm560.sc`: wired Look (`1`) and Magnifier (`8`) on `book` to `sGetBook` when item 24 is uncollected (matching
    `bookcase`), and registered flag `183` plus clues `793` and `272` on Magnifier in `inBookOpen`.
  - `rm520.sc`: `secretDoor::onMe` returns `0` when closed (`not cel`), stopping Hand on the closed panel from walking
    Laura to `(280, 160)`.
  - `rm440.sc`: `sOutTapestry` state 2 now clears `gWalkHandler`/`gDirectionHandler`, re-inits `southExitFeature`, and
    passes caller `0` to `sTalkWithCountess` so state 3 does not cue after disposal.
  - `rm335.sc`: added verb `8` (Magnifier) to `aHeimlich` `approachVerbs`.
- Executed Batches 3 and 4 (all 7 `.HEP` files byte-identical to `HEAD`, and all 15 `MuseumRgn` objects retain
  identical method-table offsets, counts, and selectors; D-054):
  - `inNotebook.sc` (Script 20): widened People to `257..273` (`0..16`), fixed Places `513..520` to `17..24` (`- 496`),
    gated O'Flaherty's O'Riley-folder reopen on Act 1 + `global178 == 5` using index `66` (`global362`), simplified
    opening to always People (`(localproc_1 1)`), and locked `(gTheIconBar at: 7)` directly via signal bit `$0004`
    while the modal loop is active.
  - `aErnie.sc` (31), `aPippin.sc` (35), `RotundaRgn.sc` (93), `MuseumRgn.sc` (90): moved museum `global178` bits to
    disjoint assignments (Ernie bit 1, Pippin bit 5, Countess bit 14, Ziggy bit 15); moved `aORiley` Countess murder
    reaction (case `269`) from `global365` to `global362`; cleared `global180` on Ziggy's PLAY-021 Countess denial.
  - `actBreak.sc` (26): cleared only the three Act 2 party-override bits at Act 2 -> Act 3 (`global310` bit 9,
    `global303` bit 6, `global297` bits 11 and 15), keeping vanilla persistence across Acts 2 to 5; changed A-grade
    check to `(>= local8 81)`.
  - `MuseumRgn.sc` (90): added `CancelActorTimers` local procedure called in `MuseumRgn::dispose`, `aORiley::cue`, and
    `aYvette::cue` to prevent dangling/duplicate `gTimers` entries; hid/stopped `aYvette` (`view: 828 hide:`) when
    `moveTo: -2` fires in Room 510.
  - `Main.sc` (0): switched Act 5 supply audit to silent `(gEgo get: -1 ...)` and reset `((gInventory at: 14) cel: 0)`
    when refilling `global150`.
- Executed Batch 5: appended D-054 (updating superseded status headers on D-003, D-011, D-049), synced
  `ARCHITECTURE.md` and `docs/manual/amon-ra.manual.json`, and rebuilt `docs/manual/manual.html`.

**Decisions:** D-053, D-054.

**Verified:** `git grep` confirmed no active code or live-doc dependencies on the 16 retired helpers. Rebuilt
`compile_any.exe` and `list_scripts.exe` with `-Wall -Wextra` (0 warnings). Verified `make_test_copy.sh` with `HEAD`
(preserves `13.HEP`, `720.SCR`, `720.HEP` matching `LB2_vanilla/`; rejects invalid copy names), `make_podium_view.py`
pixel match against `LB2/335.V56`, `sci_archive.get` on loose `61.V56`/`335.V56`/`997.VOC`, `compile.py` script
resolution and fail-fast on unknown target, `dialogue.py --dry-run`, and `manual.py` validation.
Maintainer-approved SCI Companion compiles: `rm230` no-op compile matched `HEAD` byte-for-byte; all 16 rebuilt scripts
(`0`, `20`, `21`, `26`, `31`, `35`, `90`, `93`, `335`, `440`, `520`, `525`, `560`, `620`, `630`, `750`) compiled
cleanly one at a time, with every `.HEP` byte-identical to `HEAD`, `MuseumRgn` method tables unchanged, and routine
comparisons matching intended edits. Base archive MD5s unchanged (`RESOURCE.000` `2d591d9416607beeac48303c6f4fe212`,
`RESOURCE.MAP` `330d4a87da2ea2520a316c9f25ab538e`). Headless DOSBox-X smoke on throwaway copies entered VGA mode and
stayed running to timeout. `python3 tools/check_docs.py`: 0 errors, 0 warnings in 19 files.
`python3 tools/manual.py check docs/manual/amon-ra.manual.json` and `manual.py build`: passed, 31 entries.
`python3 tools/check_layout.py`: 0 mismatches (221 scripts, 2,362 objects, 114 classes).
`python3 tools/uppercase_names.py --check`: clean.

**Not verified:** Windowed DOSBox-X boot test (`./tools/run_dosbox.sh`) and runtime save-state checkpoints for
Batches 2 to 4 (maintainer to test). `rm610.sc` `oilJar` `ns*` hitbox behavior in DOSBox-X left unedited until observed.

**Left undone:** Maintainer runtime testing in DOSBox-X, committing session 67 changes, and cutting v0.11 when ready.

**Next session should start with:** Maintainer windowed boot and save-state testing of the D-054 fixes, plus checking
`rm610` `oilJar` hitbox behavior in DOSBox-X.

### Session 66: 2026-11-08: Retire the Clipboard Output Helpers

**Contributor:** Claude Code and maintainer

**Goal:** Retire the three unused helpers that wrote to the missing `dumps/`, and keep their history (D-052).

**Done:**
- Deleted `tools/copy_output.c`, `get_compile_log.c`, and `get_errors.c`; moved their untracked `.exe` files to the
  session scratch folder with the D-051 binaries.
- Wrote `docs/archive/RETIRED_TOOLS.md`: why the five capture helpers existed, what each did, the commit that holds its
  last source, and where to start if the need returns. Linked it from the archive README; removed the Claims vs. code
  row. Moved session 56 to the archive.

**Decisions:** D-052.

**Verified:** `git grep` found no use of the three outside today's notes. `python3 tools/check_docs.py`: 0 errors,
0 warnings.

**Not verified:** Nothing ran; no game or compile path uses these helpers.

**Left undone:** Other `tools/*.c` helpers may be unused too (only `compile_any`, `list_scripts`, and `list_windows`
are named in the docs); not audited.

**Next session should start with:** the maintainer's retests (Next steps 1).

### Session 65: 2026-11-08: Retire the hook.dll Capture

**Contributor:** Claude Code and maintainer

**Goal:** Retire `hook.dll` once it was confirmed that nothing needs it (D-051).

**Done:**
- Removed the DLL injection and the output-list scrolling from `tools/compile_any.c` and `compile_by_name.c`
  (114 lines); deleted `tools/hook_dll.c` and `inject_and_scroll.c`. Rebuilt the two compile helpers. Moved the
  untracked `hook.dll` and `inject_and_scroll.exe`, and the previous two compile helpers, to the session scratch folder.
- Updated TESTING's build recipe and ARCHITECTURE's state and Claims vs. code (three other helpers still write to the
  missing `dumps/`). Moved session 55 to the archive.

**Decisions:** D-051.

**Verified:** Both helpers build with `-Wall` and no warnings, and their sources contain no `hook`, `ListBox`, or `LoadLibrary`
references. `python3 tools/check_docs.py`: 0 errors, 0 warnings.

**Verified (maintainer-approved compile):** `python3 tools/compile.py rm230` through the rebuilt `compile_any.exe`
wrote `230.SCR` and `230.HEP` byte-identical to HEAD; `tools/uppercase_names.py --check` clean; SCI Companion stopped
with `wineserver -k`. No game file changed, so no boot test.

**Not verified:** `compile_by_name.exe` was rebuilt but not run (`compile.py` does not use it).

**Left undone:** `copy_output`, `get_compile_log`, and `get_errors` still write to the missing `dumps/`.

**Next session should start with:** the maintainer's retests (Next steps 1).

### Session 64: 2026-11-08: Helpers Find hook.dll Beside Themselves

**Contributor:** Claude Code and maintainer

**Goal:** Stop three helpers depending on a hardcoded `hook.dll` path.

**Done:**
- `tools/compile_any.c`, `compile_by_name.c`, and `inject_and_scroll.c` resolve `hook.dll` from their own location
  (`GetModuleFileNameA`, then `hook.dll` in the same folder) instead of
  `Z:\home\gordonk\PycharmProjects\amon-ra-redux\tools\hook.dll`. If it is missing, the two compile helpers say
  so and compile without it, as they effectively did before when injection failed; `inject_and_scroll` exits 1.
  Rebuilt the three `.exe` files with `i686-w64-mingw32-gcc -Wall` (old binaries kept in the session scratch folder).
- Recorded under ARCHITECTURE's Claims vs. code that `hook.dll` itself captures nothing: it writes to a `dumps/`
  folder that no longer exists, and nothing reads the file. `hook_dll.c` is unchanged. Moved session 54 to the archive.

**Decisions:** none.

**Verified:** All three build without warnings, and none contains the old path (`strings`). A test program with the
same function, run under Wine from `tools/`, resolved `O:\amon-ra-redux\tools\hook.dll` (Wine's drive for the exFAT
mount) and returned 1; run from a folder without `hook.dll`, it returned 0. `python3 tools/check_docs.py`: 0 errors,
0 warnings.

**Verified (maintainer-approved compile):** With SCI Companion on `LB2` (`CompileModifiedScriptsBeforeRun` 0),
`python3 tools/compile.py rm230` ran through the rebuilt `compile_any.exe`, printed no "hook.dll not found" line, and
wrote `230.SCR` and `230.HEP` byte-identical to HEAD; `tools/uppercase_names.py --check` clean; SCI Companion stopped
with `wineserver -k`. No game file changed, so no boot test.

**Not verified:** That `hook.dll` loaded inside SCI Companion (it logs nothing, since `dumps/` is gone).

**Corrections:** Session 63 called `/home/gordonk/PycharmProjects/amon-ra-redux` an old checkout. It is a symlink to
this repository (created 2026-10-12), so the "two" `hook.dll` copies were one file.

**Left undone:** Whether to repair or retire `hook.dll`'s capture (it has done nothing since `dumps/` was removed).

**Next session should start with:** the maintainer's retests (Next steps 1).
