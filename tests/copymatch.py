# Copy text and image match the screen (v12.5, Daby 12/27): the weekly recap's text has every section on screen and its
# takeaways (not the round notes); a round's results text is the Round results card; Trends and the Season recap agree
# on placements and MVP points; the Trends and player card images carry the screen's KPIs, MVPs and rounds table
import os as _os, re
HERE = _os.path.dirname(_os.path.abspath(__file__))
APP = _os.path.join(HERE, "..", "app")
import asyncio, re, threading, http.server, functools, json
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
        # Daby 12/28: the short weekly text it always was, plus the takeaways at the bottom (the image has the full tables)
        base = await pg.evaluate("window.__weekResultsMd(document.getElementById('rep-week').value)")
        # Daby 12/28: one Discord message; round notes / "What we learned" give way first when it's too long
        check("recap text = the weekly results text + takeaways, one message", md.split("\n")[0] == base.split("\n")[0] and "📌 **TAKEAWAYS**" in md and len(md) <= 2000, f"len={len(md)}")
        tk = await pg.eval_on_selector_all("#rep-takeaways li", "l=>l.map(x=>x.textContent.trim())")
        # all takeaways, unless even without round notes and "What we learned" they don't fit; then the first ones, in order
        kept = [t for t in tk if t in md]
        check("recap text carries the takeaways (all, unless they can't fit; then the round notes went first)", tk and kept == tk[:len(kept)] and kept, f"{len(kept)} of {len(tk)} takeaways")
        notes_kept = md.count("\n- ") - len(kept)
        check("recap text: takeaways win over round notes (all takeaways kept whenever the notes could make room)", len(kept) == len(tk) or notes_kept == 0, f"{notes_kept} note lines left")
        lens = await pg.evaluate("""(async()=>{const out=[]; const sel=document.getElementById('rep-week');
          for (const o of [...sel.options]) { sel.value=o.value; sel.dispatchEvent(new Event('change')); await new Promise(r=>setTimeout(r,400)); if (window.__recapMd) out.push([o.value, window.__recapMd().length]); } return out; })()""")
        check("every week's recap Copy text fits one Discord message", lens and all(n <= 2000 for _, n in lens), str(lens))
        # Trends and Season: same placements and MVP points
        await pg.click("#rep-sub button[data-rep=season]"); await pg.wait_for_timeout(600)
        smv = await pg.evaluate("window.__buildSeason(+document.getElementById('rep-season2').value).mvps.map(m=>[m.ign,m.pts])")
        await pg.click("#season-copy"); await pg.wait_for_timeout(250)
        sitems = await pg.eval_on_selector_all(".copylist [role=menuitem]", "l=>l.map(x=>x.textContent.replace(' ✓',''))"); await pg.keyboard.press("Escape")
        check("Season Copy text is one Discord message (no parts)", sitems == ["Copy text", "Copy image"], str(sitems))
        await pg.click("#rep-sub button[data-rep=trends]"); await pg.wait_for_timeout(600)
        tmv = await pg.eval_on_selector_all("#rep-trend-mvp .reprow", "l=>l.map(r=>[r.querySelector('b').textContent, +r.querySelector('.mvptally .muted').textContent.replace(/\\D/g,'')])")
        sd = dict(smv)
        check("Trends MVP points = Season recap points", tmv and all(sd.get(n) == v for n, v in tmv), f"trends {tmv} season {smv}")
        await pg.evaluate("window.__lastImgSpec=null"); await pg.click("#rep-trend-copy"); await pg.wait_for_timeout(1500)
        spec = json.loads(await pg.evaluate("JSON.stringify(window.__lastImgSpec)") or "null")
        if await pg.locator(".imgov").count(): await pg.click(".imgov button")
        secs = (spec or {}).get("sections", [])
        check("Trends image has the KPI boxes", any(s.get("kpis") for s in secs))
        check("Trends image has both charts", sum(1 for s in secs if s.get("chart")) == 2)
        check("Trends image: week table newest first like the screen", secs and next(s for s in secs if s.get("heading") == "Week by week")["table"]["rows"][0][0]["segs"][0]["text"] == (await pg.eval_on_selector("#rep-trend-table tbody tr td b", "b=>b.textContent")))
        check("Trends image has Weekly MVPs (when there are any)", not tmv or any((s.get("heading") or "").startswith("Weekly MVPs") for s in secs))
        await pg.click("#rep-sub button[data-rep=heat]"); await pg.wait_for_timeout(600)
        await pg.evaluate("window.__lastImgSpec=null"); await pg.click("#rep-heat-copy"); await pg.wait_for_timeout(1500)
        hs = json.loads(await pg.evaluate("JSON.stringify(window.__lastImgSpec)") or "null")
        if await pg.locator(".imgov").count(): await pg.click(".imgov button")
        scr = await pg.eval_on_selector_all("#rep-heat-table td[style*=background]", "l=>l.map(td=>td.style.background)")
        cells = [c for r in hs["sections"][0]["table"]["rows"] for c in r if isinstance(c, dict) and c.get("bg")]
        check("DPS by week image colors its cells like the screen", scr and len(cells) == len(scr), f"{len(cells)} vs {len(scr)}")
        # player card image: Damage by round with the screen's columns, every round
        await pg.click("#rep-sub button[data-rep=card]"); await pg.wait_for_timeout(500)
        await pg.select_option("#rep-scope", "all"); await pg.wait_for_timeout(400)
        n = await pg.locator("#rep-card-table tbody tr").count()
        await pg.evaluate("window.__lastImgSpec=null"); await pg.click("#rep-card-copy"); await pg.wait_for_timeout(1500)
        spec = json.loads(await pg.evaluate("JSON.stringify(window.__lastImgSpec)") or "null")
        if await pg.locator(".imgov").count(): await pg.click(".imgov button")
        t = next((s for s in (spec or {}).get("sections", []) if s.get("heading") == "Rounds"), None)
        scr = await pg.eval_on_selector_all("#rep-card-kpis > *", "l=>l.map(x=>{const two=x.querySelector('.kpi2'); return [x.children[0].textContent.trim(), two ? two.querySelector('b').textContent : x.children[1].textContent.trim()];})")
        tl = [(k["label"], k["value"]) for s2 in (spec or {}).get("sections", []) for k in (s2.get("kpis") or [])]
        check("card image: the eight tiles, same labels and values as the screen", len(tl) == 8 and [tuple(x) for x in scr] == tl, f"{tl[:2]} vs {scr[:2]}")
        check("card image: DPS by round chart and one Rounds table", any(s2.get("chart") for s2 in spec["sections"]) and not any(s2.get("heading") in ("Damage by round", "Survivability by round") for s2 in spec["sections"]))
        check("card image: Rounds table, same columns and rows as the screen", t and [c["label"] for c in t["table"]["columns"]] == ["Round", "Lane", "Damage", "DPS", "×lane", "Dmg taken", "×lane", "Healed", "×lane", "Time alive", "×lane"] and len(t["table"]["rows"]) == n, f"{n} rows on screen")
        # a played round: results text = the Round results card
        await pg.goto("http://127.0.0.1:8799/index.html#expedition"); await pg.wait_for_timeout(2000)
        await pg.click("#exp-sub button[data-sub=rounds]"); await pg.wait_for_timeout(500)
        # Daby 12/29: no separate Round results card on screen; the lane cards carry the results
        check("played round: no duplicate Round results card", await pg.locator(".briefing.results").count() == 0)
        if await pg.locator("#round-copy").count() and await pg.locator(".laneboard").count():
            await pg.evaluate("void (navigator.clipboard.writeText = () => Promise.reject(new Error('no')))")
            await pg.click("#round-copy"); await pg.click(".copylist [role=menuitem]:text-matches('^Copy results text')"); await pg.wait_for_timeout(200)
            pre = await pg.text_content("#discord-dlg pre"); await pg.keyboard.press("Escape")
            check("round results text: one Discord message with a scoreboard line per lane", len(pre) <= 2000 and len(re.findall(r"^(✅|❌|➖) \*\*(Left|Middle|Right)\*\* ", pre, re.M)) == 3, f"len={len(pre)}")
            await pg.click("#round-copy"); await pg.wait_for_timeout(250)
            ritems = await pg.eval_on_selector_all(".copylist [role=menuitem]", "l=>l.map(x=>x.textContent)"); await pg.keyboard.press("Escape")
            check("round results text is a single menu item (no parts)", sum(1 for x in ritems if x.startswith("Copy results text")) == 1 and not any(x.startswith("Copy results text, part") for x in ritems), str(ritems))
            check("round results text names each lane's anchor with its players", len(re.findall(r"^\*\*(Left|Middle|Right)\*\* · ⚓ ", pre, re.M)) == 3)
            # second pass (Daby 12/27): the lane board's lines, ours and theirs, are in the text and the image
            board = await pg.eval_on_selector_all(".laneboard .lanecard .small.muted", "l=>l.map(x=>x.textContent.trim()).filter(t=>/^⚓|^Avg DPS sum|^DPS est/.test(t))")
            await pg.evaluate("window.__lastImgSpec=null"); await pg.click("#round-copy"); await pg.click(".copylist [role=menuitem]:text-is('Copy results image')"); await pg.wait_for_timeout(1500)
            spec = json.loads(await pg.evaluate("JSON.stringify(window.__lastImgSpec)") or "null")
            if await pg.locator(".imgov").count(): await pg.click(".imgov button")
            subs = [t for sec in (spec or {}).get("sections", []) for g in (sec.get("grid") or []) if g for t in (g.get("sub") or [])]
            pairs = [[g.get("sub") for g in (sec.get("grid") or []) if g] for sec in spec["sections"] if sec.get("grid")]
            same = lambda a: a and len(a) == 2 and a[0].startswith("⚓") and "lane HP" in a[0] and "power" in a[0] and bool(a[1])
            check("round image: our and their summary lines say the same things", pairs and all(same(p[0]) and (len(p) < 2 or same(p[1]) or p[1] == ["Their lineup wasn't recorded."]) for p in pairs), str(pairs[:1]))
            check("round image tables: Player, Damage, DPS, Damage taken, Healed, Time", any(g and g.get("table") and [c["label"] for c in g["table"]["columns"]] == ["Player", "Damage", "DPS", "Damage taken", "Healed", "Time"] for sec in spec["sections"] for g in (sec.get("grid") or [])))
            nums = [c for sec in spec["sections"] for g in (sec.get("grid") or []) if g and g.get("table") for c in g["table"]["columns"][1:]]
            check("…number columns evenly weighted (Damage, DPS, Healed equal)", nums and len({c.get("w", 1) for c in nums if c["label"] in ("Damage", "DPS", "Healed")}) == 1, str([(c["label"], c.get("w", 1)) for c in nums[:5]]))
            plan = next((sec for sec in spec["sections"] if sec.get("heading") == "Plan"), None)
            check("…the plan is bullets, not one block", (plan is None and not spec.get("_hasStrategy")) or (plan and len(plan.get("bullets") or []) >= 1), str(plan)[:200])
        else: check("a played round to check", False)
        check("no page errors", not errs, str(errs[:2]))
        await b.close()
asyncio.run(main())
print(f"{sum(res)}/{len(res)} passed"); raise SystemExit(0 if all(res) else 1)
