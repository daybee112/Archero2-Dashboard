# Locks (Daby 12/25): lanes lock 12:00 UTC on the round's own day; presets lock Friday 12:00 UTC of the week
import os as _os
HERE = _os.path.dirname(_os.path.abspath(__file__))
APP = _os.path.join(HERE, "..", "app")
import asyncio, threading, http.server, functools
from playwright.async_api import async_playwright
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8796), functools.partial(http.server.SimpleHTTPRequestHandler, directory=APP))
srv.RequestHandlerClass.log_message = lambda *a: None
threading.Thread(target=srv.serve_forever, daemon=True).start()
MOCK = open(_os.path.join(HERE, "mock.js")).read(); res = []
def check(n, c, x=""): res.append(bool(c)); print("PASS" if c else "FAIL", n, x)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        ctx = await b.new_context(); await ctx.add_init_script("window.__expose = true;" + MOCK)
        pg = await ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto("http://127.0.0.1:8796/index.html#expedition"); await pg.wait_for_timeout(2000)
        for d in ["2026-12-25", "2026-12-26", "2026-12-27"]:
            got = await pg.evaluate(f"window.__lockAt('{d}')")
            check(f"a round on {d} locks that day 12:00 UTC", got == d + "T12:00:00.000Z", got)
            got = await pg.evaluate(f"window.__presetLockAt('{d}')")
            check(f"presets for a {d} round lock Friday 12:00 UTC", got == "2026-12-25T12:00:00.000Z", got)
        # locks are off for now (Daby 12/30): no Locked status, countdown or lock time; a played round is Played
        st = await pg.evaluate("window.__laneLock({date: '2099-01-03'})")
        check("locks off: an unplayed round is just Preparing, no lock time", st["label"] == "Preparing" and not st["locked"] and st["at"] is None, str(st))
        st = await pg.evaluate("window.__laneLock({date: '2020-01-05'})")
        check("locks off: a past round with no result isn't Locked", not st["locked"] and st["label"] == "Preparing", str(st))
        st = await pg.evaluate("window.__laneLock({date: '2020-01-05', result: 'W'})")
        check("a played round is Played", st["locked"] and st["label"] == "Played", str(st))
        t = await pg.inner_text("#view-expedition")
        check("no lock countdown or Locked chip on the round cards", "Locks " not in t and "Locked" not in t, "")
        check("no page errors", not errs, str(errs[:2]))
        await b.close()
    print(f"{sum(res)} / {len(res)}")
asyncio.run(main())
