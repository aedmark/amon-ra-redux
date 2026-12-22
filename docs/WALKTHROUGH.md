# The Dagger of Amon Ra: Redux — Perfect Run Walkthrough

This guide covers the optimized route through *The Dagger of Amon Ra: Redux* for the best inquest verdict in Act 6 (`rm750`), plus the optional bonus points and inquiries.

## Perfect Inquest Criteria

To earn the best ending (`rm770`, Tut's entrance, and the top newspaper headline), Laura needs:

1. **All 9 core required evidence items** checked by `rm750` (`localproc_3`):
   - Dagger of Amon Ra (`item 11`, or `Flag 155` if handed to O'Riley)
   - Watney's File (`item 24`, or `Flag 183`)
   - Red Hair (`item 27`)
   - Pocket Watch (`item 7`)
   - Wire Cutters (`item 10`)
   - Carbon Paper (`item 29`, or `Flag 170`)
   - Bifocals (`item 26`)
   - Grapes (`item 31`)
   - Animal Hairs (`item 25`)
2. **All 9 killer/motive/identity questions (Q1–Q9)** answered correctly.
3. **Both Dagger-theft questions (Q10–Q11)** answered correctly.

Missing core evidence or answering any of Q1–Q9 incorrectly (most often Q4's motive for Yvette, which requires **Revenge** or **Jealousy**) drops the verdict to `local3 = 4`, where the coroner scolds Laura for missing crucial physical evidence.

Optional bonus evidence and the **Special Commendation**:
- Collecting all 4 optional items below (plus inspecting the bloody high-heeled footprint `Flag 179` in `rm455`) on top of a winning inquest (`local3 = 2`) awards the Coroner's **Special Commendation** recommending Laura for a Police Commissioner's citation:
  - **Ankh Medallion** (`item 20`, `rm454`): also awards 1 bonus point (`Flag 180`).
  - **Pippin's Notepad** (`item 21`, `rm455`): also awards 1 bonus point (`Flag 181`).
  - **Yvette's Shoe** (`item 30`, `rm550`) + **bloody high-heeled footprint** (`Flag 179`, `rm455`): also awards 1 bonus point (`Flag 182`).
  - **Garter** (`item 17`, Wolf Heimlich's office `rm650`, poetry book on bookshelf section `local2 = 6`).

---

## Act 1 — New York

1. **Taxi (`rm250`):** Collect the **claim ticket** from the dirty taxi seat (or ride to the Tribune first and grab it on the next ride).
2. **Tribune (`rm220` / `rm230` / `rm235`):** Get your **press pass** and assignment from Sam Augustini. Pick up the **coupon** and **sandwich** (`rm260` / `rm290`) as needed; Sergeant O'Flaherty is optional under Redux (D-020).
3. **Lo Fat's Laundry (`rm270`):** Trade the **claim ticket** for the **evening gown**.
4. **Speakeasy (`rm310` / `rm320`):** Get the **matchbook**, talk with Ziggy and Steve, change into the **evening gown** in the ladies' room (`rm320`), and travel to the museum party (`rm335`).

## Act 2 — Museum Party

1. **Rotunda and Party (`rm350`–`rm370`):** Meet the cast and collect the **water glass** (plus **smelling salts** when available in Act 2 or Act 3 for the full Act 5 point).
2. **Egyptian Wing (`rm440` → `rm448` → `rm450` → `rm454`):**
   - Trigger 8:15 pm and inspect **Pippin's body** (`rm454` / `rm455`).
   - Take the **Ankh Medallion** (`item 20`, `rm454`). **[Bonus 1/4 + point]**
   - Take **Pippin's Notepad** (`item 21`, `rm455`). **[Bonus 2/4 + point]**
   - Inspect the **bloody high-heeled footprint** (`rm455`, sets `Flag 179`). **[Bonus pair with Yvette's Shoe]**
   - Rub **charcoal** on the **notepad** (or read the hieroglyphics note via the Rosetta Stone in `rm454`/`rm456`) to set `Flag 35` for Tut's 10:15 pm meeting.
   - Complete the Act 2 transition in `rm454` to enter Act 3.

## Act 3 — 10:00 pm to 2:15 am

1. **10:15 pm — Tut's meeting (`rm450`):** Enter `rm450` with `Flag 35` set and wait 2 seconds for Tut. (In v0.12-alpha, leaving before 2 seconds elapse restores the 15-minute `meetingTimer` instead of leaking it into `rm454`/`rm448`.)
2. **11:15 pm — Watney/Carrington's body (`rm430` / `rm490`):** Trigger the 11:15 pm discovery.
3. **Basement (`rm600` → `rm610` → `rm640` / `rm650`):**
   - Pick up the **lantern** (`rm600`) and **charcoal** if you do not have them yet.
   - **Wolf Heimlich's office (`rm650`):** Look, use Hand, or use the Magnifier on bookshelf section `local2 = 6` to open the book inset and take the **Garter** (`item 17`, auto-collects on closing). **[Bonus 3/4]**
   - **Ernie's Office (`rm640`, after 11:15 pm):** Open the toolbox and take the **Wire Cutters** (`item 10`). **[Core 1/9]** (Also needed for the crane room in Act 5.)
4. **12:45 am — Ziggy's body (`rm560` / `rm565`):**
   - Enter Carrington's office via the secret passage from `rm650` (or from `rm550`) to trigger 12:45 am.
   - Open the safe/book in `rm560` and close the inset to auto-collect **Watney's File** (`item 24`). **[Core 2/9]**
5. **Yvette's Office (`rm550`):**
   - Take the **Carbon Paper** (`item 29`) from the trash can and read it against the lit desk lamp. **[Core 3/9]**
   - Take **Yvette's Shoe** (`item 30`). **[Bonus 4/4 + point with footprint]**
6. **1:00 am — Countess meeting (`rm440`):** Hide behind the tapestry in the Armor Room to trigger 1:00 am.
7. **1:45 am — Olympia's Office (`rm630`, unlocked after 1:00 am):**
   - Open and take the **Pocket Watch** (`item 7`). **[Core 4/9]** Closing the open-watch inset rings 1:45 am and starts the 2:00 am timer.
8. **2:00 am — Olympia and Heimlich (`rm440`):** Return to the Armor Room and hide behind the tapestry to trigger 2:00 am.
9. **2:15 am — Ernie's body (`rm420`):**
   - Enter the Mammoth Room after 2:00 am to find Ernie's body and ring 2:15 am.
   - Take the **Animal Hairs** (`item 25`) from Ernie's body. **[Core 5/9]**
10. **Vat Room (`rm620`, off `rm610`):**
    - Retrieve the **Dagger of Amon Ra** (`item 11`, sets `Flag 155`). **[Core 6/9]** Giving it to O'Riley afterward still counts via `Flag 155`.
11. **End Act 3 (`rm500`):** Walk into the Portrait Gallery (`rm500`) after 2:15 am. O'Riley and Heimlich kick Laura out, and exiting advances to Act 4.

## Act 4 — 3:00 am to 4:15 am

1. **3:00 am (`rm610`):** Trigger 3:00 am in the basement hall.
2. **3:15 am — Yvette's body (`rm500`):**
   - Smash the plaster statue in the Portrait Gallery (`rm500`) to uncover Yvette's body and ring 3:15 am.
   - Take the **Bifocals** (`item 26`). **[Core 7/9]**
   - Take the **Red Hair** (`item 27`). **[Core 8/9]**
3. **4:15 am — Countess's body (`rm520` → `rm525`):**
   - Enter the secret room off `rm520` (`rm525`) after 3:15 am to find the Countess and ring 4:15 am.
   - Take the **Grapes** (`item 31`). **[Core 9/9]** Keep them through Act 5.
4. **End Act 4 (`rm520` / `rm480`):** Complete the Act 4 transition into Act 5.

## Act 5 — The Chase and Ceremonial Room

- Keep **Wire Cutters** (`item 10`) or the **Dagger of Amon Ra** (`item 11`) for the crane room (`rm460`).
- Use **Smelling Salts** on unconscious Steve in the coal chute (`rm720`) for the full point and ending callback.
- Complete the chase, defeat O'Riley in the ceremonial room (`rm715` / `rm740`), and advance to Act 6 (`rm750`).

---

## Act 6 — Inquest Answers (`rm750`)

### Required Case Findings (Q1–Q11)

| Q | Question | Answer | Motive |
| --- | --- | --- | --- |
| 1 | Who murdered Dr. Pippin Carter? | **Detective Hanrahan O'Riley** | **Financial gain** or **Cover another crime** |
| 2 | Who murdered Lawrence 'Ziggy' Ziegfeld? | **Detective Hanrahan O'Riley** | **Financial gain** or **Cover another crime** |
| 3 | Who murdered Ernie Leach? | **Detective Hanrahan O'Riley** | **Financial gain** or **Cover another crime** |
| 4 | Who murdered Yvette Delacroix? | **Detective Hanrahan O'Riley** | **Revenge** or **Jealousy** |
| 5 | Who murdered Countess Lavinia Waldorf-Carlton? | **Detective Hanrahan O'Riley** | **Financial gain** or **Cover another crime** |
| 6 | Who was the skeleton found in the steamer trunk? | **Dr. Archibald Carrington III** | Not asked |
| 7 | Who murdered Dr. Archibald Carrington? | **Watney Little** | Not asked |
| 8 | Who impersonated Dr. Archibald Carrington? | **Watney Little** | Not asked |
| 9 | Who murdered Watney Little? | **Detective Hanrahan O'Riley** | **Financial gain** or **Cover another crime** |
| 10 | Who actually stole the Dagger of Amon Ra? | **Watney Little** | Not asked |
| 11 | Who manipulated Watney Little into stealing the Dagger? | **Detective Hanrahan O'Riley** | Not asked |

### Bonus Museum Inquiries (Q12–Q16, Optional)

| Q | Question | Answer |
| --- | --- | --- |
| 12 | Woman involved in stealing paintings | **Countess Waldorf-Carlton** |
| 13 | Man involved in stealing paintings | **Watney Little** |
| 14 | Middleman who forged and sold paintings | **Lawrence 'Ziggy' Ziegfeld** |
| 15 | High Priest of the Amon Ra Sun Worshippers | **Rameses Najeer** |
| 16 | Museum employee running a fencing operation | **Ernie Leach** |
