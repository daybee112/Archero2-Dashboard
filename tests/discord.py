# Copy for Discord (v12.3, Daby 12/21): one button with the text and the image, split at Discord's 2,000-character limit
import os as _os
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
        ctx = await b.new_context(viewport={"width": 390, "height": 860}, permissions=["clipboard-read", "clipboard-write"])
        await ctx.add_init_script("window.__expose = true;" + MOCK)
        pg = await ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto("http://127.0.0.1:8799/index.html#reports"); await pg.wait_for_timeout(2500)
        # splitting
        parts = await pg.evaluate("window.__discordParts(Array.from({length: 40}, (_, i) => 'Paragraph ' + i + ' ' + 'x'.repeat(90)).join('\\n\\n'))")
        check("long text splits into parts under 2,000 characters, at blank lines", len(parts) >= 2 and all(len(x) <= 1900 for x in parts) and all(not x.startswith("\n") for x in parts), str([len(x) for x in parts]))
        one = await pg.evaluate("window.__discordParts('short text')")
        check("short text stays one part", one == ["short text"], str(one))
        huge = await pg.evaluate("window.__discordParts('y'.repeat(5000))")
        check("a single huge paragraph still splits", len(huge) == 3 and all(len(x) <= 1900 for x in huge), str([len(x) for x in huge]))
        # final week: the saved recap's ranking is used in the text
        wk = await pg.evaluate("(()=>{const w=window.__allWeeks().find(w=>window.__weekResultsMd && /final results/.test(window.__weekResultsMd(w.id))); return w && w.id})()")
        check("there's a finished week in the test data", bool(wk), str(wk))
        if wk:
            data = await pg.evaluate(f"window.__buildRecap('{wk}')")
            data["standings"] = [{"guild": "ArchAcademy", "pts": 9, "flags": 8, "dmg": 60.63}, {"guild": "TestGuild", "pts": 7, "flags": 5, "dmg": 41.5}]
            seed = {f"reports/recap-{wk}": {"kind": "recap", "week": wk, "data": data, "takeaways": "- A takeaway.", "edited": False, "builtAt": 1, "builtBy": "test", "v": 1}}
            ctx2 = await b.new_context(viewport={"width": 390, "height": 860}, permissions=["clipboard-read", "clipboard-write"])
            await ctx2.add_init_script("window.__expose = true; window.__preseed = " + json.dumps(seed) + ";" + MOCK)
            p2 = await ctx2.new_page(); p2.on("pageerror", lambda e: errs.append(str(e)))
            await p2.goto("http://127.0.0.1:8799/index.html#reports"); await p2.wait_for_timeout(2500)
            md = await p2.evaluate(f"window.__weekResultsMd('{wk}')")
            check("the Discord text uses the saved recap's final ranking (other guilds' real points)", "TestGuild · 7 pts" in md and "Not logged yet" not in md, md[:300])
            check("…titled by season and week, with the date range", md.split("\n")[0].startswith("🏁 **Season ") and "· Week " in md.split("\n")[0] and "–" in md.split("\n")[0], md.split("\n")[0])
            check("…damage list renamed", "TOP DAMAGE DEALERS" in md and "TOP DPS THIS WEEK" not in md)
            # the dialog in the recap
            await p2.click("#rep-sub button[data-rep=recap]"); await p2.wait_for_timeout(500)
            await p2.select_option("#rep-week", wk, timeout=5000); await p2.wait_for_timeout(600)
            await p2.click("#rep-discord"); await p2.wait_for_timeout(300)
            dlg = await p2.evaluate("(()=>{const d=document.getElementById('discord-dlg'); return d && {btns:[...d.querySelectorAll('button')].map(b=>b.textContent), pre:d.querySelector('pre').textContent.slice(0,80), focus: document.activeElement && document.activeElement.textContent}})()")
            check("recap: Copy for Discord opens with Copy text + Copy image and a preview", dlg and any(x.startswith("Copy text") for x in dlg["btns"]) and "Copy image" in dlg["btns"] and dlg["pre"].startswith("🏁"), str(dlg))
            check("…no Share button (the claude.ai frame refuses the share sheet)", not any("Share" in x for x in dlg["btns"]), str(dlg["btns"]))
            check("…focus starts on the first Copy text", dlg and dlg["focus"].startswith("Copy text"), str(dlg and dlg["focus"]))
            if len([x for x in dlg["btns"] if x.startswith("Copy text")]) > 1: check("…long text comes as numbered parts", "Copy text, part 1 of 2" in dlg["btns"], str(dlg["btns"]))
            await p2.click("#discord-dlg button:has-text('Copy text') >> nth=0"); await p2.wait_for_timeout(200)
            clip = await p2.evaluate("navigator.clipboard.readText()")
            check("Copy text puts the Discord text on the clipboard", clip.startswith("🏁 **Season "), clip[:60])
            await p2.click("#discord-dlg button:has-text('Copy image')"); await p2.wait_for_timeout(800)
            spec = await p2.evaluate("window.__lastImgSpec && window.__lastImgSpec.title")
            check("Copy image renders the recap image", spec and "recap" in spec, str(spec))
            await p2.keyboard.press("Escape"); await p2.wait_for_timeout(100)
            check("Escape closes the dialog", await p2.locator("#discord-dlg").count() == 0)
            sw = await p2.evaluate("[document.documentElement.scrollWidth, document.documentElement.clientWidth]")
            check("fits a 390px phone", sw[0] <= sw[1], str(sw))
            # Expedition results and a round
            await p2.click("#tab-expedition"); await p2.wait_for_timeout(300)
            await p2.select_option("#exp-week", wk); await p2.wait_for_timeout(500)
            await p2.click("#exp-sub button[data-sub=results]"); await p2.wait_for_timeout(500)
            n = await p2.locator("#exp-copytext").count()
            t = await p2.text_content("#exp-copytext") if n else ""
            check("Expedition results: Copy for Discord replaces Copy text", t == "Copy for Discord", t)
            await p2.click("#exp-sub button[data-sub=rounds]"); await p2.wait_for_timeout(500)
            rb = await p2.locator("#res-discord").count()
            if rb:
                await p2.click("#res-discord"); await p2.wait_for_timeout(300)
                pre = await p2.text_content("#discord-dlg pre")
                check("round: a short summary titled by round, season and week", pre.startswith("**R") and "Season " in pre and len(pre) < 900, repr(pre[:200]) + f" len={len(pre)}")
            else: check("round results show Copy for Discord", False, "no #res-discord on the open round")
            await ctx2.close()
        check("no page errors", not errs, str(errs[:2]))
        await b.close()
    print(f"{sum(res)} / {len(res)}")
asyncio.run(main())
