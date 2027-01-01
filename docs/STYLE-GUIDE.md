# ArchAcademy Dashboard · Style guide

Agreed with Daby on Dec 21, 2026. Every build follows this. When a case isn't covered, pick the option closest to these rules and ask Daby before releasing it.

## 1. General

- **Phone first, computer never neglected.** Design for a phone screen (390px wide) first, then check the computer view against section 3. Both get tested.
- **Nothing runs off the right edge of a phone screen.** Only truly wide tables (like the Roster) scroll sideways, and only inside their own box.
- **Nothing jumps or flickers** while a page loads or updates (tabs, cards, loading %). Reserve space for things that arrive later.
- **Don't show a button for something that doesn't work** in the claude.ai app (the Share button lesson). Test anything that depends on the frame or the phone (clipboard, downloads, share) on Daby's phone before building around it.
- **Show mockups before building** any new layout or report.

## 2. Phone (up to 560px wide)

- Buttons shrink only when they need the room to fit (see Buttons).
- Pairs of related tables stack, one above the other, in the order they'd read side by side.
- Menus open toward the screen's center so they never go off the edge.
- No hover effects (phones can't hover).

## 3. Computer (wider than 560px)

- **Pages stop widening at about 1,100px** and sit centered, so lines and tables don't stretch across a big monitor.
- **Related tables sit side by side** (or one above the other when there isn't room), the same way the recap image pairs them.
- **Hover highlights:** the table row or button under the mouse lights up.

## 4. Text

- **Sizes:** the sizes in use stay locked: page title, headings, body, table and small gray note. Nothing smaller than about 13px on a phone. Don't add new sizes.
- **Headings are uppercase, all at one size** (16px), on screen and in images (Daby 12/29). Titles (the dashboard name at the top, the big title on each image) stay larger and keep normal case.
- On a phone, the heading plaque gets less padding, and the button beside it a little less padding, so a heading keeps its words. A heading that still doesn't fit gets "…" (rule below).
- **Titles that are too long** get cut off with "…" on one line, never wrapped. The full title shows on hover (computer) or in the item itself.
- **Player names in tables** get cut off with "…".
- **Numbers never wrap or get cut off.**
- **Delimited text only breaks at a delimiter.** "Season 5 · Week 11 · Dec 15–21" can wrap to "Season 5 · Week 11 ·" then "Dec 15–21", never mid-piece. Each piece between delimiters stays whole.
- **Plain sentences and notes** wrap normally.
- **Delimiter:** " · " is the default separator in labels, titles and lists. Em-dashes are allowed but aren't the default.
- **Emoji:** no fixed rule; use them case by case where they help (Discord section markers, status like ✅ WON).

## 5. Numbers

| What | Format | Example |
|---|---|---|
| DPS or damage under 1M | whole number + K | 167K |
| DPS or damage 1M and up | two decimals + M | 1.50M, 14.69M |
| Power | two decimals + M | 2.35M |
| Percentages | whole number | 87% |
| Multipliers | one decimal + x | absorbed 1.6x damage vs lane mates |

**Units: the label carries the unit, the number stays clean.**
- **Tables and labeled stat boxes:** the column header or box label says what it is ("Avg DPS", "Healing / s"), so the value is just **69K**.
- **Sentences, tooltips and Discord text** (no label nearby): add a plain word, never an acronym.
  - Damage: **69K DPS**
  - Healing: **12K healing/s** (not "HPS")
  - Damage taken: **40K taken/s**
- Never "69 K/s".

**Written text follows the guide too.** Round plans, notes, key notes, lessons, recap takeaways and findings use the same number, unit, date and wording rules as the screens, whether the dashboard writes them or Claude does. Text an officer types is left as they wrote it, unless they ask for a cleanup.

## 6. Dates and times

Dates must read the same for players everywhere, so the month is always a word, never a number (no 11/2 or 2/11).

- A single day: **Sun, Nov 22**
- A week: **Dec 15–21**; across months **Dec 29–Jan 4**
- Add the year only when it isn't the current year: **Nov 22, 2025**
- Week labels: **Week 11 · Dec 15–21**; with the season **Season 5 · Week 11 · Dec 15–21**
- Times: 12-hour with the zone, in the viewer's own time: **7:30 PM CST**
- Never show raw dates like 2026-11-22.

## 7. Colors

Each color family means one thing only:

- **Win/loss:** green = good or won, red = bad or lost.
- **Accent gold:** buttons, links and whatever is selected.
- **Gear sets:** Dragoon red, Oracle blue, Griffin gold mark gear only.
- **Character rarity:** blue = rare, purple = epic, gold = legendary mark characters only.
- Gold is shared by accent, Griffin and legendary. That's fine while they appear in different places; change one if two ever sit together and get confusing.
- **Everything is dark** for now: the dashboard and the copied images use one navy-purple and gold theme (section 12), whatever the viewer's device setting. A light mode option is on What's next.
- **On screen:** a navy-purple gradient with a soft glow at the top (no diamond pattern, which only showed in the side margins); headings are plaques with a gold edge and », column headers are small gold capitals, tables sit in rounded panels with row strips (the pinned player column included), stat boxes have a gold top bar, and the selected tab is gold.

## 8. Buttons, menus and borders

- **Borders are 1px** everywhere, matching the buttons.
- **Buttons are one standard size,** smaller only where a phone screen needs the room.
- **Menus and pop-ups** have a 1px accent border, a shadow and dividers between options so they stand out from the page.
- **Download .xlsx and Print / PDF** are always their own buttons, never inside a menu.

## 9. Copy buttons

- **One copy button per report, round or card.** If there's more than one thing to copy, it's a single **Copy ▾** with a menu (Copy text, Copy image, Copy plan…). If there's only one, it's a single button labeled for what it copies (**Copy image**).
- **Same spot everywhere:** the right end of the report's or round's title row. A long title gets cut off with "…" to make room.
- Text for Discord is always one message, 2,000 characters at most; it is never split into parts (Daby, 2027-01-01). Write copy text to fit; anything past the limit is cut at a whole line and ends with "…".
- Only list options that exist right now (no results options before a round is played).

## 10. Tables and lists

- Tables open **sorted by their main number, highest first** (DPS, power, points); ties go alphabetically by name.
- **Lanes always go Left, Middle, Right.**
- **Empty states:** when there's no data yet, show a short gray line saying why and what fills it ("No results yet. They show up once the round's screenshots are read."). Never a blank space or a zero that looks real.

## 11. Wording

- Use "anchor," "subs" (not "bench"), "deployed players," "top damage dealers." Don't use "carries."
- "absorbed 1.6x damage vs lane mates," not "soaked."
- "Round plan" (not "message to the officers").

## 12. Copied images (game style)

Agreed with Daby on Dec 29, 2026. Every report image (weekly recap and Expedition results, Season recap, player report card, Trends, DPS by week, Registration, round results) uses this look. It's built to read like an in-game screen on Discord.

**Background**
- Deep navy-to-purple gradient, always dark, with a gold strip across the top.
- No diamond pattern behind the image (removed Dec 29; the ranking cards keep their own faint diamonds).
- A soft purple glow from the top center, slightly darker side edges, and gold and lavender sparkles. Sparkles get thicker further down so long images don't go flat.
- **Sparkles never sit behind bare text** (notes, subtitles, the footer). They only show in the gaps between panels and headings.

**Title and headings**
- The title is white with a dark outline.
- Section headings are plaques: purple fading to clear, a gold left edge, two gold chevrons, then white outlined capitals.
- A round's lane plaque is green when we won the lane and red when we lost it.
- The team names under a lane plaque are small labels with a diamond (gold for us), not full plaques.

**Final ranking (weekly recap)**
- One card per guild, all the same size, styled like the game's ranking screen.
- Each card is two-tone: a darker left panel in the rank's color (1st gold, 2nd blue, 3rd rust, 4th slate) with faint diamonds, and a lighter right panel.
- The left panel holds the place (italic, outlined), a shield in the rank's color, and the MVP rank chevrons in it (three gold for 1st, two silver for 2nd, one bronze for 3rd, a dash for 4th). Two chevrons in a darker shade of the rank run from the card's top edge back behind the shield; the right one is thicker, and the left one is half as thick.
- The right panel has the guild name and Points / Flags / Total Damage pills, each with its icon.
- 1st has a gold glow. **Our guild gets a white border**, no tag.
- We draw our own shields and icons. We never use the game's art (guild banners, icons), because these images are shared.

**Tables**
- Each table sits in its own rounded panel. Rows are separate rounded strips, with column headers in small gold capitals.
- Numbers are bold. A header too wide for its column splits onto two lines.
- **Top 3 medals:** in ranked tables (a "#" column), places 1 to 3 get gold, silver and bronze hex medals.
- Lane results (✓L ✗M ✓R) are green and red L / M / R tiles, and Won / Lost results are colored pills.
- Line charts (Trends, the report card's DPS by round) sit in the same panel as tables.

**Stat tiles and lists**
- Stat rows (Record, Guild Avg DPS…) are tiles with a gold top bar, a small gold label and a big white value.
- Bullet lists (takeaways, round notes) sit in a table-style panel with gold diamond bullets.

**Notes**
- A note's " · " pieces each go on their own line.
- Related notes are split into separate lines, not lumped into one paragraph.
- A rule list (like how MVP points add up) gets an intro line, then one bulleted rule per line.
- A note goes under the table or chart it explains, not above the next one.

**Anchors**
- **⚓ marks only a player who anchored a lane in that round or week**, on screen and in images. Only the Roster and Players tables show the top-5 artifact holders' ⚓, so officers can spot possible anchors.

