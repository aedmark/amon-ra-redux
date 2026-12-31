# Changelog

All notable changes to the *The Dagger of Amon Ra: Redux* project will be documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

## [0.3.1] - 2026-12-31

### Added
- Added Act 2 directional murmur cues when entering a rotunda wing (`rm350`, `rm360`, `rm370`) during the party (`gAct == 2`, `global128 < 14`) while a conversation is active elsewhere, guiding players toward the next eavesdrop without wandering blind (`350.MSG` noun `20`, cases `1` to `4`; repurposed `RotundaRgn.sc` `proc93_2`; 0-byte `.HEP` growth).

## [0.3.0] - 2026-12-31

### Added
- Completed `P2-11` (Inventory-Item-on-World-Object Comedy & Response Audit): added **67 new tailored reactions across 20 `.MSG` files** (zero script edits, zero `.HEP` growth) spanning Act 1 (`210`, `240`, `280`, `310`, `320.MSG`), museum exhibits, props, and Smelling Salts on all 6 corpses (`400`, `420`, `440`, `454`, `480`, `490`, `500`, `510`, `520`, `525`, `630`, `640`, `720.MSG`), Pippin's Water Glass (`1882.MSG`), and 14 Tut Smith reactions (`1883.MSG`).
- Completed `P2-10` character ID, introduction, and Ask-state updates: named all 6 nameless cast Look descriptions (`1883`, `1884`, `1886`, `1890`, `1891`, `1892.MSG`); added Carrington's case `80` self-introduction (`Flag 185`, `RotundaRgn.sc`, `MuseumRgn.sc`, `1886.MSG`); merged Steve's second Pippin line and added his `1027` Burglary reply (`240.MSG`, `rm240.sc`); added Ziggy's `"Who sent ya?"` non-person prompt and cancel handling (`rm310.sc`, `310.MSG`); wired `rm320` bathroom replies (`320.MSG`) and `sleazy` Hand cycle; and added the `rm440` Dinosaur Bone-on-Pippin response (`440.MSG`).
- Added one-time game-wide unlooked street-crossing warning (`Flag 186`, `streetRgn.sc`, new loose `91.MSG`) with widened Look-both-ways side strips (`P3-07`).
- Added 3 new 1926 Rocco cabbie banter lines (`250.MSG`), `"Ready to go to the party?"` confirmation prompt in `rm320` (`320.MSG`), Snake Lasso discovery line in `rm640` (`640.MSG`), and dermestid beetle clues plus safe slam-lid escape in `rm630` (`630.MSG`, `P3-07`).
- Added first-time Rosetta Stone notebook copying confirmations (`Flag 188`/`189`, `rm454`/`rm520`, `454`/`520.MSG`) and a period smelling-salts pickup line (`525.MSG`, `P3-08`).

### Changed
- Persisted `CHARLESTON` speakeasy unlock across alley visits (`Flag 187`, `rm300.sc`); added `global128 == 14` Act 2 guest placement with Pippin and O'Riley absent (`rm350`, `rm360`, `rm370`); locked out `rm480` T-Rex `signButton` during early Act 5 while preserving `sChaseSequence`; prevented immediate repeat cabbie banter (`global117`, `rm250.sc`); lengthened `rm630` beetle trunk mouse timer to 10s; and updated `rm640` secret wall button wording (`P3-07`).
- Updated `inNotebook::init` (`inNotebook.sc`) to open directly on `miscTab` (hieroglyphs) during `rm715` (`P3-08`).
- Reconciled Act 6 bad-ending Coroner verdicts (`750.MSG`) and O'Riley epilogue cards (`785.MSG`) with trapping O'Riley inside the T-Rex, updated Q15 High Priest wrong-answer text (`750.MSG`), and added O'Riley's `"girlie"` callback in newly extracted `790.MSG` (`P4-07`).

### Fixed
- Completed `P1-07`: lengthened `rm720` Work Boot mouse timer (`6s -> 10s`), removed dead `rm730` `disable: 7`, fixed lit-lantern snake bite `handsOff` hang (`rm730`), fixed `rm448` assignment typo, guarded empty backspace in `inNotebook.sc`, fixed `rm370` Act 2 facing, and restored `525.MSG` `"flesh-eating beetles"`.
- Completed `P1-08`: fixed `rm350` water-glass approach points and `sMeetSteve`, widened `rm560` skylight `genericStars` and side exit strips (`rm350`/`rm360`/`rm370`/`rm420`), added `rm490` `floor` noun `34` and `rm400` `daggerGone`, sorted hieroglyph clues A to Z (`addCluesCode.sc`), forwarded `rm435` `wire2`/`wire3` and wired `rm260` baseball trade, and prioritized `rm650` `secretButton`.
- Completed `P2-09`: fixed 1926 anachronisms, factual/continuity slips, and typos across 30 `.MSG` files (including newly extracted `500.MSG` and `561.MSG`) and 5 scripts (`rm490`, `rm700`, `rm720`, `rm730`, `rm740`).
- Tightened `MuseumRgn::nobodyAround` to require visible on-screen actors and moved `rm520` `mountedSkull` init outside the pre-4:15 a.m. branch (`P3-07`), and wired both unused `rm525` `feBody` Magnifier lines (`P3-08`).

## [0.2.0] - 2026-12-30

### Added
- Completed the game-wide 4-tier interaction response audit across 41 `.MSG` files (28 modified, 13 newly extracted loose overrides: `280`, `300`, `320`, `330`, `350`, `360`, `370`, `430`, `440`, `450`, `525`, `650`, and `700.MSG`), adding **430 net new message records** so Look, Hand, Magnifier, Talk, and Ask interactions return tailored responses instead of silent or generic defaults:
  - **Tier 1 (critical rooms and interactions):** Missing Look, Hand, and Magnifier responses across `rm235`, `rm335`, `rm455`, `rm460`, `rm530`, and `rm715`.
  - **Tier 2 (actors and chase):** Missing actor responses across `rm230`, `rm240`, `rm290`, `rm420`, `rm430`, `rm460`, `rm480`, `rm520`, `rm720`, and `rm730`.
  - **Tier 3A–3C (living-person Magnifier, Props, Views, Insets, Doors):** Spoken in-character Magnifier reactions from living characters (`210`, `230`, `250`, `280`, `310`, `320.MSG`), missing Prop/View/Inset lines across 12 rooms, and 14 Door Magnifier plus remaining Prop/View/Inset lines across 16 message files.
  - **Tier 4A–4F (Features across Acts 1–5):** Missing Feature Hand and Magnifier lines across Act 1 (`rm210`–`rm320`), Act 2 (`rm330`–`rm370`), Main Floor (`rm400`–`rm460`), Offices (`rm510`–`rm565`), Basement (`rm600`–`rm650`), and Act 5 (`rm700`–`rm740`).

### Changed
- Added Hand (`verb 4`) shortcuts and forwarding across `rm235` (desk blotter corners lift on Hand and Look forwards to `keyUnder`), `rm440` (`otherHalf` forwards Hand to `rm440Door`), `rm500` (`bifocals` and `redHair` forward Hand to Magnifier), `rm520` (`deadCountess` forwards Hand to Look; `cobraCage` forwards Hand to `cobra`), `rm550` (`hairs`, `dressShred`, `shoe` forward Hand to Look), and `rm560` (`deadWatney`, `intercom`, `phone` forward Hand to Look).
- Wired `rm530` stairwell `lightBulb` Magnifier (`verb 8`) and bulb replacement (`verb 33`) plus `lightFixture` Hand/bulb shortcuts when the spare bulb is in inventory.
- Corrected `rm335` `otherDoor` noun (`16` to `3`) so both sides of the double door share the right description.
- Tightened continuity and tone in 3 earlier lines: replaced the anachronistic "Art Deco" reference with geometric wording in `350.MSG` and removed repeated "Best leave" phrasing in `400.MSG` and `520.MSG`.

### Fixed
- Replaced the mis-copied `rm450` `shatteredGlass` Look response in `450.MSG` (newly extracted loose override) and routed `rm240`, `rm420`, `rm430`, `rm460`, and `rm730` actor verbs to tailored responses.

## [0.1.1] - 2026-12-30

### Added
- Added Act 5 killer Look and Talk narrator lines during the chase sequence (`rm420`, `rm430`, `rm460`, `420.MSG` noun `99`).
- Added the `rm750` `local3 = 11` inquest verdict branch and `750.MSG (3, 0, 11, 1)` for collecting all 9 core items while giving wrong answers.
- Added one-line `Q1`–`Q16` and motive popup headers (`addText:`) to the Act 6 inquest prompts in `rm750`.
- Added lit doorway Magnifier responses (`verb 8`) on `furnaceExit` and `tRexExit` in `rm740`.
- Added a Hand response for coal-covered Steve in `720.MSG (21, 4, 0, 1)`.

### Changed
- Made barging into Yvette's office after eavesdropping optional (`rm510` `sListenToYvetteAndSteve` disposes instead of forcing `eastDoor`).
- Rewrote Yvette and Laura's dialogue about Ernie and Steve (`1550.MSG` `(4, 0, 0, 2)`, `(4, 0, 0, 3)`, `(4, 0, 0, 12)`–`(4, 0, 0, 14)`).
- Updated the Dagger epilogue disappearance wording (`785.MSG` `(19, 0, 4, 1)` and `(19, 0, 3, 1)`).
- Updated Hand responses for Ernie's head and left arm (`420.MSG` `(24, 4, 0, 1)` and `(15, 4, 0, 1)`).
- Updated coal-covered Steve's Look line (`720.MSG (21, 1, 1, 1)`) so it does not spoil his identity before uncovering him.
- Forwarded Hand on `meatLocker` to `fridgeDoor` in `rm630`.
- Added `approachVerbs: 1 4 21 22` on `cable` and forwarded Dagger/Wire Cutters (`21`/`22`) from `ties` to `cable` in `rm460`.
- Expanded `snake` click bounds to `(110, 68)`–`(134, 92)` and fixed `setScale:` during `sUnlockCase` in `rm700`.

### Fixed
- Removed Act 5 `(gTheIconBar disable: 7)` save/restore lockouts in `rm715`, `rm730`, and `rm740` (P1-02).
- Added a blocking `Polygon` around Act 4 `aHeimlich` in `rm650`.

## [0.1.0] - 2026-12-22

### Added
- Added the Coroner's **Special Commendation** in `rm750` (`sAfterQuestions` state 4), recommending Laura for a Police Commissioner's citation when she earns the best verdict (`local3 = 2`) with all 4 optional/bonus items (`Ankh Medallion`, `Pippin's Notepad`, `Yvette's Shoe` plus bloody footprint `Flag 179`, and `Garter`).

### Changed
- Split the Act 6 inquest evidence requirement (`rm750` `localproc_3`) into **9 core required items** (Dagger, Watney's File, Red Hair, Pocket Watch, Wire Cutters, Carbon Paper, Bifocals, Grapes, Animal Hairs) and **4 optional/bonus items** (Ankh Medallion, Pippin's Notepad, Yvette's Shoe, Garter), so missing planted or contextual clues no longer tanks the ending.
- Rewrote the Coroner's insufficient-evidence fail-state lines in `750.MSG` (`(3, 0, 3, 3)`, `(3, 0, 4, 2)`, `(3, 0, 4, 3)`) to focus on missing physical proof rather than scene tampering.
- Made Wolf Heimlich's bookshelf section (`rm650` `shelf6b`, `local2 = 6`) open the book inset on Look, Hand, and Magnifier, and auto-collected the Garter (`item 17`, clue `786`, score `Flag 153`) when `inOpenBook` or `inGarter` closes.
- Updated [WALKTHROUGH.md](WALKTHROUGH.md) (also bundled at the root of the release zip as `WALKTHROUGH.md`) to reflect the 9 core vs. 4 bonus items, Special Commendation, and Wolf Heimlich's office (`rm650`).

## [0.12-alpha] - 2026-12-21

### Added
- Added [WALKTHROUGH.md](WALKTHROUGH.md) (also bundled at the root of the release zip as `WALKTHROUGH.md`) covering an optimized perfect-run route, all 13 required inquest items, clock triggers, and the complete Act 6 inquest answers.
- Added narration when replacing the burned-out stairwell light bulb with the spare bulb (`rm530`, `530.MSG`).
- Added Lo Fat's Ask reply when questioned about the Evening Gown (`270.MSG`).
- Added an unlit-lamp hint when trying to read the carbon paper against the dark desk lamp in Yvette's office (`550.MSG`).

### Changed
- Extended the clean taxi ride slightly (`rm250` state 9: 2 to 4 seconds) and restored the dirty taxi ride to full vanilla length so players have time to find the claim ticket (`rm250`).
- Started the Countess in the Gallery (`rm500`) instead of the Mammoth Room (`rm420`) at the beginning of Act 3 so she does not overlap Watney's walk path (`rm370`).
- Restricted O'Riley's Act 3 patrol to `rm430` and `rm448` (staying out of `rm450` and `rm454`) and stopped same-room entries from aborting his walk or resetting his pause timer (`MuseumRgn`).
- Kept Yvette off the floor before 11:15 pm and permanently off the floor once Laura has established she is in Ernie's office by listening at `rm610` `eastDoor` (`Flag 154`) or entering `rm640` (`Flag 18`) (`MuseumRgn`, `rm510`).
- Automatically turned on the lantern when entering the secret passage (`rm666`) with it in inventory so the dark-passage death music, bat sound, and scream only play when Laura lacks the lantern (`rm666`).

### Fixed
- Fixed `rm510` `eastDoor` approach coordinates (`510.HEP`, 2 bytes) so using the glass on Yvette's door does not wedge Laura in the 3px polygon seam.
- Locked `rm600` `northDoor` (`Flag 123`) during the visit where the muffled-voices proximity cue fires, unlocking it automatically on leaving and returning (`rm600`).
- Restored `meetingTimer` to 15 minutes when leaving `rm450` before the 2-second countdown fires, preventing the 10:15 pm chime from consuming Tut's meeting in `rm454` or `rm448` while keeping the vanilla 15-minute real-time miss window (`rm450`).
- Cleared `rm440Door`'s `caller` before disposing Script 441 in `sCountessMeeting`, fixing the `Oops! Error 4` crash when leaving the Armor Room after the Countess leaves (`sCountessMeeting`).
- Reset `gTheIconBar` `curIcon` and cursor to Walk after giving O'Riley the Dagger, fixing the `Oops! Error 4` crash on subsequent clicks (`MuseumRgn`).

## [0.11-alpha] - 2026-12-21

### Added
- Restored Rameses Najeer's unused ceremonial-room Dagger reaction (`rm715`): a short interactive window after the cult bows lets Laura show him the Dagger of Amon Ra, triggering his restored non-lisp confrontation and alternate death.
- Added diegetic Act 5 fallbacks in the coal chute (`rm720`, D-056): Steve's Work Boot can be picked up beside the coal bin if Laura does not already have one, and a two-step Hand interaction on Steve's uncovered face (shake first, then a comic `"SLAP!"` starburst) wakes him without smelling salts, with a bonus callback line from Steve in the ending (`rm775`).
- Added a one-shot proximity eavesdrop cue outside Wolf Heimlich's basement office (`rm600`) before Act 5 while listening is still available.
- Added a custom cursor for the unrubbed notepad (`invCode`), distinct Hand text after rubbing it, and a two-step joke plus custom death hint (`rm460`, `deathRoom`) if Laura reaches the crane without wire cutters or the Dagger.
- Added a three-beat missing-mustache gag when inspecting Ernie's head with the Magnifying Glass (`420.MSG`).

### Changed
- **Quality of life:**
  - Shortened floppy taxi rides (`rm250`) and added a clearer message when clicking the immovable corner trash during the dirty-cab seat puzzle (`250.MSG`).
  - Auto-collected Watney's police file when closing the open-book inset in Carrington's office (`rm560`) so Laura cannot walk away without it while still viewing the inset.
  - Opened the fireplace charcoal close-up directly on Hand (`rm560`), opened the `rm435` wire zoom on Hand and snipped the wire directly with Wire Cutters (`rm430`), and forwarded Magnifier on Laura's newsroom desk, blotter, and chair to the desk close-up (`rm230`).
  - Kept non-hieroglyph Misc clues ordered ahead of hieroglyphs in the notebook (`addCluesCode`).
  - Allowed Look, Chat, or Ask on the sleeping man outside the police station (`rm280`) to clear him before the next visit so the newspaper is easier to find, and updated Sergeant O'Flaherty's pre-sandwich Ask reply (`290.MSG`) to mention his hunger.
  - Prevented accidental Cheese waste on Steve (`rm720`, `rm740`) and added a one-time warning from Steve before tossing Cheese to the rats (`rm740`, D-056).
- **Dialogue and historical continuity:**
  - Removed 1926 anachronisms and fixed continuity slips across `230.MSG`, `260.MSG`, `270.MSG`, `290.MSG`, `335.MSG`, `448.MSG`, `455.MSG`, `490.MSG`, `520.MSG`, `560.MSG`, `1883.MSG`, `1886.MSG`, `1892.MSG`, and `1893.MSG` (general Prohibition notice, Olympia in white and her Lo Fat's Laundry reply, canonical Dr. Moribund snake oil, Biff `vice versa`, tense-neutral party banner, Crodfoller's copy-protection reference and notebook prompt, Pippin's warm corpse, Ernie's Act 3 lines, Old Masters fresh-paint Magnifier, Watney's police-file reaction, Dr. Smith's burglary reply and Magnifier line, and Lo Fat's flower-shop/John Bow exchange).
  - Updated empty dinosaur-bone (`rm480`) and fallen crane-crate (`rm460`) descriptions.
- Saves from earlier builds may not restore cleanly in rooms whose heap layout changed (`invCode`, `rm550`, `rm600`, `rm715`, `rm720`).

### Fixed
- Fixed Act 4 and Act 5 softlocks (D-056): taking the Countess's grapes before smelling salts no longer ends Act 4 prematurely (`rm520`), and opening the mummy coffin in Act 2 no longer locks input in Act 5 (`rm454`).
- Fixed mechanical script bugs across Acts 1 through 5 (D-054 and video audit): Tribune reporter Ask line (`rm230`), deterministic Act 4 Wolf placement (`rm650`), Act 2 nighttime palette intensity after closing the notebook (`rm335`), Act 5 chase timer disposal when leaving `rm420` within 5 seconds, Aldebaran click priority over Carrington's desk (`rm560`), Armor Room bolt approach (`rm440`), wired `rm430` east door staying closed on re-entry, repeated locked museum-door message and water-glass `handsOff` (`rm350`), Wolf opening closed `rm440` doors (`sOHMeeting`), `rm430`/`rm440` double-door initialization, lantern Magnifier approach (`rm600`), dirty-cab invalid destination retry and ride-skip (`rm250`), paper-cutter board Look/Magnifier and bulb-removed lamp state (`rm550`), safe-picture door caller (`safePicture`), clock-chime icon-bar lock (`triggerAndClock`), and Barney's cage speedrun skip (`rm520`).

### Removed
- Retired the non-diegetic Act 5 supply audit in `Main.sc` (D-055, superseding D-005; P3-01 dropped) in favor of the diegetic Act 5 fallbacks above.

## [0.10-alpha] - 2026-10-17

### Fixed
- After her first ride, the clean cab's driver greets Laura by name and asks where she's going, instead of asking her to prove she's a reporter every time (PLAY-002).
- The two men at the speakeasy bar have their own replies to Talk, Ask, and the Magnifying Glass (PLAY-004).
- The copy-protection quiz is gone: Crodfoller no longer tests Laura on Egyptology, and Acts 3 and 5 begin without the hieroglyph screen (PLAY-009, D-050).
- From the museum party on, Ernie, Heimlich, Pippin, Rameses, and Steve can no longer get stuck partway through their rounds (D-049).

### Changed
- When you ask someone a question, topics they have already answered appear in grey (Lo Fat's stay grey on a later visit, though he repeats his first answers). A topic about a murder victim lights up again once Laura learns of the death, and every topic does at the start of a new act (PLAY-008, D-049). Saves from Act 3 onward made with earlier builds may not restore.

## [0.09-alpha] - 2026-10-16

### Changed
- Redux now ships as a patch: the download contains only Redux's own files, to extract over your own copy of the DOS floppy release (version 1.000). It no longer includes any of Sierra's files. The game itself is unchanged from 0.08 (D-047, D-048).

## [0.08-alpha] - 2026-10-16

### Fixed
- Meeting Dr. Smith for the first time in Act 3, Laura no longer admires the ankh he has lost. He now reacts when shown his ankh or the Dagger, Dr. Carrington reacts to the Dagger, and Yvette remembers that Dr. Smith wore an ankh at the party rather than wearing one now (PLAY-037).

## [0.07-alpha] - 2026-10-16

### Changed
- In Act 3, more of the museum comes alive: O'Riley patrols between the pterodactyl room, the dagger case, and the spot where Pippin died; Dr. Carrington and, from 11:15, Olympia follow the rounds Sierra wrote for them; and between eavesdropping scenes Yvette strolls the Rodin room outside her office (PLAY-036, D-046).

### Fixed
- Once O'Riley takes the dagger, it leaves the notebook too, so you can no longer ask about it as if you still had it (PLAY-035, D-015).
- Entering the back storeroom no longer crashes to DOS with "Build Line Error". The snake oil bottle's redrawn graphics were stored in a form the original interpreter cannot draw on screen (PLAY-034, D-016).
- Using Hand on a vat in the preservation lab climbs it again, instead of walking Laura out of the room. Every earlier alpha had this bug (PLAY-033).

## [0.06-alpha] - 2026-10-16

### Changed
- The skull in Olympia's office opens the secret passage without sending Laura in; she can examine the darkness first, then walk in when you choose (PLAY-027, D-044).
- The Countess's dialogue no longer relies on constant capitals; her grand manner now comes from her phrasing (PLAY-028, D-045).
- The Thinker's raised head has its own descriptions, and its neck no longer describes a seam once the head is up (PLAY-029).

### Fixed
- Touching the stairwell's burned-out bulb says "Ouch!" only right after it burns out; later it hints that you need a spare, and with a spare in hand it swaps the bulb (PLAY-026).
- The police-file volume in Carrington's office responds when you click the books on its shelves (PLAY-030).
- The intercom's buttons respond when you click them directly (PLAY-031).
- The Ankh near Pippin's body is easier to click; the v0.04 enlargement missed the medallion's lower half (PLAY-018).
- Looking at the bloody footprint beside Pippin's body describes it, instead of giving the generic reply until the Magnifying Glass had been used (PLAY-032).
- Using the carbon paper on Yvette's floor lamp while it is off, or after taking its bulb, gives the normal "You can't read it this way" reply instead of a message error (PLAY-025).

## [0.05-alpha] - 2026-10-14

### Changed
- Ziggy's lines in the party eavesdropping scenes and over the intercom share his restored voice (D-043).
- Ziggy answers about Pippin Carter at the party, and after Pippin's death (PLAY-020).
- Ziggy no longer faces Laura's bluff about the Countess before Laura has asked the Countess about him (PLAY-021).
- Pippin acknowledges Rameses Najeer, the museum's accountant, instead of claiming never to have heard of him (PLAY-022).

### Fixed
- Steve's 7:30 meeting in the front rotunda: he now enters from the side opposite Laura and they face each other when they talk (PLAY-023).
- The grade text between acts appears on black with Art Deco window corners, not over the act marquee with the death window's bones (PLAY-024).
- Asking the Countess, Dr. Carrington, Olympia, O'Riley, Tut, Yvette, or Ziggy about anything from Act 3 on no longer stops with a "not found" message error. A bug in the Redux conversation lock looked every one of their lines up in the wrong message file (PLAY-019, P3-06).

## [0.04-alpha] - 2026-10-14

### Changed
- Ziggy is a slippery stool pigeon again: slang, swagger, mangled big words, and come-ons return to all his dialogue, with a light accent instead of the original phonetic spelling (D-043).
- Looking at the banner outside the museum in Act 1 notes that the party calls for formal evening attire (PLAY-012).
- At the party, Rameses talks about Ziggy as someone he met that evening, and Yvette's view of Dr. Smith no longer asks whether he killed Dr. Carter before anyone has died (PLAY-013, PLAY-015, D-042).
- Ziggy now knows Heimlich, who checked his invitation, and Dr. Smith, who stands across from him at the party (PLAY-014).
- Yvette speaks of Pippin in the present tense until Laura learns of his death (PLAY-015).

### Fixed
- The coroner's final inquest uses the game's standard object layout again. The previous build placed every inquest object's properties one slot off, which could stop the inquest from advancing and misplace its props (D-040).
- Leaving the Egyptian room to the south in Acts 3 and 4 pauses the rotating music instead of sending the command to the wrong object (D-040).
- Leaving the speakeasy stops its rotating music, as in the original game (D-040).
- Ernie's office (room 640) handles room and Ernie actions with the correct class again (D-040).
- Using an unhandled item on the Egyptian room's dagger case or its glass gives the standard response instead of running stray code from the original patch (D-040, D-041).
- Party guests at the front rotunda's buffet table block walking, and Steve's 7:30 meeting with Laura happens beside them instead of among them (PLAY-016).
- Leaving the front rotunda for the Mastodon Room no longer draws Laura's head over the doorway's lintel (PLAY-017).
- The Ankh near Pippin's body is easier to click (PLAY-018).

## [0.03-alpha] - 2026-10-13

### Changed
- Examining Heimlich at the museum door with the Magnifying Glass now shows the narrator's description of his scars, followed by his irritated reply. The description was previously unreachable.
- Revised the wording of the benefit register and Heimlich's check-in lines.

## [0.02-alpha] - 2026-10-12

### Changed
- Replaced the invisible Act 2 all-cast notebook grant with an inspectable benefit register on a podium beside Heimlich. Reading it records only legitimate guests and staff; Ziggy never signed, Ernie keeps his natural introduction, and Watney stays hidden behind Carrington's identity until evidence exposes him. Hand signs Laura's name once; later Looks reflect her signature (P2-01, D-009, D-033).
- The podium blocks ordinary walking, and Look, Hand, and Magnifier stop Laura in front of it. Old saves receive the current room boundary safely (D-033, D-034).
- Lo Fat now foreshadows Heimlich and Olympia without naming them while preserving Yvette's explicit Act 1 introduction and related inquiry dialogue (P2-01).
- The title screen's restore option now reads “Resume Case.”

### Fixed
- Repeated register inspections no longer corrupt the People list or crash with Error 5 when rediscovering existing clues (shared Script 21 clue insertion).
- Repeating Look or Hand while Laura stands at the podium shows only the guestbook response, with no flash of a generic message (D-035, D-036).
- Saving a new game no longer overwrites the previous saved game; each save receives its own slot (Script 990).

## [0.01-alpha] - 2026-10-11

### Added
- Comprehensive 4-phase modernization roadmap covering all 24 items from the design outline (`docs/ROADMAP.md`).
- Machine-readable 3x Documentation Scheme data source (`amon-ra.manual.json`) and compiled standalone HTML (`docs/manual/manual.html`).
- Engine architecture, decision records (`D-001` to `D-006`), testing matrix, and agent instructions.
- Verification harness integrating Wine-based SCI Companion and DOSBox-X.

### Changed
- Restored the speakeasy's randomized music rotation and seamless bathroom-return continuity, replaced the skull-and-crossbones act-grade backdrop with the native gold Art Deco frame, and gave Ziggy truthful Act 1 replies about Yvette and the Countess (PLAY-003, PLAY-010, PLAY-011).
- Completed the Act 6 dialogue audit by giving the coroner a dry, exacting professional voice throughout the final inquest, replacing dated language and needlessly hysterical accusations while preserving all sixteen questions, evidence checks, jokes, verdicts, and ending routes (P2-08, D-031).
- Migrated all 221 compiler-facing scripts to a coherent Sluicebox-annotated baseline reconstructed from the effective Redux resources, preserving every compiled fix while replacing opaque global/object/procedure names and documenting selector-vocabulary constraints and provenance (P5-00, D-032).
- Completed the Act 5 and ending dialogue audit: removed Rameses's written lisp from the full Society of Amon Ra confrontation, distinguished its invented sacrifice rite from ancient Egyptian history, restored Tut Smith's dignified inquest testimony, and gave O'Riley a readable final jailhouse threat (P2-08, D-031).
- Completed the compact Act 4 dialogue audit: polished Laura and Steve's reunion without removing Olympia's intentional interest in Steve's dock scars or Steve's forged-painting discovery, and replaced Heimlich's last mock-German exclamations and lantern gibberish with his established controlled authority (P2-08, D-031).
- Completed the Act 3 dialogue audit with Ziggy and Ernie's intercom dispute, the Countess's full criminal confrontation, Tut Smith's alibi interview, Olympia's remaining snake-oil and private-office scenes, and Ernie's incidental ejections; retained the Countess's camp, Olympia's morbidity, Steve's intentional scars continuity, and every clue and route while removing residual phonetic caricature and excessive typographic shouting (P2-08, D-031).
- Closed Detective O'Riley's reviewed Act 3 dialogue with a brazen “police business” cover when Laura catches him with Yvette, and cleaned his missed Pippin murder-scene interrogation without changing the discovery sequence (P2-08, D-031).
- Extended Yvette's fluent, intelligent, and deliberately sensual voice through eleven Act 3 exchanges while preserving her genuine grief for Ernie, Steve's neck rub, the O'Riley corruption clues, Icepick's gambling-debt trail, Dr. Smith's secret, and the clue-bearing “loan fish” misunderstanding (P2-08, D-031).
- Continued the period-dialogue pass into Act 3: gave Rameses and Heimlich consistent approved voices across private conversations, intercom scenes, laboratory warnings, and the Ziggy and Ernie murder discoveries; grounded Heimlich's Heidelberg scars in academic fencing and cleaned one missed Act 2 gift-shop exchange (P2-08, D-031).
- Completed the Act 1/2 period-dialogue closure sweep: rewrote the sandwich vendor, cabbie, Pippin/Tut confrontation, museum check-in, all fourteen party conversations, and Carter murder scene; removed the remaining `Andrea Doria`, `Ruhmkorf`, and ethnic-slur text; and corrected Carrington's misassigned reply (P2-08, D-031).
- Began the act-by-act period dialogue pass with Act 1: rewrote Lo Fat, Sgt. O'Flaherty, and Detective O'Riley to replace phonetic ethnic caricature with distinct, readable voices while preserving clues, jokes, period characterization, and O'Riley's deliberately antagonistic bluster (P2-08, D-031).
- Split the coroner questionnaire into clearly labeled required case findings (questions 1–11) and bonus museum inquiries (questions 12–16); optional art-theft and High Priest answers are structurally isolated from verdict and ending state (P4-06, D-027).
- Corrected cumulative act-grade divisors to attainable Redux point totals (`5/13/38/48/51`) and stopped the ungraded introduction from consuming the first F-grade narrator message (P4-05, D-026).
- Decoupled dagger recovery from theft-quiz correctness at the epilogue boundary, so the newspaper, ending route, and character outcome cards recognize a dagger Laura retained or surrendered to O'Riley (P4-04, D-025).
- Aligned the Super Sleuth evidence gate with Sierra's complete 13-item hint-book checklist, retaining discovery credit for a surrendered dagger, read carbon paper, and an inspected police file (P4-03, D-024).
- Added an inquest evidence review for the Ankh, Pippin's appointment notepad, and the bloody high-heel footprint/Yvette shoe comparison; the coroner now identifies these as possible framing evidence and awards one-time investigative insight credit (P4-02, D-023).
- Made Watney Little's police file discoverable from Room 560's full bookcase as well as an enlarged special-volume hotspot, and record both the file and Watney notebook clues when the exposed file is inspected (P4-01, D-022).
- Paused museum NPC travel for the full lifetime of their dialogue and resumed the same route afterward; kept O'Riley available past 10:15 in Acts 3 and 4 for follow-up questioning (P3-06, D-021).
- Made the press pass the sole milestone for the Act 1 dirty taxi and gown claim ticket, so the docks visit, baseball trade, and Ziggy conversation remain optional side paths rather than a four-errand progression gate (P3-05, D-020).
- Replaced the eastern-tower stairwell's unannounced darkness death with a safe threshold warning that reuses its existing treacherous-staircase Look text and preserves the replacement-bulb solution (P3-04, D-019).
- Audited P3-03's pacing premise and preserved the game's authored event-driven act transitions after confirming that no 14-eavesdrop Act 2 gate exists; routed the genuine passive-pacing concern into post-bugfix milestone P5-01 for new museum investigation mechanics around the essential conversations (D-017, D-018).
- Reworked snake oil feedback and refilling: empty bottles now show a red-X inventory/toolbar cel, the Room 610 laboratory jar refills in one guarded action, full bottles and empty jars are rejected, and the jar has a larger click target (P3-02, D-016).
- Added a one-time, save-compatible Act 5 supply audit that restores missing Wire Cutters, Snake Oil, and Cheese and refills an empty oil bottle without recreating items after use (P3-01, D-005).
- Reworked the accessible cast's recovered-dagger reactions and made either O'Riley actor remove the Dagger of Amon Ra from Laura's inventory when accepting it as evidence (P2-07, D-015).
- Gated Steve and Laura's museum romance sequences behind an Act 1 conversation flag, preserving professional continuity when Laura previously ignored Steve (P2-06, D-014).
- Corrected premature familiarity for six museum characters by reusing their existing acquaintance flags and adding neutral self-introductions for Pippin, Dr. Smith, and O'Riley (P2-05, D-013).
- Corrected late-1926 dialogue chronology in message modules 250, 270, and 310: replaced the postwar Pippi Longstocking reference, clarified the experimental transatlantic radiotelephone exchange, and identified *The Sun Also Rises* as newly published (P2-04, D-012).
