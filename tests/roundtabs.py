# Round tab strip on phones (Daby 12/19): redraws must not make it jump left and back (the load-time jitter)
import os as _os
HERE = _os.path.dirname(_os.path.abspath(__file__)); APP = _os.path.join(HERE, "..", "app")
import asyncio, threading, http.server, functools
from playwright.async_api import async_playwright
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8831), functools.partial(http.server.SimpleHTTPRequestHandler, directory=APP))
srv.RequestHandlerClass.log_message = lambda *a: None
threading.Thread(target=srv.serve_forever, daemon=True).start()
MOCK = open(_os.path.join(HERE, "mock.js")).read(); res = []
def check(n, c, x=""): res.append(bool(c)); print("PASS" if c else "FAIL", n, x)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        ctx = await b.new_context(viewport={"width": 390, "height": 844}); await ctx.add_init_script("window.__expose = true;" + MOCK)
        pg = await ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        # watch the strip from the very first draw: record every scroll position it shows, frame by frame
        await pg.add_init_script("""window.__rt = []; (function tick(){ const t = document.querySelector('#exp-rounds .buildtabs'); if (t) window.__rt.push(Math.round(t.scrollLeft)); if (window.__rt.length < 400) requestAnimationFrame(tick); })();""")
        await pg.goto("http://127.0.0.1:8831/index.html#expedition"); await pg.wait_for_timeout(3000)
        seq = await pg.evaluate("window.__rt")
        sel = await pg.evaluate("(()=>{const t=document.querySelector('#exp-rounds .buildtabs'); return [t.scrollWidth>t.clientWidth, Math.round(t.scrollLeft), t.querySelector('[aria-pressed=true]').innerText.split('\\n')[0]]})()")
        check("phone: the strip is wider than the screen and shows the open round", sel[0] and sel[1] > 0, str(sel))
        # once it has scrolled to the open round, it never goes back to 0 (the jump)
        first = next((i for i, v in enumerate(seq) if v > 0), None)
        back = [v for v in seq[first:]] if first is not None else []
        check("load: no jump back to the left once in place", first is not None and min(back) > 0, f"first in place at frame {first}; positions seen {sorted(set(seq))}")
        # force several redraws, as data arriving would: position stays put, in every frame
        await pg.evaluate("window.__rt = []; (function tick(){ const t = document.querySelector('#exp-rounds .buildtabs'); if (t) window.__rt.push(Math.round(t.scrollLeft)); if (window.__rt.length < 60) requestAnimationFrame(tick); })(); for (let i = 0; i < 5; i++) window.__renderExpedition();")
        await pg.wait_for_timeout(1500)
        seq2 = await pg.evaluate("window.__rt")
        check("redraws: the strip doesn't move", len(set(seq2)) == 1 and seq2[0] == sel[1], str(sorted(set(seq2))))
        # the real load case: first drawn while the strip can't be measured (0 wide), then it appears: must land on the open round
        await pg.evaluate("document.getElementById('exp-rounds').style.display='none'; window.__renderExpedition(); window.__renderExpedition();"); await pg.wait_for_timeout(100)
        await pg.evaluate("document.getElementById('exp-rounds').style.display=''"); await pg.wait_for_timeout(300)
        late = await pg.evaluate("Math.round(document.querySelector('#exp-rounds .buildtabs').scrollLeft)")
        check("drawn while hidden, then shown: lands on the open round", late == sel[1], str(late))
        await pg.evaluate("window.__renderExpedition()"); await pg.wait_for_timeout(100)
        check("…and stays there on the next redraw", await pg.evaluate("Math.round(document.querySelector('#exp-rounds .buildtabs').scrollLeft)") == sel[1])
        # a swipe is kept through a redraw
        await pg.dispatch_event("#exp-rounds .buildtabs", "pointerdown")
        await pg.evaluate("document.querySelector('#exp-rounds .buildtabs').scrollLeft = 40"); await pg.wait_for_timeout(100)
        await pg.evaluate("window.__renderExpedition()"); await pg.wait_for_timeout(100)
        kept = await pg.evaluate("Math.round(document.querySelector('#exp-rounds .buildtabs').scrollLeft)")
        check("a swipe survives a redraw", kept == 40, str(kept))
        # picking another round scrolls to it
        await pg.click("#exp-rounds .buildtabs button:nth-child(1)"); await pg.wait_for_timeout(300)
        r1 = await pg.evaluate("Math.round(document.querySelector('#exp-rounds .buildtabs').scrollLeft)")
        check("picking Round 1 scrolls to it", r1 == 0, str(r1))
        check("no JS errors", not errs, str(errs[:2]))
        await b.close()
    print(f"{sum(res)} / {len(res)}")
asyncio.run(main())
