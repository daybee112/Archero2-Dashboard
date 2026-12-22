# Friday lock (Daby 12/21): every round's deployments lock Friday 12:00 UTC of its week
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
        for d, exp in [("2026-12-25", "2026-12-25T12:00:00.000Z"), ("2026-12-26", "2026-12-25T12:00:00.000Z"), ("2026-12-27", "2026-12-25T12:00:00.000Z")]:
            got = await pg.evaluate(f"window.__lockAt('{d}')")
            check(f"a round on {d} locks Friday 12:00 UTC", got == exp, got)
        st = await pg.evaluate("window.__laneLock({date: '2099-01-03'})")   # a Saturday round, far ahead
        check("an unplayed Saturday round shows its Friday lock", st["at"] == "2099-01-02T12:00:00.000Z" and "Preparing" in st["label"] and "Fri" in st["label"], str(st))
        st = await pg.evaluate("window.__laneLock({date: '2020-01-05'})")
        check("past the Friday lock: Locked", st["locked"] and st["label"] == "Locked", str(st))
        check("no page errors", not errs, str(errs[:2]))
        await b.close()
    print(f"{sum(res)} / {len(res)}")
asyncio.run(main())
