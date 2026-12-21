# Loading screen (v12.2, Daby 12/21): covers the page with a progress % until the first data has arrived, then goes away
import os as _os
HERE = _os.path.dirname(_os.path.abspath(__file__))
APP = _os.path.join(HERE, "..", "app")
import asyncio, threading, http.server, functools, time
from playwright.async_api import async_playwright
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8798), functools.partial(http.server.SimpleHTTPRequestHandler, directory=APP))
srv.RequestHandlerClass.log_message = lambda *a: None
threading.Thread(target=srv.serve_forever, daemon=True).start()
MOCK = open(_os.path.join(HERE, "mock.js")).read(); res = []
def check(n, c, x=""): res.append(bool(c)); print("PASS" if c else "FAIL", n, x)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        # the real db and its collections are frozen: a test copy that freezes them too (12/21: patching them broke startup)
        FREEZE = """(()=>{const u=window.claude.use; const deep=(o,seen=new WeakSet())=>{ if(!o||typeof o!=='object'&&typeof o!=='function'||seen.has(o)) return o; seen.add(o); return Object.freeze(o); };
          window.claude={use: async (n)=>{ const v=await u(n); if(n!=='db'||!v) return v; const col=v.collection.bind(v); return Object.freeze({...v, collection:(p)=>Object.freeze(col(p)), doc: v.doc && v.doc.bind(v)}); }}; Object.freeze(window.claude);})();"""
        for label, init in (("inside Claude", "window.__expose = true;" + MOCK), ("frozen db (like the real one)", "window.__expose = true;" + MOCK + FREEZE), ("outside Claude", "")):
            ctx = await b.new_context(viewport={"width": 390, "height": 800})
            if init: await ctx.add_init_script(init)
            pg = await ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
            seen = []; t0 = time.time()
            await pg.goto("http://127.0.0.1:8798/index.html#roster", wait_until="commit")
            while time.time() - t0 < 12:
                v = await pg.evaluate("(()=>{const e=document.getElementById('aa-load'); return e ? [+e.getAttribute('aria-valuenow'), document.getElementById('aa-load-step')?.textContent || ''] : null})()")
                if v is None and seen: break
                if v: seen.append(v)
                await pg.wait_for_timeout(40)
            gone = time.time() - t0
            vals = [x[0] for x in seen]
            check(f"{label}: loading screen shows a % that only goes up", len(vals) >= 2 and vals == sorted(vals), str(seen[:3]) + " … " + str(seen[-2:]))
            check(f"{label}: it reaches 100% and goes away (in {gone:.1f}s)", vals and vals[-1] == 100 and gone < 10, str(vals[-3:]))
            check(f"{label}: steps are named", len({x[1] for x in seen}) >= 2, str(sorted({x[1] for x in seen})))
            await pg.click("#tab-help"); await pg.wait_for_timeout(200)
            check(f"{label}: tabs are clickable afterwards", not await pg.is_hidden("#view-help"))
            if init:
                who = await pg.inner_text("#whoami")
                check(f"{label}: sign-in still runs (officer name shown)", "officer" in who.lower(), who)
                await pg.goto("http://127.0.0.1:8798/index.html#expedition"); await pg.wait_for_timeout(1500)
                weeks = await pg.eval_on_selector_all("#exp-week option", "o=>o.length")
                check(f"{label}: Expedition data from the database loads (weeks after the seed file)", weeks >= 2, str(weeks))
            check(f"{label}: no page errors", not errs, str(errs[:2]))
            await ctx.close()
        await b.close()
    print(f"{sum(res)} / {len(res)}")
asyncio.run(main())
