# Rune level icons (Dec 18)

`app/rune-icons.webp` + `app/rune-icons.json`: every rune at every level Rare..Legendary+3, as it looks in the
game's inventory. Built from Daby's inventory-grid and rune-popup screenshots (not in the repo; kept in the session).

Pipeline: `extract.py` finds tiles in the grid shots, `label.py` + `digits.py` read rarity and the +N badge,
`group.py` groups identical symbols, `build.py` applies Daby's name corrections and adds the popups,
`sheet.py` makes the icons (a real screenshot when there is one, otherwise the rune's symbol moved onto another
rune's frame at that level) and the check sheets, `sprite.py` packs them for the app.

Mythic and Twinborn aren't captured yet; the card falls back to `rune-icons-flat.jpg` for those.
