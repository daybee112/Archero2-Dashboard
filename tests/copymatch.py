# Copy text and image match the screen (v12.5, Daby 12/27): the weekly recap's text has every section on screen and its
# takeaways (not the round notes); a round's results text is the Round results card; Trends and the Season recap agree
# on placements and MVP points; the Trends and player card images carry the screen's KPIs, MVPs and rounds table
import os as _os, re
HERE = _os.path.dirname(_os.path.abspath(__file__))
APP = _os.path.join(HERE, "..", "app")
import asyncio, threading, http.server, functools, json
from playwright.async_api import async_playwright
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8799), functools.partial(http.server.SimpleHTTPRequestHandler, directory=APP))
srv.RequestHandlerClass.log_message = lambda *a: None
threading.Thread(target=srv.serve_forever, daemon=True).start()
MOCK = open(_os.path.join(HERE, "mock.js")).read(); res = []
def check(n, c, x=""): res.append(bool(c)); print("PASS" if c else "FAIL", n, x)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        ctx = await b.new_context(viewport={"width": 1200, "height": 900})
        await ctx.add_init_script("window.__expose = true;" + MOCK)
        pg = await ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto("http://127.0.0.1:8799/index.html#reports"); await pg.wait_for_timeout(2500)
        # weekly recap: every screen heading has a section in the text, and every takeaway is in it
        await pg.click("#rep-sub button[data-rep=recap]"); await pg.wait_for_timeout(500)
        md = await pg.evaluate("window.__recapMd && window.__recapMd()")
        check("recap Copy text exists", bool(md), str(md)[:80])
        md = md or ""
        heads = await pg.eval_on_selector_all("#rep-body h3", "l=>l.map(h=>h.childNodes[0].textContent.trim()).filter(t=>t && !/anchor check|watch list/i.test(t))")
        miss = [h for h in heads if h.upper() not in md.upper()]
        check("recap text has a section for every heading on screen", not miss, f"missing {miss} of {heads}")
        tk = await pg.eval_on_selector_all("#rep-takeaways li", "l=>l.map(x=>x.textContent.trim())")
        check("recap text carries every takeaway on screen", tk and all(t in md for t in tk), f"{len(tk)} takeaways")
        check("recap text has no round notes or 'What we learned'", "WHAT WE LEARNED" not in md.upper() and "📝" not in md)
        top = await pg.eval_on_selector_all("#rep-top-h + .replist .reprow", "l=>l.map(r=>r.innerText.replace(/\\s+/g,' ').trim())")
        check("recap text's top damage lines are the screen's", top and all(t.split(" ", 1)[1].split(" ")[0] in md and re.search(r"\d+K DPS", t) for t in top), str(top[:2]))
        # Trends and Season: same placements and MVP points
        await pg.click("#rep-sub button[data-rep=season]"); await pg.wait_for_timeout(600)
        smv = await pg.evaluate("window.__buildSeason(+document.getElementById('rep-season2').value).mvps.map(m=>[m.ign,m.pts])")
        await pg.click("#rep-sub button[data-rep=trends]"); await pg.wait_for_timeout(600)
        tmv = await pg.eval_on_selector_all("#rep-trend-mvp .reprow", "l=>l.map(r=>[r.querySelector('b').textContent, +r.querySelector('.mvptally .muted').textContent.replace(/\\D/g,'')])")
        sd = dict(smv)
        check("Trends MVP points = Season recap points", tmv and all(sd.get(n) == v for n, v in tmv), f"trends {tmv} season {smv}")
        await pg.evaluate("window.__lastImgSpec=null"); await pg.click("#rep-trend-copy"); await pg.wait_for_timeout(1500)
        spec = json.loads(await pg.evaluate("JSON.stringify(window.__lastImgSpec)") or "null")
        if await pg.locator(".imgov").count(): await pg.click(".imgov button")
        secs = (spec or {}).get("sections", [])
        check("Trends image has the KPI boxes", any(s.get("kpis") for s in secs))
        check("Trends image has Weekly MVPs (when there are any)", not tmv or any((s.get("heading") or "").startswith("Weekly MVPs") for s in secs))
        # player card image: Damage by round with the screen's columns, every round
        await pg.click("#rep-sub button[data-rep=card]"); await pg.wait_for_timeout(500)
        await pg.select_option("#rep-scope", "all"); await pg.wait_for_timeout(400)
        n = await pg.locator("#rep-card-table tbody tr").count()
        await pg.evaluate("window.__lastImgSpec=null"); await pg.click("#rep-card-copy"); await pg.wait_for_timeout(1500)
        spec = json.loads(await pg.evaluate("JSON.stringify(window.__lastImgSpec)") or "null")
        if await pg.locator(".imgov").count(): await pg.click(".imgov button")
        t = next((s for s in (spec or {}).get("sections", []) if s.get("heading") == "Damage by round"), None)
        check("card image: Damage by round, same columns and rows as the screen", t and [c["label"] for c in t["table"]["columns"]] == ["Round", "Lane", "Damage", "DPS", "×lane"] and len(t["table"]["rows"]) == n, f"{n} rows on screen")
        # a played round: results text = the Round results card
        await pg.goto("http://127.0.0.1:8799/index.html#expedition"); await pg.wait_for_timeout(2000)
        await pg.click("#exp-sub button[data-sub=rounds]"); await pg.wait_for_timeout(500)
        if await pg.locator("#round-copy").count() and await pg.locator(".briefing.results").count():
            card = await pg.inner_text(".briefing.results .brief-body")
            await pg.evaluate("void (navigator.clipboard.writeText = () => Promise.reject(new Error('no')))")
            await pg.click("#round-copy"); await pg.click(".copylist [role=menuitem]:text-matches('^Copy results text')"); await pg.wait_for_timeout(200)
            pre = await pg.text_content("#discord-dlg pre"); await pg.keyboard.press("Escape")
            names = re.findall(r"^[-•]?\s*([^\s·]+) ·", card, re.M)
            check("round results text has the card's players", names and all(x in pre for x in names), f"{len(names)} players")
        else: check("a played round to check", False)
        check("no page errors", not errs, str(errs[:2]))
        await b.close()
asyncio.run(main())
print(f"{sum(res)}/{len(res)} passed"); raise SystemExit(0 if all(res) else 1)
