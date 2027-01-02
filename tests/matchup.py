import os as _os
HERE = _os.path.dirname(_os.path.abspath(__file__))
APP = _os.path.join(HERE, "..", "app")
FIX = _os.path.join(HERE, "fixtures", "matchup")   # Daby's Nov 24 matchup + Schedule tabs
# Week matchup (Daby 1/1): the week box's Copy menu gives the matchup text and an image styled after the game's screen;
# the new-week reader also keeps each guild's tier and level for it.
import asyncio, threading, http.server, functools, json, base64
from playwright.async_api import async_playwright
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8843), functools.partial(http.server.SimpleHTTPRequestHandler, directory=APP))
srv.RequestHandlerClass.log_message = lambda *a: None
threading.Thread(target=srv.serve_forever, daemon=True).start()
MOCK = open(_os.path.join(HERE, "mock.js")).read()
res = []
def check(n, c, x=""): res.append(bool(c)); print("PASS" if c else "FAIL", n, x)
READ = {"guilds": [{"name": "ArchAcademy", "power": "437.61M", "tier": "Thunderbound Oath II", "level": 80},
                   {"name": "AESIR", "power": "265.24M", "tier": "Thunderbound Oath II", "level": "53"},
                   {"name": "4Horsemen", "power": "119.74M", "tier": "Thunderbound Oath II", "level": None},
                   {"name": "AsDeTrefle", "power": "169.61M", "tier": None, "level": 49}],
        "rounds": [{"n": 1, "opponent": "AESIR", "starts_in": "02d 05h", "other": ["4Horsemen", "AsDeTrefle"]},
                   {"n": 2, "opponent": "4Horsemen", "starts_in": "03d 05h", "other": ["AESIR", "AsDeTrefle"]},
                   {"n": 3, "opponent": "AsDeTrefle", "starts_in": "04d 05h", "other": ["AESIR", "4Horsemen"]}]}
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        errs = []
        c = await b.new_context(viewport={"width": 390, "height": 844}, permissions=["clipboard-read", "clipboard-write"])
        await c.add_init_script("window.__expose = true;" + MOCK + "window.__sampleImpl = async (prompt, opts) => { window.__nwPrompt = prompt; return { text: JSON.stringify(" + json.dumps(READ) + ") }; };")
        pg = await c.new_page(); pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto("http://127.0.0.1:8843/index.html#expedition"); await pg.wait_for_timeout(2500)
        await pg.click("#exp-new-week"); await pg.wait_for_timeout(100)
        await pg.fill("#exp-new-week-box input[aria-label='Week starting']", "2026-12-29")
        await pg.set_input_files("#nw-files", [_os.path.join(FIX, f) for f in ("main.jpg", "r1.jpg", "r2.jpg", "r3.jpg")])
        await pg.click("#exp-new-week-box >> text=Read screenshots"); await pg.wait_for_timeout(500)
        pr = await pg.evaluate("window.__nwPrompt")
        check("the reader asks for each guild's tier and level", "tier (like Thunderbound Oath II)" in pr and '"level":80' in pr, pr[:300])
        await pg.click("#exp-new-week-box >> text=Create week"); await pg.wait_for_timeout(800)
        w = await pg.evaluate("window.__store.get('expedition/2026-12-29')")
        g = {x["guild"]: x for x in (w or {}).get("group", [])}
        check("tier and level saved for the guilds they were read for", g.get("ArchAcademy", {}).get("tier") == "Thunderbound Oath II" and g["ArchAcademy"].get("level") == 80 and g.get("AESIR", {}).get("level") == 53, str(g))
        check("…left out where they weren't read (no blanks saved)", "level" not in g.get("4Horsemen", {}) and "tier" not in g.get("AsDeTrefle", {}), str(g))
        # positions: us on top, Round 1 across from us, Round 2 left, Round 3 right
        mg = await pg.evaluate("window.__matchupGuilds('2026-12-29').map(x => [x.pos, x.name])")
        check("layout: us top, R1 bottom, R2 left, R3 right", mg == [["top", "ArchAcademy"], ["bottom", "AESIR"], ["left", "4Horsemen"], ["right", "AsDeTrefle"]], str(mg))
        txt = await pg.evaluate("window.__weekMatchupText('2026-12-29')")
        check("matchup text: title with the week's dates", txt.split("\n")[0] == "⚔️ **Expedition · Week of Dec 29 – Jan 4** ⚔️", txt.split("\n")[0])
        check("…one line per round with day and opponent", "**R1** · " in txt and "vs **AESIR**" in txt and "vs **4Horsemen**" in txt and "vs **AsDeTrefle**" in txt and txt.count("\n**R") == 3, txt)
        check("…one Discord message", len(txt) <= 2000)
        # the Copy menu in the week box
        await pg.wait_for_selector("#week-matchup-copy", timeout=3000)
        await pg.click("#week-matchup-copy"); await pg.wait_for_timeout(200)
        items = await pg.evaluate("[...document.querySelectorAll('.copylist [role=menuitem]')].map(b=>b.textContent)")
        check("week box: Copy menu with matchup text and image", items == ["Copy matchup text", "Copy matchup image"], str(items))
        await pg.click(".copylist >> text=Copy matchup text"); await pg.wait_for_timeout(300)
        clip = await pg.evaluate("navigator.clipboard.readText()")
        check("…copies the text", clip == txt, clip[:80])
        await pg.click("#week-matchup-copy"); await pg.wait_for_timeout(200)
        await pg.click(".copylist >> text=Copy matchup image"); await pg.wait_for_timeout(1500)
        url = await pg.evaluate("window.__lastImgUrl || ''")
        check("…copies an image drawn by the matchup renderer", url.startswith("data:image/png") and await pg.evaluate("!!(window.__lastImgSpec && window.__lastImgSpec.draw)"))
        wd = await pg.evaluate("window.__drawMatchup('2026-12-29')")
        check("image is 1080×1350", wd[0] == 1080 and wd[1] == 1350, str(wd[:2]))
        open("/tmp/matchup-test.png", "wb").write(base64.b64decode(wd[2].split(",")[1]))
        # no iPhone-only gaps: the renderer never uses the canvas blur filter
        src = open(_os.path.join(APP, "index.html")).read()
        body = src[src.index("function drawMatchup("):src.index("const weekMatchupSpec")]
        import re as _re
        check("no canvas blur filter (iPhone Safari lacks it)", not _re.search(r"\.filter\s*=", body))
        check("no game art: no images loaded into the drawing", "drawImage(new Image" not in body and ".src =" not in body)
        check("no page errors", not errs, str(errs[:3]))
        await b.close()
    print(f"{sum(res)} / {len(res)}")
asyncio.run(main())
