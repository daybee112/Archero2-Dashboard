import os as _os
HERE = _os.path.dirname(_os.path.abspath(__file__))
APP = _os.path.join(HERE, "..", "app")
# Player details build card (Dec 18): Expedition preset / Main build picker, in-game Preset layout, edit by tapping a tile.
import asyncio, threading, http.server, functools, json
from playwright.async_api import async_playwright
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8784), functools.partial(http.server.SimpleHTTPRequestHandler, directory=APP))
threading.Thread(target=srv.serve_forever, daemon=True).start()
MOCK = open(_os.path.join(HERE, "mock.js")).read(); res = []
def check(n, c, x=""): res.append(c); print("PASS" if c else "FAIL", n, x)
async def page(b, member=False, seed=""):
    ctx = await b.new_context(viewport={"width": 390, "height": 900}); await ctx.add_init_script(("window.__member = true;" if member else "") + MOCK)
    if seed: await ctx.add_init_script(seed)
    pg = await ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    await pg.goto("http://127.0.0.1:8784/index.html#roster"); await pg.wait_for_timeout(1500)
    return pg, errs
OPEN = lambda n: f"[...document.querySelectorAll('#roster-body tr')].find(r=>r.querySelector('b')?.innerText.trim()==='{n}').querySelector('b').click()"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg, errs = await page(b)
        await pg.evaluate(OPEN("Hago26")); await pg.wait_for_timeout(600)
        check("card shows, opens on the Expedition preset", await pg.locator("#mp-buildcard").count() == 1 and await pg.input_value("#mp-build") == "exp")
        top = await pg.eval_on_selector_all("#mp-buildcard .btop .bk", "s=>s.map(x=>x.innerText.toLowerCase())")
        check("top row: deployed, resonance 1, resonance 2, mystling", top == ["deployed", "resonance 1", "resonance 2", "mystling"], str(top))
        cols = await pg.eval_on_selector_all("#mp-buildcard .bgcol", "c=>c.map(x=>[...x.querySelectorAll('.bk')].map(k=>k.innerText.toLowerCase()))")
        check("gear: weapon, amulet, ring left; helmet, armor, boots right", cols == [["weapon", "amulet", "ring"], ["helmet", "armor", "boots"]], str(cols))
        rc = await pg.eval_on_selector_all("#mp-buildcard .brcol", "c=>c.map(x=>[...x.querySelectorAll('.bct')].map(k=>k.innerText.toLowerCase()))")
        check("runes: enhancement | blessing over etched | ability, each in a column", rc == [["enhancement"], ["blessing", "etched"], ["ability"]], str(rc))
        n = await pg.eval_on_selector_all("#mp-buildcard .brcol", "c=>c.map(x=>x.querySelectorAll('.brune').length)")
        check("4 enhancement, 2+3, 4 ability slots", n == [4, 5, 4], str(n))
        await pg.select_option("#mp-build", "main"); await pg.wait_for_timeout(300)
        check("picker switches to the main build", await pg.input_value("#mp-build") == "main" and "lowest it can be" in await pg.inner_text("#mp-buildcard"))
        await pg.select_option("#mp-build", "exp"); await pg.wait_for_timeout(300)
        # officer edits a gear quality inline: saved, logged, and the tile flashes green
        await pg.click("#mp-buildcard .bgear >> nth=0"); await pg.wait_for_timeout(200)
        sels = pg.locator("#mp-buildcard .btile.editing select")
        check("tapping a gear tile opens set + quality right there", await sels.count() == 2)
        await sels.nth(1).select_option("Mythic+3"); await pg.wait_for_timeout(600)
        saved = await pg.evaluate("JSON.stringify(window.__store.get('roster/m-hago26')?.preset?.gear?.weapon)")
        check("saved straight away", saved and "Mythic+3" in saved, saved)
        log = await pg.evaluate("JSON.stringify([...window.__store.entries()].filter(([k])=>k.startsWith('audit/')).flatMap(([k,v])=>v.events||[]).slice(-1))")
        check("logged in the Activity log", "Hago26" in log and "Weapon" in log, log[:200])
        check("the edited tile flashes green", await pg.locator("#mp-buildcard .btile.saved").count() >= 1)
        await pg.click("#mp-buildcard .btile.editing .linkbtn"); await pg.wait_for_timeout(200)
        check("Done closes the editor", await pg.locator("#mp-buildcard .btile.editing").count() == 0)
        # a rune
        await pg.click("#mp-buildcard .brcol >> nth=0 >> .brune >> nth=1"); await pg.wait_for_timeout(200)
        await pg.locator("#mp-buildcard .btile.editing select").nth(0).select_option("Giant Meteor"); await pg.wait_for_timeout(600)
        en = await pg.evaluate("JSON.stringify(window.__store.get('roster/m-hago26')?.preset?.runes?.enhancement)")
        check("rune changed inline", "Giant Meteor" in (en or ""), en)
        wid = await pg.evaluate("document.documentElement.scrollWidth")
        check("fits a phone", wid <= 392, str(wid))
        check("no page errors (officer)", not errs, str(errs[:2]))
        # member: read-only on someone else, editable on their own
        mp, merr = await page(b, member=True)
        await mp.evaluate(OPEN("Hago26")); await mp.wait_for_timeout(500)
        check("member: someone else's card is read-only", await mp.locator("#mp-buildcard button.btile").count() == 0)
        check("no page errors (member)", not merr, str(merr[:2]))
        await b.close()
    print(f"{sum(res)} / {len(res)}")
asyncio.run(main())
