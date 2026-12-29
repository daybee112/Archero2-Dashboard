import os as _os
HERE = _os.path.dirname(_os.path.abspath(__file__))
APP = _os.path.join(HERE, "..", "app")
TOOLS = _os.path.join(HERE, "..", "tools")
import asyncio, threading, http.server, functools, base64
from playwright.async_api import async_playwright
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8777), functools.partial(http.server.SimpleHTTPRequestHandler, directory=APP))
threading.Thread(target=srv.serve_forever, daemon=True).start()
res=[]
def check(n,c,x=""): res.append(c); print("PASS" if c else "FAIL", n, x)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        ctx = await b.new_context(viewport={"width": 1280, "height": 900}); await ctx.add_init_script(open(_os.path.join(HERE, "mock.js")).read() + ";Object.defineProperty(navigator, 'clipboard', { value: undefined });")
        pg = await ctx.new_page(); errs=[]; pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto("http://127.0.0.1:8777/index.html#expedition"); await pg.wait_for_timeout(1500)
        await pg.add_style_tag(content=".topbar{position:static !important}")
        for n in (1, 2, 3):
            await pg.click(f"#exp-rounds .buildtabs button:nth-child({n})"); await pg.wait_for_timeout(250)
            t = await pg.inner_text("#exp-rounds .panel:nth-child(2)")
            # Daby 12/29: the lane cards are the results; no second results card, no officer message card
            check(f"R{n}: no duplicate results card, no officer message card", await pg.locator(".briefing").count() == 0)
            check(f"R{n}: lanes in order, each with damage and who was alive", t.find("LEFT") < t.find("MIDDLE") < t.find("RIGHT") and t.find("LEFT") >= 0 and t.count("alive at the end") == 3, t[:200])
        t = await pg.inner_text(".laneboard")
        check("R3 lanes: Terminus DPS on the lane card", "Terminus323" in t and "118K DPS" in t, t[:300])
        await pg.click("#round-plan-posted summary"); await pg.wait_for_timeout(200)
        check("plan message available folded", "R3 vs Holymoly: any win clinches" in await pg.inner_text("#round-plan-posted"))
        await pg.click("#round-copy"); await pg.click(".copylist [role=menuitem]:text-is('Copy results image')"); await pg.wait_for_selector(".imgov img", timeout=8000)
        data = await pg.evaluate("""async () => { const img = document.querySelector('.imgov img'); const b = await (await fetch(img.src)).blob();
          return await new Promise(r => { const fr = new FileReader(); fr.onload = () => r(fr.result); fr.readAsDataURL(b); }); }""")
        open("/tmp/shots/results-img.png","wb").write(base64.b64decode(data.split(",")[1]))
        check("image rendered", len(data) > 10000)
        theirs = await pg.locator(".lanecard:not(.ours) .prow").all_inner_texts()
        check("R3 opponent rows show damage · time · DPS", len(theirs) == 24 and all("s ·" in x and x.endswith("K DPS") for x in theirs), str(theirs[:3]))
        check("no JS errors", not errs, str(errs))
        await b.close()
    print(sum(res), "/", len(res))
asyncio.run(main())
