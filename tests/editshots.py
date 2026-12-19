import os as _os
HERE = _os.path.dirname(_os.path.abspath(__file__))
APP = _os.path.join(HERE, "..", "app")
GEAR = _os.path.join(HERE, "..", "tools", "gear")          # Daby's full-size preset screenshots (Nov 25)
FX = _os.path.join(HERE, "fixtures")
# Build card (Dec 18): pick a build (Expedition preset or Main build) and fill it from 1-2 screenshots; it saves straight away.
# Officers save to the roster, members save their own builds through their own record. The Edit form is stats only now.
import asyncio, threading, http.server, functools, json
from playwright.async_api import async_playwright
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8817), functools.partial(http.server.SimpleHTTPRequestHandler, directory=APP))
threading.Thread(target=srv.serve_forever, daemon=True).start()
MOCK = open(_os.path.join(HERE, "mock.js")).read()
res = []
def check(n, c, x=""): res.append(c); print("PASS" if c else "FAIL", n, x)
def sample(answers):
    return "window.__script = " + json.dumps(answers) + """;
window.__sampleImpl = async (prompt, opts) => { const nums = (prompt.match(/screens ([\\d, ]+), in this order/) || [])[1].split(',').map(x => +x.trim());
  return { text: JSON.stringify({ screens: nums.map(i => ({ i, ...(window.__script[i] || { type: 'other' }) })) }) }; };"""
PRE = lambda c: {"type": "preset", "chars": c, "behavior": {"range": "Long", "movement": "Balanced"}}
val = lambda pg, i: pg.evaluate(f"document.getElementById('{i}') ? document.getElementById('{i}').value : null")
cls = lambda pg, i: pg.evaluate(f"document.getElementById('{i}') ? document.getElementById('{i}').className : ''")
async def open_member(pg, who):
    await pg.fill("#roster-search", who); await pg.wait_for_timeout(200); await pg.click("#roster-body tr:first-child"); await pg.wait_for_timeout(400)
async def read(pg, files, build="exp"):
    if await pg.input_value("#mp-build") != build: await pg.select_option("#mp-build", build); await pg.wait_for_timeout(200)
    if not await pg.locator("#mp-shots").count(): await pg.click("#mp-shots-toggle"); await pg.wait_for_timeout(150)
    for k, f in enumerate(files): await pg.set_input_files(f"#mp-shot{k + 1}", f)
    await pg.click("#mp-shot-read")
    await pg.wait_for_function("/Filled|Couldn't|doesn't look|went wrong|Pick a/.test((document.getElementById('mp-shot-status')||{}).textContent||'')", timeout=120000)
    return await pg.inner_text("#mp-shot-status")
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        errs = []
        # ---- officer: Gaga94's Expedition preset from his preset screenshot ----
        c = await b.new_context(viewport={"width": 390, "height": 844}); await c.add_init_script("window.__expose = true;" + MOCK + sample({"1": PRE(["Helix", "Hela", "Thor"])}))
        pg = await c.new_page(); pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto("http://127.0.0.1:8817/index.html#roster"); await pg.wait_for_timeout(2500)
        await open_member(pg, "gaga94")
        check("the old standalone button is gone", await pg.locator("#btn-preset-shot").count() == 0)
        await pg.click("#member-panel button:text-is('Edit stats')"); await pg.wait_for_timeout(300)
        check("Edit stats has no build fields or screenshot box", await pg.locator("#member-panel .bseg, #me-shots").count() == 0)
        check("the usual edit fields are still there", all([await pg.is_visible(f"#{i}") for i in ("me-rank", "me-power", "me-myth", "me-notes")]))
        await pg.click("#member-panel button:text-is('Cancel')"); await pg.wait_for_timeout(300)
        before_w = json.dumps(((await pg.evaluate("window.__memberGet('m-gaga94')") or {}).get("preset") or {}).get("gear", {}).get("weapon"))
        st = await read(pg, [_os.path.join(GEAR, "preset-gaga94.png")])
        check("read the preset screenshot, saved straight away", st.startswith("Filled") and "Saved" in st, st)
        await pg.wait_for_timeout(1500)
        d = await pg.evaluate("window.__store.get('roster/m-gaga94')") or {}
        pr = d.get("preset", {}); g = pr.get("gear") or {}
        check("characters from Claude", [x and x.get("name") for x in pr.get("chars", [])] == ["Helix", "Hela", "Thor"], str(pr.get("chars")))
        check("mystling matched on the device", (pr.get("mystling") or {}).get("name") == "Egg Demon", str(pr.get("mystling")))
        check("gear matched: helmet Dragoon Mythic+3, amulet Griffin Mythic+2", [g.get("helmet", {}).get("set"), g.get("helmet", {}).get("q"), g.get("amulet", {}).get("set"), g.get("amulet", {}).get("q")] == ["Dragoon", "Mythic+3", "Griffin", "Mythic+2"], json.dumps(g)[:200])
        check("weapon off the screenshot: kept what was there", json.dumps(g.get("weapon")) == before_w, f"{before_w} -> {g.get('weapon')}")
        check("range and movement", [(pr.get("behavior") or {}).get(k) for k in ("range", "movement")] == ["Long", "Balanced"])
        check("fits a phone (no sideways scroll)", await pg.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"))
        check("source is a preset screenshot", d.get("presetSrc") == "preset screenshot")
        acts = await pg.evaluate("JSON.stringify([...window.__store.entries()].filter(([k]) => k.startsWith('audit/')))")
        check("in the Activity log, marked from screenshots", "Gaga94: Expedition preset filled from screenshots" in acts)
        # ---- officer: a main build from the profile's Gear tab and Runes tab ----
        st = await read(pg, [_os.path.join(FX, "gear", "profile-oracle.png"), _os.path.join(FX, "runes", "profile-daybee-small.jpg")], "main")
        check("main build: read the Gear and Runes tabs", st.startswith("Filled"), st)
        await pg.wait_for_timeout(1500)
        d = await pg.evaluate("window.__store.get('roster/m-gaga94')") or {}
        mb = d.get("mainBuild") or {}
        check("main build: gear from the Gear tab (all Oracle)", all((mb.get("gear") or {}).get(s, {}).get("set") == "Oracle" for s in ("weapon", "armor", "ring", "helmet", "amulet", "boots")), json.dumps(mb.get("gear"))[:200])
        ru = mb.get("runes") or {}
        check("main build: runes from the Runes tab", (ru.get("enhancement") or [{}])[0].get("name") == "Sprite Multishot" and "Lucky Shadow" in [x.get("name") for x in ru.get("blessing") or []], json.dumps(ru)[:200])
        check("main build saved, Expedition preset left alone", (d.get("preset", {}).get("gear") or {}).get("helmet", {}).get("set") == "Dragoon" and mb.get("src") == "profile screenshots", json.dumps(mb)[:160])
        # ---- turned away: a Team Info screen as a preset ----
        await pg.evaluate("window.__script = { 1: { type: 'other' } }")
        st = await read(pg, [_os.path.join(FX, "gear", "profile-oracle.png")], "exp")
        check("a non-preset screenshot is turned away for the Expedition preset", "doesn't look like a preset" in st or "Couldn't find a preset" in st, st)
        await c.close()
        # ---- member, linked to Shoex: fills their own main build ----
        mc = await b.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
        await mc.add_init_script("window.__member = true; window.__expose = true;" + MOCK + sample({"1": PRE(["Phynx", "Cleo", "Thor"])}))
        mp = await mc.new_page(); mp.on("pageerror", lambda e: errs.append(str(e)))
        await mp.goto("http://127.0.0.1:8817/index.html#roster"); await mp.wait_for_timeout(2500)
        await open_member(mp, "shoex"); await mp.click("text=This is me: link to my account"); await mp.wait_for_timeout(600)
        check("member: their own card is editable, no Edit button", await mp.locator("#mp-buildcard button.btile").count() > 0 and await mp.locator("#member-panel button:text-is('Edit stats')").count() == 0)
        st = await read(mp, [_os.path.join(FX, "gear", "profile-oracle.png")], "main")
        check("member: main build gear read", st.startswith("Filled"), st)
        await mp.wait_for_timeout(3000)
        sub = await mp.evaluate("window.__store.get('presets/u-member') || null") or {}
        check("member: main build saved to their own record", (sub.get("mainBuild") or {}).get("gear", {}).get("weapon", {}).get("set") == "Oracle" and sub.get("memberId") == "m-shoex", json.dumps(sub)[:200])
        check("member: the shared roster isn't written", not await mp.evaluate("!!window.__store.get('roster/m-shoex')"))
        log = await mp.evaluate("JSON.stringify([...window.__store.entries()].filter(([k]) => k.startsWith('presets/u-member')))")
        check("member: logged as updated own main build", "updated own main build" in log, log[-200:])
        await mp.wait_for_timeout(800)
        got = await mp.evaluate("((window.__memberGet('m-shoex') || {}).mainBuild || {}).src || null")
        check("member: the roster picks up their new main build", got == "profile screenshots", str(got))
        check("no page errors", not errs, str(errs[:3]))
        await b.close()
    print(f"{sum(res)} / {len(res)}")
asyncio.run(main())
