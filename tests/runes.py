import os as _os
HERE = _os.path.dirname(_os.path.abspath(__file__))
APP = _os.path.join(HERE, "..", "app")
FIX = _os.path.join(HERE, "fixtures", "runes")
# Rune icons matched on the device by their symbol alone against rune-glyphs.png (Dec 18). Expected names checked by eye against the screenshots
# There's no sprite rule any more: Healing Sprite is told from Melee Sprite by its heart. Meteor Split, Potion Spring and Orbital Orb identified from his popups.
import asyncio, threading, http.server, functools, base64
from playwright.async_api import async_playwright
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8798), functools.partial(http.server.SimpleHTTPRequestHandler, directory=APP))
threading.Thread(target=srv.serve_forever, daemon=True).start()
MOCK = open(_os.path.join(HERE, "mock.js")).read()
res = []
def check(n, c, x=""): res.append(c); print("PASS" if c else "FAIL", n, x)
EXPECT = {
  # Dec 18 preset video: a lone sprite with its heart (Healing), and both sprites side by side (heart checked by eye)
  "video-dec18-lone-healing.jpg": ("preset", ["Sawblade Circle", "Sharp Arrow", "Dragonflight Sword", "Spin SPD Up", "Guardian", "Revive", "Pulsing Orb", "Orbital Orb", "Arrow of Echoes",
                                              "Ring of Agony", "Circle", "Healing Sprite", "Sword of Time"]),
  "video-dec18-both-sprites.jpg": ("preset", ["Sharp Arrow", "Potion Magnet", "Sprite Link", "Sprite Multishot", "Revive", "Lucky Shadow", "Meteor Split", "Arrow of Echoes", "Sprite's Awe",
                                              "Melee Sprite", "Arrow Rain", "Healing Sprite", "Star of Fury"]),
  "preset-hago26.png": ("preset", ["Sharp Arrow", "Giant Meteor", "Sprite Link", "Sprite Multishot", "Revive", "Lucky Shadow", "Arrow of Echoes", "Sprite's Awe", "Meteor Split",
                                   "Melee Sprite", "Arrow Rain", "Healing Sprite", "Star of Fury"]),
  "preset-silverscope.png": ("preset", ["Frostshock Seal", "Sharp Arrow", "Sawblade Circle", "Spin SPD Up", "Revive", "Guardian", "Arrow of Echoes", "Pulsing Orb", "Elemental Crit",
                                        "Frostshock Touch", "Arrow Rain", "Ring of Agony", "Circle"]),
  "profile-daybee-small.jpg": ("profile", ["Sprite Multishot", "Sprite Link", "Sharp Arrow", "Flamenox Seal", "Revive", "Lucky Shadow", "Sprite Assist", "Sprite's Awe", "Arrow of Echoes",
                                           "Melee Sprite", "Healing Sprite", "Arrow Rain", "Flamenox Touch"]),
  # other players' profiles from the pilot video (blue window, character and glow in front of some runes); not used as references
  "profile-video-12.jpg": ("profile", ["Dragonflight Sword", "Sawblade Circle", "Potion Magnet", "Spin SPD Up", "Revive", "Lucky Shadow", "Pulsing Orb", "Orbital Orb", "Swordstrike Aerie",
                                       "Circle", "Ring of Agony", "Sword of Time", "Arrow Rain"]),
  "profile-video-27.jpg": ("profile", ["Sharp Arrow", "Frostshock Seal", "Potion Magnet", "Flamenox Seal", "Revive", "Lucky Shadow", "Arrow of Echoes", "Elemental Crit", "Sprite's Awe",
                                       "Healing Sprite", "Arrow Rain", "Flamenox Touch", "Frostshock Touch"]),
  "profile-video-35.jpg": ("profile", ["Sharp Arrow", "Sprite Link", "Potion Magnet", "Sprite Multishot", "Intelligence", "Rabbit's Foot", "Arrow of Echoes", "Sprite's Awe", "Sprite Assist",
                                       "Arrow Rain", "Ring of Agony", "Melee Sprite", "Healing Sprite"]),
  "profile-video-45.jpg": ("profile", ["Sharp Arrow", "Potion Magnet", "Frostshock Seal", "Sprite Multishot", "Revive", "Guardian", "Potion Spring", "Sprite's Awe", "Arrow of Echoes",
                                       "Arrow Rain", "Melee Sprite", "Frostshock Touch", "Healing Sprite"]),
}
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        errs = []
        c = await b.new_context(); await c.add_init_script("window.__expose = true;" + MOCK)
        pg = await c.new_page(); pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto("http://127.0.0.1:8798/index.html#roster"); await pg.wait_for_timeout(2500)
        for f, (layout, names) in EXPECT.items():
            data = base64.b64encode(open(_os.path.join(FIX, f), "rb").read()).decode()
            r = await pg.evaluate("async (b64) => { const bin = Uint8Array.from(atob(b64), c => c.charCodeAt(0)); return await window.__readRunes(new Blob([bin])); }", data)
            got = [s["name"] for s in r["slots"]] if r else []
            check(f"{f}: layout {layout}", r and r["layout"] == layout)
            wrong = [(e, g) for e, g in zip(names, got) if g is not None and g != e]
            check(f"{f}: no wrong names", not wrong, str(wrong))
            known = sum(1 for e, g in zip(names, got) if g is not None and g == e)
            need = 10 if f.startswith("profile-video") else 11
            check(f"{f}: at least {need} of 13 read", known >= need, f"{known} read; blanks at {[i for i, g in enumerate(got) if g is None]}")
            if f == "preset-hago26.png":
                check("Mythic tier from the red frame (Sharp Arrow, Arrow Rain)", r["slots"][0]["q"] == "Mythic" and r["slots"][10]["q"] == "Mythic", str([s["q"] for s in r["slots"]]))
        # Dec 16 (Daby's 제왕요정 profile video): Star of Time / Sword of Time / Sprite Link were missed and magenta Epic frames
        # read as Mythic. Names and tiers checked by eye against the rings; None = empty slot. E = the slots that are Epic.
        DEC16 = {
          "profile-dec16-cherry.jpg": (["Sharp Arrow", "Flamenox Seal", "Frostshock Seal", "Ricochet Strike", "Revive", "Lucky Shadow", "Arrow of Echoes", "Sword Strike Split", None,
                                        "Arrow Rain", "Ring of Agony", "Sword of Time", "Strike Potion"], {4, 7}),
          "profile-dec16-chunu.jpg": (["Rootguard", "Sprite Multishot", "Sharp Arrow", "Sprite Link", "Guardian", "Revive", "Arrow of Echoes", None, None,
                                       "Flamenox Touch", "Ring of Agony", "Healing Sprite", "Arrow Rain"], {5}),
          "profile-dec16-dongne.jpg": (["Potion Magnet", "Sawblade Circle", "Flamenox Seal", "Sharp Arrow", "Guardian", "Revive", "Arrow of Echoes", "Sword Strike Split", None,
                                        "Star of Time", "Star of Fury", "Sword of Time", "Healing Sprite"], {7}),
          "profile-dec16-geuge.jpg": (["Sprite Multishot", "Sprite Link", "Dragonflight Sword", "Sharp Arrow", "Rabbit's Foot", "Revive", "Sprite's Awe", "Arrow of Echoes", None,
                                       "Melee Sprite", "Ring of Agony", "Star of Fury", "Healing Sprite"], {6, 7}),
        }
        for f, (names, epic) in DEC16.items():
            data = base64.b64encode(open(_os.path.join(FIX, f), "rb").read()).decode()
            r = await pg.evaluate("async (b64) => { const bin = Uint8Array.from(atob(b64), c => c.charCodeAt(0)); return await window.__readRunes(new Blob([bin])); }", data)
            got = [s["name"] for s in r["slots"]] if r else []
            check(f"{f}: all 13 slots exactly right", got == names, str([(e, g) for e, g in zip(names, got) if e != g]))
            tiers = [s["q"] for s in r["slots"]] if r else []
            check(f"{f}: Epic runes read as Epic, nothing Mythic", all(tiers[k] == "Epic" for k in epic) and "Mythic" not in tiers, str(tiers))
        # 그게그게 at the reader's still size (1568 px tall): one frame's Epic Arrow of Echoes (gold Epic +N rim, red glow) once
        # read as Mythic, and the vote kept the highest tier; the empty third etched slot wasn't empty in one frame.
        gg = []
        for t in ("46.0", "46.5", "47.0"):
            data = base64.b64encode(open(_os.path.join(FIX, f"geuge-small-{t}.jpg"), "rb").read()).decode()
            gg.append(await pg.evaluate("async (b64) => { const bin = Uint8Array.from(atob(b64), c => c.charCodeAt(0)); return await window.__readRunes(new Blob([bin])); }", data))
        check("그게그게 small frames: no rune read as Mythic", all(s["q"] != "Mythic" for r in gg for s in r["slots"]), str([[s["q"] for s in r["slots"]] for r in gg]))
        gv = await pg.evaluate("(r) => window.__voteRunes(r)", gg)
        check("그게그게 vote: Sprite's Awe and Arrow of Echoes Epic", (gv[6]["name"], gv[6]["q"], gv[7]["name"], gv[7]["q"]) == ("Sprite's Awe", "Epic", "Arrow of Echoes", "Epic"), str(gv[6:9]))
        check("그게그게 vote: the empty third etched slot is empty, not unsure", gv[8]["name"] is None and gv[8]["empty"] is True, str(gv[8]))
        mix = await pg.evaluate("""() => window.__voteRunes([0, 1, 2].map(i => ({ slots: [{ type: 'etched', name: 'Arrow of Echoes', q: i === 2 ? 'Mythic' : 'Epic' }] })))""")
        check("vote: quality is what most frames saw (2 Epic + 1 Mythic -> Epic)", mix[0]["q"] == "Epic", str(mix[0]))
        # several frames of one pause (MuffinKnight, Nov 23 video): Revive is behind the character in the first frame only
        reads = []
        for f in ("muffin-pause-a.jpg", "muffin-pause-b.jpg", "muffin-pause-c.jpg"):
            data = base64.b64encode(open(_os.path.join(FIX, f), "rb").read()).decode()
            reads.append(await pg.evaluate("async (b64) => { const bin = Uint8Array.from(atob(b64), c => c.charCodeAt(0)); return await window.__readRunes(new Blob([bin])); }", data))
        # since the Dec 16 profile padding, even the first frame reads the half-hidden Revive; voting still has to keep it
        check("first frame reads the half-hidden Revive (or leaves it blank), never something else", reads[0]["slots"][5]["name"] in (None, "Revive"), str(reads[0]["slots"][5]))
        voted = await pg.evaluate("(r) => window.__voteRunes(r)", reads)
        check("voting across the pause keeps Revive", voted[5]["name"] == "Revive", str(voted[5]))
        check("voting keeps all 13 MuffinKnight runes, each once", sum(1 for s in voted if s["name"]) == 13 and len({(s["type"], s["name"]) for s in voted if s["name"]}) == 13, str([s["name"] for s in voted]))
        check("no page errors", not errs, str(errs[:3]))
        await b.close()
    print(f"{sum(res)} / {len(res)}")
asyncio.run(main())
