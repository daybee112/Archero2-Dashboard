# Copy images in the game style (v12.5, Daby 12/29): the recap's final ranking as the in-game ranking cards, notes split
# onto their own lines at " · ", the report card's lane key under Damage by round, and ⚓ in reports only for players
# who anchored a lane that week (the Roster keeps its top-5 marks)
import os as _os, json
HERE = _os.path.dirname(_os.path.abspath(__file__))
APP = _os.path.join(HERE, "..", "app")
import asyncio, threading, http.server, functools
from playwright.async_api import async_playwright
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8798), functools.partial(http.server.SimpleHTTPRequestHandler, directory=APP))
srv.RequestHandlerClass.log_message = lambda *a: None
threading.Thread(target=srv.serve_forever, daemon=True).start()
MOCK = open(_os.path.join(HERE, "mock.js")).read(); res = []
def check(n, c, x=""): res.append(bool(c)); print("PASS" if c else "FAIL", n, x)
async def img(pg, btn, label="Copy image"):
    await pg.evaluate("window.__lastImgSpec=null; window.__lastImgUrl=null"); await pg.click(btn)
    await pg.wait_for_timeout(300)
    if await pg.locator(f".copylist [role=menuitem]:text-is('{label}')").count(): await pg.click(f".copylist [role=menuitem]:text-is('{label}')")
    await pg.wait_for_timeout(1500)
    spec = json.loads(await pg.evaluate("JSON.stringify(window.__lastImgSpec)") or "null")
    url = await pg.evaluate("window.__lastImgUrl")
    if await pg.locator(".imgov").count(): await pg.click(".imgov button")
    return spec, url
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        ctx = await b.new_context(viewport={"width": 1200, "height": 900})
        await ctx.add_init_script("window.__expose = true;" + MOCK)
        pg = await ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto("http://127.0.0.1:8798/index.html#reports"); await pg.wait_for_timeout(2500)
        await pg.click("#rep-sub button[data-rep=recap]"); await pg.wait_for_timeout(500)
        spec, url = await img(pg, "#rep-discord")
        secs = spec["sections"] if spec else []
        st = next((s for s in secs if s.get("standings")), None)
        check("recap image: final ranking is the game-style cards section, first", st and secs[0] is not None and secs[0].get("standings") and st["heading"] in ("Final ranking", "Ranking so far"), str([list(s.keys()) for s in secs[:2]]))
        check("recap image: each ranking card has place, guild, points, flags, damage", st and all({"guild", "pts", "flags"} <= set(g) for g in st["standings"]), str(st and st["standings"][:1]))
        check("recap image: the record line is stat tiles", any(s.get("kpis") and s["kpis"][0]["label"] == "Record" for s in secs))
        check("recap image renders", bool(url) and url.startswith("data:image/png"))
        # ⚓ only for this week's anchors
        w = await pg.eval_on_selector("#rep-week", "s=>s.value")
        anchored = set(await pg.evaluate(f"""(()=>{{const w=window.__weeks().find(x=>x.id==='{w}')||{{}}; return (w.rounds||[]).flatMap(r=>['left','middle','right'].map(l=>r.our?.[l]?.anchor)).filter(Boolean)}})()"""))
        shown = set(t.replace("⚓", "").strip() for sec in secs for g in (sec.get("grid") or [sec]) if g and g.get("table") for row in g["table"]["rows"] for c in row for t in [c if isinstance(c, str) else (c or {}).get("text") or ""] if "⚓" in t)
        screen = set(t.replace("⚓", "").strip().split(". ", 1)[-1].strip() for t in await pg.eval_on_selector_all("#rep-body b, #rep-body .reprow span", "l=>l.map(x=>x.textContent).filter(t=>t.includes('⚓'))"))
        check("recap: ⚓ only on players who anchored a lane that week (image)", shown <= anchored if anchored else not shown, f"shown {sorted(shown)} anchored {sorted(anchored)}")
        check("recap: ⚓ only on players who anchored a lane that week (screen)", screen <= anchored if anchored else not screen, f"screen {sorted(screen)}")
        # report card: lane key under Damage by round, chart note without it; bottom notes split
        await pg.click("#rep-sub button[data-rep=card]"); await pg.wait_for_timeout(700)
        if await pg.locator("#rep-player").count():
            v = await pg.eval_on_selector("#rep-player", "s=>{const o=[...s.options].filter(o=>o.value); return (o.find(x=>x.text==='Hago26')||o[0]||{}).value}")
            if v: await pg.select_option("#rep-player", v); await pg.wait_for_timeout(700)
        spec, _ = await img(pg, "#rep-card-copy")
        by = {s.get("heading"): s for s in (spec or {}).get("sections", []) if s}
        ch, dm, sv = by.get("DPS by round"), by.get("Damage by round"), by.get("Survivability by round")
        check("card image: no lane key under the chart or Damage by round (Daby 12/29: not needed)", dm and not dm.get("notes") and not (ch and any("Lane:" in n for n in ch.get("notes", []))), str(dm and dm.get("notes")))
        check("card image: survivability notes are separate lines", sv and len(sv.get("notes", [])) >= 4, str(sv and sv.get("notes")))
        lane_p = await pg.evaluate("(()=>{const t=document.getElementById('rep-card-table'); const w=t&&t.closest('.tablewrap'); const n=w&&w.nextElementSibling; return n?n.textContent:''})()")
        check("card screen: no lane key under the Damage by round table", not lane_p.startswith("Lane:"), lane_p[:60])
        # trends: MVP notes split; sign-ups: notes as lines
        await pg.click("#rep-sub button[data-rep=trends]"); await pg.wait_for_timeout(700)
        spec, _ = await img(pg, "#rep-trend-copy")
        mv = next((s for s in spec["sections"] if s and (s.get("heading") or "").startswith("Weekly MVPs")), None)
        check("trends image: MVP notes split into lines, scoring one rule per line", mv and len(mv.get("notes", [])) == 4 and mv["notes"][1].startswith("• Lane MVP"), str(mv and mv.get("notes")))
        await pg.click("#rep-sub button[data-rep=signups]"); await pg.wait_for_timeout(700)
        spec, _ = await img(pg, "#rep-sign-copy")
        nt = [n for s in spec["sections"] if s for n in (s.get("notes") or [])]
        check("sign-ups image: key and assumed-weeks note as notes", len(nt) == 2 and "✓ registered" in nt[0], str(nt))
        await pg.click("#rep-sub button[data-rep=recap]"); await pg.wait_for_timeout(500)
        spec, _ = await img(pg, "#rep-discord")
        wm = next((s for s in spec["sections"] if s and (s.get("heading") or "").startswith("Weekly MVPs")), None)
        tks = next((s for s in spec["sections"] if s and s.get("heading") == "Takeaways"), None)
        check("recap image: takeaways as a bullet list (drawn in a panel), not markdown", tks and tks.get("bullets") and not tks.get("md"), str(tks)[:120])
        check("recap image: MVP points note is one rule per line", wm and wm.get("notes", [None])[0] == "How MVP points add up:" and len(wm["notes"]) == 4 and wm["notes"][1].startswith("• ") and not wm.get("note"), str(wm and wm.get("notes")))
        check("no page errors", not errs, str(errs[:2]))
        await b.close()
asyncio.run(main())
print(f"{sum(res)}/{len(res)} passed"); raise SystemExit(0 if all(res) else 1)
