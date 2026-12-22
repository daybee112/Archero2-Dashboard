# Season recap (Daby 12/21): tier ladder (chart over one chip per week), officer corrections, lists, copy, phone fit
import os as _os
HERE = _os.path.dirname(_os.path.abspath(__file__))
APP = _os.path.join(HERE, "..", "app")
import asyncio, threading, http.server, functools, json
from playwright.async_api import async_playwright
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8794), functools.partial(http.server.SimpleHTTPRequestHandler, directory=APP))
srv.RequestHandlerClass.log_message = lambda *a: None
threading.Thread(target=srv.serve_forever, daemon=True).start()
MOCK = open(_os.path.join(HERE, "mock.js")).read(); res = []
def check(n, c, x=""): res.append(bool(c)); print("PASS" if c else "FAIL", n, x)
async def page(b, seed, vw=(1280, 900)):
    ctx = await b.new_context(viewport={"width": vw[0], "height": vw[1]}, permissions=["clipboard-read", "clipboard-write"])
    await ctx.add_init_script("window.__expose = true; window.__preseed = " + json.dumps(seed) + ";" + MOCK)
    pg = await ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    await pg.goto("http://127.0.0.1:8794/index.html#reports"); await pg.wait_for_timeout(2500)
    return pg, errs
L = lambda **d: {"reports/ladder-5": {"kind": "ladder", "season": 5, "v": 1, "places": {}, "totals": {}, "totalsEdited": {}, **d}}
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        # rules
        pg, errs = await page(b, {})
        r = await pg.evaluate("[1255,1350,1199,900,650,250,100].map(window.__tierOf)")
        check("tiers by points", r == ["Dragonbound Glory", "Starbound Eternity", "Thunderbound Oath", "Thunderbound Oath", "Firebound Soul", "Woodbound Pact", "Woodbound Pact"], str(r))
        r = await pg.evaluate("[1285,1150,1050,950,850,750,650,550].map(window.__seasonReset)")
        check("season reset table", r == [1000, 950, 850, 750, 650, 600, 550, 550], str(r))
        r = await pg.evaluate("[0,1,3,4,6,9,10,30].map(window.__seasonThreshold)")
        check("smooth threshold: half the guild's rounds, at most 5", r == [1, 1, 2, 2, 3, 5, 5, 5], str(r))
        # no points entered: placements only, the ladder asks for points
        l = await pg.evaluate("window.__seasonLadder(5)")
        check("without points: recorded placements, no points", [c["place"] for c in l["chips"][4:7]] == [3, 2, 1] and l["start"] is None and all(c["delta"] is None for c in l["chips"]), str(l["chips"][4:7]))
        await pg.click("#rep-sub button[data-rep=season]"); await pg.wait_for_timeout(600)
        check("the badge asks for tier points", "Add your tier points" in await pg.inner_text("#season-ladder"))
        # all placements known (officer filled weeks 1-4): points add up week by week, in the tier of the moment
        pg, errs2 = await page(b, L(start=1000, places={"1": 1, "2": 2, "3": 3, "4": 4})); errs += errs2
        l = await pg.evaluate("window.__seasonLadder(5)")
        aft = [c["after"] for c in l["chips"][:7]]
        check("Thunderbound points: +50 +35 +10 −15, then 3rd +10, 2nd +35, 1st +50", aft == [1050, 1085, 1095, 1080, 1090, 1125, 1175] and l["current"] == 1175, str(aft))
        check("weeks 1-4 marked as corrected by an officer, week 12 still to play", all(c["how"] == "edited" for c in l["chips"][:4]) and l["chips"][11]["how"] == "upcoming", str([c["how"] for c in l["chips"]]))
        # win streak: three 1sts in a row in Thunderbound = +50, +55, +60
        pg, e3 = await page(b, L(start=1000, places={"1": 1, "2": 1, "3": 1, "4": 2})); errs += e3
        l = await pg.evaluate("window.__seasonLadder(5)")
        check("win streak bonus +5 then +10 in Thunderbound", [c["delta"] for c in l["chips"][:3]] == [50, 55, 60], str([c["delta"] for c in l["chips"][:3]]))
        # a missing week worked out from the totals: week 4 must have been a 4th
        pg, e4 = await page(b, L(start=1000, places={"1": 1, "2": 2, "3": 3}, totals={"7": 1175})); errs += e4
        l = await pg.evaluate("window.__seasonLadder(5)")
        c4 = l["chips"][3]
        check("an unrecorded week is worked out when only one placement fits (marked *)", c4["place"] == 4 and c4["how"] == "worked out" and c4["delta"] == -15, str(c4))
        await pg.click("#rep-sub button[data-rep=season]"); await pg.wait_for_timeout(600)
        chips = await pg.eval_on_selector_all("#season-ladder .ladchip", "c=>c.map(x=>x.innerText.replace(/\\n/g,' '))")
        check("12 chips: week, placement, tier points", len(chips) == 12 and chips[3] == "W4 4th* −15" and chips[6] == "W7 1st +50" and chips[11] == "W12 · ·", str(chips))
        check("badge shows tier and points", "Thunderbound Oath" in await pg.inner_text("#season-ladder .tierbadge") and "1000 → 1175" in await pg.inner_text("#season-ladder .tierbadge"))
        check("the chart has a dot per known total plus the start", await pg.locator("#season-ladder .laddot").count() == 8)
        tl = await pg.eval_on_selector_all("#season-ladder .tierlab", "l=>l.map(x=>x.textContent)")
        check("dotted lines: the current tier's floor and the next tier up", tl == ["900 Thunderbound", "1200 Dragonbound"], str(tl))
        await pg.click("#rep-season2"); opts = await pg.eval_on_selector_all(".picklist [role=option]", "l=>l.map(x=>[x.textContent, x.getAttribute('aria-selected'), getComputedStyle(x).whiteSpace])")
        check("season picker: our own list, the current season ticked, one line each", opts and opts[0][0] == "✓ Season 5 · Oct 6–Dec 28" and opts[0][1] == "true" and opts[0][2] == "nowrap", str(opts))
        await pg.keyboard.press("Escape"); check("Escape closes the picker", await pg.locator(".picklist").count() == 0)
        # points that can't add up
        pg, e5 = await page(b, L(start=1000, places={"1": 1, "2": 1, "3": 1, "4": 1}, totals={"7": 1000})); errs += e5
        l = await pg.evaluate("window.__seasonLadder(5)")
        check("points that don't add up are flagged, not guessed", l["conflict"] and all(c["delta"] is None for c in l["chips"][4:7]), str(l["conflict"]))
        # the page: sections, threshold in headings, copy menu, takeaways
        pg, e6 = await page(b, L(start=1000)); errs += e6
        await pg.click("#rep-sub button[data-rep=season]"); await pg.wait_for_timeout(800)
        head = await pg.inner_text("#season-head")
        check("title and season range", "Season so far" in head and "Season 5" in head and "Oct 6–Dec 28" in head and "Weeks 5–7 on record" in head, head)
        S = await pg.evaluate("window.__buildSeason(5)")
        check("lists count rounds by the smooth threshold (9 rounds → 5+)", S["thr"] == 5 and S["rounds"] == 9, f'{S["thr"]} {S["rounds"]}')
        h = await pg.inner_text("#season-top-h")
        check("the threshold is in the heading", "5+ rounds" in h.lower(), h)
        for sid in ["season-kpis", "season-mvps", "season-top", "season-tanks", "season-best", "season-opp", "season-takeaways"]:
            check(f"section #{sid}", await pg.locator("#" + sid).count() == 1)
        bp = await pg.eval_on_selector_all("#season-best .reprow span:first-child", "s=>s.map(x=>x.innerText.split(' · ')[0].replace(/^\\d+\\. /,''))")
        check("best rounds: each player once", len(bp) == len(set(bp)) and len(bp) >= 3, str(bp))
        check("…the .xlsx keeps the top 10 rounds", len(S["bestAll"]) >= len(S["best"]) and S["bestAll"][0]["dps"] == S["best"][0]["dps"], "")
        opp = await pg.eval_on_selector_all("#season-opp .reprow", "r=>r.map(x=>x.innerText.replace(/\\n/g,' | '))")
        check("record vs each opponent", len(opp) >= 3 and any("Happiness" in x for x in opp), str(opp[:3]))
        await pg.click("#season-copy"); items = await pg.eval_on_selector_all(".copylist [role=menuitem]", "l=>l.map(x=>x.textContent)")
        check("Copy ▾: text and image", items[0].startswith("Copy text") and items[-1] == "Copy image", str(items))
        await pg.click(".copylist [role=menuitem] >> nth=0"); clip = await pg.evaluate("navigator.clipboard.readText()")
        check("Discord text: season, tier, chips", clip.startswith("🏆 **SEASON 5 SO FAR**") and "W5 3rd" in clip and "W7 1st" in clip, clip[:200])
        await pg.click("#season-copy"); await pg.click(".copylist [role=menuitem]:text-is('Copy image')"); await pg.wait_for_timeout(1200)
        sp = await pg.evaluate("(()=>{const s=window.__lastImgSpec; return {t:s.title, lad:!!s.sections[0].ladder, n:s.sections[0].ladder.chips.length}})()")
        check("Copy image: title and the ladder", "Season 5" in sp["t"] and sp["lad"] and sp["n"] == 12, str(sp))
        # officer correction: saved and logged
        await pg.click("#season-ladder-edit summary"); await pg.wait_for_timeout(200)
        await pg.select_option("#season-ladder-edit select[aria-label='Week 4 placement']", "2"); await pg.click("#season-ladder-edit button:has-text('Save corrections')"); await pg.wait_for_timeout(600)
        doc = await pg.evaluate("JSON.stringify(window.__store.get('reports/ladder-5'))")
        check("Correct points saves the placement", doc and '"4":2' in doc.replace(" ", ""), str(doc)[:200])
        await pg.wait_for_timeout(800)
        log = await pg.evaluate("JSON.stringify([...window.__store.entries ? window.__store.entries() : []].filter(([k]) => k.startsWith('audit/')))")
        check("…and logs it", "ladder corrected" in (log or "") and "Week 4 placement" in (log or ""), (log or "")[:160])
        # phone: no sideways page scroll; the chips scroll inside their own box
        pg, e7 = await page(b, L(start=1000), (390, 844)); errs += e7
        await pg.click("#rep-sub button[data-rep=season]"); await pg.wait_for_timeout(800)
        sw = await pg.evaluate("[document.documentElement.scrollWidth, document.documentElement.clientWidth, document.querySelector('#season-ladder .ladscroll').scrollWidth > document.querySelector('#season-ladder .ladscroll').clientWidth, getComputedStyle(document.querySelector('#season-ladder .ladchip .lw')).fontSize]")
        check("phone: page fits, ladder scrolls in its box, 13px chip text", sw[0] <= sw[1] and sw[2] and float(sw[3][:-2]) >= 13, str(sw))
        check("no page errors", not errs, str(errs[:2]))
        await b.close()
    print(f"{sum(res)} / {len(res)}")
asyncio.run(main())
