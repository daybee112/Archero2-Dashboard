# One player card for Reports and the Expedition tab (Daby 12/31): same tiles, same rounds, Expedition = all rounds
import asyncio, json, sys, threading, http.server, functools
from playwright.async_api import async_playwright
APP = __file__.rsplit("/tests/", 1)[0] + "/app"
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8801), functools.partial(Q, directory=APP)); threading.Thread(target=srv.serve_forever, daemon=True).start()
MOCK = open(__file__.rsplit("/", 1)[0] + "/mock.js").read()
res = []
def check(name, ok, info=""):
    res.append(ok); print(("PASS " if ok else "FAIL ") + name + ("" if ok else f" {info}"))
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        c = await b.new_context(viewport={"width": 1300, "height": 900}); await c.add_init_script(MOCK); pg = await c.new_page()
        errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto("http://127.0.0.1:8801/index.html#expedition"); await pg.wait_for_timeout(1500)
        await pg.click("#exp-sub button[data-sub=players]"); await pg.wait_for_timeout(500)
        await pg.evaluate("scrollTo(0, 700)"); await pg.wait_for_timeout(200)
        await pg.locator("#players-table tbody tr").nth(1).click(); await pg.wait_for_timeout(800)
        ign = (await pg.text_content("#exp-players h2")).strip()
        top = await pg.evaluate("[document.getElementById('exp-players').getBoundingClientRect().top, document.querySelector('.topbar').getBoundingClientRect().bottom]")
        check("tapping a player opens the card at the top of the screen, under the top bar", 0 <= top[0] - top[1] <= 20, str(top))
        check("the roster's floating heading is gone once the card is up", await pg.evaluate("(()=>{const f=document.getElementById('players-float'); return !f || f.hidden;})()"))
        check("Expedition card: Back button, the shared card's tiles and one round table", await pg.locator("#player-back").count() == 1 and await pg.locator("#exp-card-kpis .kpi").count() == 8 and await pg.locator("#exp-card-table").count() == 1)
        T = "l=>l.map(k=>k.innerText.replace(/\\s+/g,' ').trim())"
        expT = await pg.eval_on_selector_all("#exp-card-kpis .kpi", T)
        expR = await pg.eval_on_selector_all("#exp-card-table tbody tr", "l=>l.map(r=>r.innerText.replace(/\\s+/g,' ').trim())")
        cap = await pg.eval_on_selector_all("#exp-card-avg .kpi2 > span > span", "l=>l.map(x=>x.innerText)")
        check("Expedition card is all rounds: All time and Last N", len(cap) == 2 and cap[0] == "All time" and cap[1].startswith("Last "), str(cap))
        check("Expedition card: gear and character in the line under the name", await pg.locator("#exp-card-head").count() == 1 and "gear" in (await pg.inner_text("#exp-card-head")))
        await pg.goto("http://127.0.0.1:8801/index.html#reports"); await pg.wait_for_timeout(1200)
        await pg.click("#rep-sub button[data-rep=card]"); await pg.wait_for_timeout(500)
        await pg.select_option("#rep-player", label=ign); await pg.wait_for_timeout(400)
        await pg.select_option("#rep-scope", "all"); await pg.wait_for_timeout(500)
        repT = await pg.eval_on_selector_all("#rep-card-kpis .kpi", T)
        repR = await pg.eval_on_selector_all("#rep-card-table tbody tr", "l=>l.map(r=>r.innerText.replace(/\\s+/g,' ').trim())")
        check(f"same eight tiles on both cards ({ign}, All seasons)", expT == repT, f"{expT[:2]} vs {repT[:2]}")
        check("same round rows on both cards", expR == repR and len(expR) > 0, f"{len(expR)} vs {len(repR)}")
        # last 6 really is the newest six counted rounds
        l6 = await pg.evaluate("""(()=>{const t=[...document.querySelectorAll('#rep-card-table tbody tr')].map(r=>r.children[3].innerText.trim()).filter(v=>v && !v.endsWith('*') && v!=='—').slice(0,6);
            const n=v=>parseFloat(v)*(v.endsWith('M')?1e6:v.endsWith('K')?1e3:1); return {avg: t.reduce((a,v)=>a+n(v),0)/t.length, n:t.length, shown: document.querySelector('#rep-card-avg .kpi2 > span:nth-child(2) b').innerText};})()""")
        sh = float(l6["shown"].rstrip("KM")) * (1e3 if l6["shown"].endswith("K") else 1e6 if l6["shown"].endswith("M") else 1)
        check("Last 6 = the newest six counted rounds in the table", abs(sh - l6["avg"]) / max(1, l6["avg"]) < 0.02, str(l6))
        await pg.select_option("#rep-scope", index=0); await pg.wait_for_timeout(500)
        cap = await pg.eval_on_selector_all("#rep-card-avg .kpi2 > span > span", "l=>l.map(x=>x.innerText)")
        check("Reports with a season picked: that season's average and its last rounds", len(cap) == 2 and cap[0].startswith("Season "), str(cap))
        w = await pg.evaluate("""(()=>{const t=document.getElementById('rep-card-table'), td=t.tBodies[0].rows[0].cells[0], before=Math.round(td.getBoundingClientRect().width);
            td.querySelector('.small').textContent='vs The Extraordinarily Long Guild Name Of Doom'; const r=t.tBodies[0].rows[1].cells[0].querySelector('.small'); r.textContent='vs 繁華客棧繁華客棧繁華客棧繁華客棧繁華客棧';
            const wrap=t.closest('.tablewrap'); return {before, after: Math.round(td.getBoundingClientRect().width), over: t.scrollWidth - wrap.clientWidth};})()""")
        check("Round column stays narrow (about 150px) and long guild names wrap instead of widening it", w["before"] <= 170 and abs(w["after"] - w["before"]) <= 2 and w["over"] <= 1, str(w))
        tl = await pg.eval_on_selector_all("#rep-card-kpis .kpi .subls", "l=>l.map(x=>x.textContent)")
        check("tile notes sit on their own lines, without ' · ' between them", tl and all(" · " not in x for x in tl) and await pg.locator("#rep-card-avg .subls > span").count() >= 2, str(tl[:2]))
        nm = await pg.evaluate("""(()=>{const h=document.createElement('h2'); h.className='asis'; h.textContent='Mhaяu'; document.body.append(h); const a=getComputedStyle(h).textTransform; h.className=''; const b=getComputedStyle(h).textTransform; h.remove(); return [a,b];})()""")
        check("a name with non-Latin letters keeps its own case in headings; others stay uppercase", nm == ["none", "uppercase"], str(nm))
        lx = await pg.eval_on_selector_all("#rep-card-table tbody tr", "l=>l.map(r=>[...r.querySelectorAll('td.lx')].map(c=>c.innerText))")
        check("×lane for DPS, time alive, damage taken and healing in every row", lx and all(len(r) == 4 for r in lx) and any(r[3] != "—" for r in lx), str(lx[:2]))
        bl = await pg.evaluate("getComputedStyle(document.querySelector('#rep-card-avg .subls > span'), '::before').content")
        check("each tile note has a bullet", "•" in bl, bl)
        await pg.evaluate("(()=>{const t=document.getElementById('rep-card-table'); scrollTo(0, t.getBoundingClientRect().top+scrollY-120);})()"); await pg.wait_for_timeout(400)
        pin = await pg.evaluate("(()=>{const n=document.getElementById('rep-card-name').getBoundingClientRect(), b=document.querySelector('.topbar').getBoundingClientRect().bottom, h=document.querySelector('#rep-card-table thead th').getBoundingClientRect(); return [Math.round(n.top-b), Math.round(h.top-n.bottom)];})()")
        check("scrolled into the card: the player bar stays under the top bar and the table heading under it", abs(pin[0]) <= 1 and abs(pin[1]) <= 1, str(pin))
        sec = await pg.eval_on_selector_all("#rep-card-table tbody tr:first-child td", "l=>l.map((c,i)=>/ 1px 0px 0px/.test(getComputedStyle(c).boxShadow) && i>0 ? i : null).filter(x=>x!=null)")
        check("section lines before Damage, Damage taken, Healed and Time alive", sec == [2, 5, 7, 9], str(sec))
        check("no page errors", not errs, str(errs[:2]))
        await b.close()
asyncio.run(main())
print(f"{sum(res)} / {len(res)}"); sys.exit(0 if all(res) else 1)
