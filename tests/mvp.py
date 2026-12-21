# Weekly MVPs (v12.2, Daby 12/20): points tally, target badges on player cards, Trends leaderboard, Copy text
import os as _os
HERE = _os.path.dirname(_os.path.abspath(__file__))
APP = _os.path.join(HERE, "..", "app")
import asyncio, threading, http.server, functools
from playwright.async_api import async_playwright
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8797), functools.partial(http.server.SimpleHTTPRequestHandler, directory=APP))
srv.RequestHandlerClass.log_message = lambda *a: None
threading.Thread(target=srv.serve_forever, daemon=True).start()
MOCK = open(_os.path.join(HERE, "mock.js")).read(); res = []
def check(n, c, x=""): res.append(bool(c)); print("PASS" if c else "FAIL", n, x)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        for member in (False, True):
            ctx = await b.new_context(viewport={"width": 390, "height": 900})
            await ctx.add_init_script(("window.__member = true;" if member else "") + "window.__expose = true;" + MOCK)
            pg = await ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
            await pg.goto("http://127.0.0.1:8797/index.html#reports"); await pg.wait_for_timeout(2500)
            who = "member" if member else "officer"
            M = await pg.evaluate("""window.__allWeeks().map(w=>window.__weekMvps(w.id)).filter(Boolean).map(M=>({final:M.final, top:M.top.map(p=>({ign:p.ign, place:p.place, pts:p.pts, how:p.how}))}))""")
            check(f"{who}: there are weekly MVPs in the test data", len(M) >= 1, str(M)[:200])
            if not M: continue
            check(f"{who}: 1st/2nd/3rd in order with points falling", all([p["place"] for p in m["top"]] == list(range(1, len(m["top"]) + 1)) and [p["pts"] for p in m["top"]] == sorted([p["pts"] for p in m["top"]], reverse=True) for m in M))
            fin = [m for m in M if m["final"]]
            if fin:
                star = fin[0]["top"][0]["ign"]; wins = sum(1 for m in fin for p in m["top"] if p["ign"] == star)
                await pg.click("#rep-sub button[data-rep=card]"); await pg.wait_for_timeout(400)
                v = await pg.evaluate(f"[...document.querySelectorAll('#rep-player option')].find(o=>o.text==={star!r})?.value")
                await pg.select_option("#rep-player", v); await pg.select_option("#rep-scope", "all"); await pg.wait_for_timeout(400)
                n = await pg.eval_on_selector_all("#rep-card-mvp .mvpstrip button", "b=>b.length")
                check(f"{who}: player card shows one target per MVP week ({star})", n == wins, f"{n} vs {wins}")
                await pg.click("#rep-card-mvp .mvpstrip button"); await pg.wait_for_timeout(100)
                d = await pg.inner_text("#rep-card-mvp-detail")
                check(f"{who}: tapping a target shows the week, place and points", " pts" in d and ("1st" in d or "2nd" in d or "3rd" in d), d)
                await pg.click("#rep-sub button[data-rep=trends]"); await pg.wait_for_timeout(600)
                await pg.select_option("#rep-season", "all"); await pg.wait_for_timeout(400)
                rows = await pg.eval_on_selector_all("#rep-trend-mvp .reprow", "r=>r.map(x=>x.innerText.replace(/\\s+/g,' '))")
                check(f"{who}: Trends has a Weekly MVPs leaderboard", rows and all(" pts" in r for r in rows), str(rows)[:200])
                sw = await pg.evaluate("[document.documentElement.scrollWidth, document.documentElement.clientWidth]")
                check(f"{who}: fits a 390px phone", sw[0] <= sw[1], str(sw))
            if not member:
                md = await pg.evaluate("(()=>{const w=window.__allWeeks().find(w=>window.__weekMvps(w.id)); return window.__weekResultsMd ? window.__weekResultsMd(w.id) : null})()")
                if md is not None: check("Copy text lists the weekly MVPs", "WEEKLY MVPS" in md and "🥇" in md, md[:120])
            check(f"{who}: no page errors", not errs, str(errs[:2]))
            await ctx.close()
        await b.close()
    print(f"{sum(res)} / {len(res)}")
asyncio.run(main())
