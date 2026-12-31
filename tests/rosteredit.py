import os as _os
HERE = _os.path.dirname(_os.path.abspath(__file__))
APP = _os.path.join(HERE, "..", "app")
import asyncio, threading, http.server, functools, json
from playwright.async_api import async_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8791), functools.partial(Q, directory=APP))
threading.Thread(target=srv.serve_forever, daemon=True).start()
MOCK = open(_os.path.join(HERE, "mock.js")).read(); res = []
def check(n, c, x=""): res.append(c); print("PASS" if c else "FAIL", n, x)
GET = lambda id: f"JSON.stringify(window.__store.get('roster/{id}')||null)"

# Roster edit mode (Daby 12/30): the table turns into inline controls that save as you change them
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        c = await b.new_context(viewport={"width": 1300, "height": 900}); await c.add_init_script(MOCK); pg = await c.new_page(); errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto("http://127.0.0.1:8791/index.html#roster"); await pg.wait_for_timeout(1500)
        check("officers get an Edit roster button", await pg.locator("#btn-roster-edit").is_visible())
        await pg.click("#btn-roster-edit"); await pg.wait_for_timeout(500)
        check("edit mode swaps the table for the editor", await pg.locator("#re-table").is_visible() and await pg.locator("#roster-wrap").is_hidden())
        n = await pg.locator("#re-table tbody tr").count()
        check("one row per player shown", n >= 30, str(n))
        await pg.fill("#roster-search", "hago26"); await pg.wait_for_timeout(400)
        row = pg.locator("#re-table tbody tr[data-id='m-hago26']")
        check("search still filters in edit mode", await pg.locator("#re-table tbody tr").count() == 1)
        lv = row.locator("input[aria-label='Hago26 Weapon level']")
        await lv.fill("150"); await lv.press("Tab"); await pg.wait_for_timeout(700)
        d = json.loads(await pg.evaluate(GET("m-hago26")))
        check("a gear level saves as soon as you leave the box", d["preset"]["gear"]["weapon"].get("lv") == 150, str(d["preset"]["gear"]["weapon"]))
        check("the save is confirmed", "Saved" in await pg.inner_text("#re-msg"))
        await row.locator("select[aria-label='Hago26 Weapon tier']").select_option("Godforge ★6"); await pg.wait_for_timeout(700)
        d = json.loads(await pg.evaluate(GET("m-hago26")))
        check("tier saves on change, level kept", d["preset"]["gear"]["weapon"].get("q") == "Godforge ★6" and d["preset"]["gear"]["weapon"].get("lv") == 150, str(d["preset"]["gear"]["weapon"]))
        await row.locator("select[aria-label='Hago26 resonance 2']").select_option("Wukong"); await pg.wait_for_timeout(700)
        st = row.locator("input[aria-label='Hago26 resonance 2 stars']")
        await st.fill("6"); await st.press("Tab"); await pg.wait_for_timeout(700)
        d = json.loads(await pg.evaluate(GET("m-hago26")))
        check("character and its stars save", (d["preset"]["chars"][2] or {}) == {"name": "Wukong", "star": 6}, str(d["preset"]["chars"]))
        bad = row.locator("input[aria-label='Hago26 resonance 2 stars']")
        await bad.fill("12"); await bad.press("Tab"); await pg.wait_for_timeout(500)
        d = json.loads(await pg.evaluate(GET("m-hago26")))
        check("an out-of-range number isn't saved", d["preset"]["chars"][2]["star"] == 6)
        await pg.select_option("#re-kind", "main"); await pg.wait_for_timeout(500)
        ml = pg.locator("#re-table tbody tr[data-id='m-hago26'] input[aria-label='Hago26 Boots level']")
        await ml.fill("140"); await ml.press("Tab"); await pg.wait_for_timeout(700)
        d = json.loads(await pg.evaluate(GET("m-hago26")))
        check("the Main build switch edits the main build, not the preset", d["mainBuild"]["gear"]["boots"].get("lv") == 140 and d["preset"]["gear"]["boots"].get("lv") != 140, str(d["mainBuild"]["gear"].get("boots")))
        await pg.click("#re-table tbody tr[data-id='m-hago26'] button[aria-expanded]"); await pg.wait_for_timeout(500)
        check("Runes opens a runes-only editor under the row (no build card, no pictures)", await pg.locator("#re-card select").count() >= 4 and await pg.locator("#re-card .btile, #re-card .ricon, #re-card .brune").count() == 0)
        slots = pg.locator("#re-card select[aria-label^='Hago26 Ability rune']"); na = await slots.count()
        last = slots.nth(na - 1); cur = await last.input_value()
        opts = await last.evaluate("s=>[...s.options].map(o=>o.value).filter(Boolean)")
        pick = [o for o in opts if o != cur][0]
        await last.select_option(pick); await pg.wait_for_timeout(800)
        d = json.loads(await pg.evaluate(GET("m-hago26")))
        check("picking a rune saves it to the main build", pick in [r["name"] for r in d["mainBuild"]["runes"]["ability"] if r], str(d["mainBuild"]["runes"]["ability"]))
        q = pg.locator(f"#re-card select[aria-label='Hago26 {pick} quality']")
        check("its quality dropdown shows right away, and focus stays put", await q.count() == 1 and await pg.evaluate("document.activeElement.getAttribute('aria-label')") == await last.get_attribute("aria-label"))
        await q.select_option("Legendary+2"); await pg.wait_for_timeout(700)
        d = json.loads(await pg.evaluate(GET("m-hago26")))
        check("rune quality saves", any(r and r["name"] == pick and r["q"] == "Legendary+2" for r in d["mainBuild"]["runes"]["ability"]))
        await pg.fill("#roster-search", ""); await pg.wait_for_timeout(400)
        s1 = pg.locator("#re-table tbody tr[data-id]").nth(0).locator("select").nth(0)
        await s1.focus(); await s1.press("Enter"); await pg.wait_for_timeout(200)
        nxt = await pg.locator("#re-table tbody tr[data-id]").nth(1).locator("select").nth(0).get_attribute("aria-label")
        check("Enter on a dropdown moves down the column", await pg.evaluate("document.activeElement.getAttribute('aria-label')") == nxt, nxt)
        await pg.click("#re-table tbody tr[data-id='m-hago26'] button[aria-expanded]") if not await pg.locator("#re-card").count() else None
        await pg.evaluate("document.querySelector('#roster-edit .rewrap').scrollLeft=9999"); await pg.wait_for_timeout(300)
        ov = await pg.evaluate("""(()=>{const n=document.querySelector('#re-table td.rn').getBoundingClientRect(), r=document.querySelector('#re-card').getBoundingClientRect(), w=document.querySelector('#roster-edit .rewrap').getBoundingClientRect(); return {gap: Math.round(r.left-n.right), over: Math.round(r.right-w.right)};})()""")
        check("the runes row stays clear of the pinned names and inside the table, even scrolled right", ov["gap"] >= 0 and ov["over"] <= 0, str(ov))
        await pg.evaluate("document.querySelector('#roster-edit .rewrap').scrollLeft=0"); await pg.wait_for_timeout(200)
        al = await pg.evaluate("""(()=>{const t=document.getElementById('re-table'),h=[...t.tHead.rows[0].cells].find(c=>c.textContent==='Deployed character'),hs=[...t.tHead.rows[0].cells].find(c=>c.textContent==='★'),r=t.tBodies[0].querySelector('tr[data-id]');
          const sub=[...t.tHead.rows[1].cells].slice(0,3).map(c=>c.textContent), g=[...t.tHead.rows[0].cells].find(c=>c.textContent==='Weapon');
          const L=x=>Math.round(x.getBoundingClientRect().left); return {dep:L(h)===L(r.cells[2]), star:L(hs)===L(r.cells[3]), sub:sub.join(','), weap:L(g)===L(r.cells[8])};})()""")
        check("headings sit over their own boxes (Deployed, ★, Weapon over Set/Tier/Lvl)", al["dep"] and al["star"] and al["weap"] and al["sub"] == "Set,Tier,Lvl", str(al))
        evs = await pg.evaluate("[...window.__store.entries()].filter(([k])=>k.startsWith('audit/u-officer/months/')).flatMap(([k,v])=>v.events||[])")
        hg = [e for e in evs if e.get("group") == "roster:m-hago26"]
        check("Hago26's edits share one Activity log entry", len(hg) == 1 and hg[0].get("edits", 1) >= 7, str([(e.get("edits"), e.get("detail")) for e in hg]))
        await pg.click("#re-done"); await pg.wait_for_timeout(400)
        check("Done editing brings the table back", await pg.locator("#roster-wrap").is_visible() and await pg.locator("#roster-edit").is_hidden())
        check("no page errors", not errs, str(errs[:2]))
        # members don't get the button
        mc = await b.new_context(); await mc.add_init_script("window.__member=true;" + MOCK); mp = await mc.new_page()
        await mp.goto("http://127.0.0.1:8791/index.html#roster"); await mp.wait_for_timeout(1500)
        check("members don't see Edit roster", not await mp.locator("#btn-roster-edit").is_visible())
        await b.close()
    print(f"{sum(res)} / {len(res)}")
asyncio.run(main())
