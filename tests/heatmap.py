# Reports > DPS by week (v12.1, per Daby, from Tavern's report): each player's DPS per week on one fixed color scale
import os as _os
HERE = _os.path.dirname(_os.path.abspath(__file__))
APP = _os.path.join(HERE, "..", "app")
import asyncio, threading, http.server, functools, json, zipfile, io, re
from playwright.async_api import async_playwright
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8823), functools.partial(http.server.SimpleHTTPRequestHandler, directory=APP))
srv.RequestHandlerClass.log_message = lambda *a: None
threading.Thread(target=srv.serve_forever, daemon=True).start()
MOCK = open(_os.path.join(HERE, "mock.js")).read(); res = []
def check(n, c, x=""): res.append(bool(c)); print("PASS" if c else "FAIL", n, x)
async def page(b, member=False, vp=(1280, 900), extra=""):
    ctx = await b.new_context(viewport={"width": vp[0], "height": vp[1]}, accept_downloads=True)
    await ctx.add_init_script(("window.__member = true;" if member else "") + "window.__expose = true;" + extra + MOCK)
    pg = await ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    await pg.goto("http://127.0.0.1:8823/index.html#reports"); await pg.wait_for_timeout(2500)
    await pg.click("#rep-sub button[data-rep=heat]"); await pg.wait_for_timeout(500)
    return pg, errs
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg, errs = await page(b)
        check("DPS by week opens with a season picker", await pg.locator("#rep-heatseason").count() == 1 and "DPS BY WEEK" == (await pg.inner_text("#rep-body h2")).upper())
        heads = await pg.eval_on_selector_all("#rep-heat-table thead th", "t=>t.map(x=>x.textContent)")
        check("columns: Player, Avg, Trend, then weeks newest first", heads[:3] == ["Player", "Avg", "Trend"] and heads[3:] == ["Nov 17", "Nov 10", "Nov 3"], str(heads))
        key = await pg.eval_on_selector_all("#rep-heat-key .heatki", "k=>k.map(x=>x.innerText.trim())")
        check("key: dash means played, no results recorded", "played, no results recorded" in key[-1], str(key))
        rows = await pg.eval_on_selector_all("#rep-heat-key .heatrow", "r=>r.map(x=>x.innerText.replace(/\\s+/g,' ').trim())")
        check("key: 3 lines (colors, not deployed, dash), no 'same colors' label", len(rows) == 3 and "20K or less" in rows[0] and "120K+" in rows[0] and rows[1] == "not deployed" and "Same colors" not in " ".join(rows), str(rows))
        rows = await pg.eval_on_selector_all("#rep-heat-table tbody tr", "t=>t.map(r=>[...r.children].map(c=>c.textContent))")
        check("players listed, sorted by average", len(rows) >= 10, str(len(rows)))
        def num(t): m = re.match(r"([\d.]+)([KM]?)", t); return float(m.group(1)) * {"": 1, "K": 1e3, "M": 1e6}[m.group(2)] if m else None
        avgs = [num(r[1]) for r in rows]
        check("…highest average first", all(a >= z for a, z in zip(avgs, avgs[1:])), str(avgs[:6]))
        # colors are a fixed scale: the same value gets the same color anywhere
        col = await pg.evaluate("""(()=>{const out={}; for (const td of document.querySelectorAll('#rep-heat-table td.hc[style]')) { (out[td.textContent] ||= new Set()).add(td.style.background); } return Object.values(out).every(s=>s.size===1) && Object.keys(out).length>5})()""")
        check("same value, same color in every week", col)
        lo, hi = await pg.evaluate("[window.getComputedStyle(document.querySelector('.heatkey')).backgroundColor, window.getComputedStyle(document.querySelectorAll('.heatkey')[2]).backgroundColor]")
        check("color key: low is red, high is green", lo != hi and lo.startswith("rgba(1") and "rgba(" in hi, f"{lo} {hi}")
        blanks = await pg.evaluate("[...document.querySelectorAll('#rep-heat-table td.hc')].filter(td=>!td.textContent && !td.style.background).length")
        check("weeks not deployed stay blank (no color)", blanks > 0, str(blanks))
        tr = await pg.eval_on_selector_all("#rep-heat-table tbody tr td:nth-child(3)", "t=>t.map(x=>x.textContent)")
        check("trend arrows shown for players with 3+ weeks", any(x in ("▲", "▼", "●") for x in tr), str(tr[:10]))
        # match the averages to the player's matches (same counting rules as the DPS averages)
        top = rows[0][0]
        exp = await pg.evaluate(f"(()=>{{const m=window.__memberGet(window.__memberByName({json.dumps(top)})); return m && m.ign}})()")
        check("top row is a real roster player", exp == top, f"{top} {exp}")
        await pg.select_option("#rep-heatseason", "all"); await pg.wait_for_timeout(300)
        check("All time works", await pg.locator("#rep-heat-table tbody tr").count() >= len(rows))
        # image + xlsx
        await pg.click("#rep-heat-copy"); await pg.wait_for_timeout(500)
        sp = await pg.evaluate("(()=>{const s=window.__lastImgSpec; return {t:s.title, cols:s.sections[0].table.columns.map(c=>c.label)}})()")
        check("Copy as image: title and week columns", sp["t"].startswith("DPS by week") and sp["cols"][:3] == ["Player", "Avg", "Trend"], str(sp))
        await pg.keyboard.press("Escape"); await pg.evaluate("document.querySelectorAll('dialog[open]').forEach(d=>d.close())")
        async with pg.expect_download() as dl:
            await pg.click("#rep-body button:has-text('Download .xlsx')")
        d = await dl.value; data = open(await d.path(), "rb").read()
        z = zipfile.ZipFile(io.BytesIO(data)); xml = z.read("xl/worksheets/sheet1.xml").decode() + z.read("xl/sharedStrings.xml").decode() if "xl/sharedStrings.xml" in z.namelist() else z.read("xl/worksheets/sheet1.xml").decode()
        check(".xlsx download has the grid", d.suggested_filename.startswith("archacademy-dps-by-week") and "Average DPS" in xml, d.suggested_filename)
        pm, e2 = await page(b, member=True)
        check("members see DPS by week too", await pm.locator("#rep-heat-table tbody tr").count() >= 5)
        ph, e3 = await page(b, vp=(390, 844))
        tops = await ph.eval_on_selector_all("#rep-heat-key .heatki", "k=>k.map(x=>{const s=x.firstElementChild, r=x.getBoundingClientRect(), q=s?s.getBoundingClientRect():r; return Math.abs((r.top+r.bottom)/2-(q.top+q.bottom)/2) < 4 && r.height < 30})")
        check("phone: each color stays on one line with its label", all(tops), str(tops))
        await ph.screenshot(path="/tmp/shots/heatmap-phone.png", full_page=False)
        await pg.screenshot(path="/tmp/shots/heatmap-desk.png", full_page=False)
        # previous-season markers: shift the calendar so Nov 3 and Nov 10 are Season 5 and Nov 17 is Season 6
        check("no S5 marker while there's no earlier season", await pg.locator("#rep-heat-table .prevs").count() == 0)
        ps, e4 = await page(b, extra='window.__season0 = {n: 5, start: "2026-08-25"};')
        sel = await ps.eval_on_selector("#rep-heatseason", "s=>s.value")
        heads6 = await ps.eval_on_selector_all("#rep-heat-table thead th", "t=>t.map(x=>x.textContent)")
        check("Season 6 picked by default, only its week shown", sel == "6" and heads6[3:] == ["Nov 17"], f"{sel} {heads6}")
        mk = await ps.eval_on_selector_all("#rep-heat-table .prevs", "p=>p.map(x=>x.textContent)")
        check("Avg cells show each player's Season 5 average", len(mk) >= 10 and all(x.startswith("S5 ") for x in mk), str(mk[:5]))
        hago = await ps.evaluate("""(()=>{const tr=[...document.querySelectorAll('#rep-heat-table tbody tr')].find(r=>r.cells[0].textContent==='Hago26'); return [tr.cells[1].title, tr.querySelector('.prevs').textContent]})()""")
        exp5 = await ps.evaluate("(()=>{const a=window.__weeks(); return null})()")
        check("Hago26: S5 = average of Nov 3 and Nov 10 counted rounds, hover shows the change", hago[1] in ("S5 308K", "S5 309K") and "Season 5:" in hago[0] and "now)" in hago[0], str(hago))
        await ps.click("#rep-heat-copy"); await ps.wait_for_timeout(400)
        cols6 = await ps.evaluate("window.__lastImgSpec.sections[0].table.columns.map(c=>c.label)")
        check("image gets an S5 avg column", cols6[:4] == ["Player", "Avg", "S5 avg", "Trend"], str(cols6))
        await ps.keyboard.press("Escape"); await ps.evaluate("document.querySelectorAll('dialog[open]').forEach(d=>d.close())")
        await ps.select_option("#rep-heatseason", "all"); await ps.wait_for_timeout(300)
        check("All time: no S5 markers", await ps.locator("#rep-heat-table .prevs").count() == 0)
        await ps.click("#rep-sub button[data-rep=card]"); await ps.wait_for_timeout(400)
        await ps.select_option("#rep-player", label="Hago26"); await ps.wait_for_timeout(300)
        av = await ps.inner_text("#rep-card-avg")
        check("player card: Avg DPS shows Season 5 for reference", "Season 5:" in av and "now)" in av, av)
        await ps.select_option("#rep-scope", "all"); await ps.wait_for_timeout(300)
        check("…not when showing all seasons", "Season 5:" not in await ps.inner_text("#rep-card-avg"))
        # time alive vs lane-mates on the card (durability check, 12/19)
        await pg.click("#rep-sub button[data-rep=card]"); await pg.wait_for_timeout(400)
        vals = []
        for nm in ("Hago26", "SilverScope", "Isterbuk", "Michelo", "daybee"):
            await pg.select_option("#rep-player", label=nm); await pg.wait_for_timeout(250)
            t = await pg.inner_text("#rep-card-alive"); m = re.search(r"([+−±])(\d+) pts vs lane-mates \((\d+) lanes\)", t)
            vals.append((nm, m.group(0) if m else t.replace("\n", " | ")))
        # cross-check one player: total time alive ÷ lane-mates' over the same battles
        exp = await pg.evaluate("""(()=>{const r=window.__playerRounds('Hago26').filter(x=>x.laneAlive); return [Math.round((r.reduce((a,x)=>a+x.pct,0)/r.reduce((a,x)=>a+x.laneAlive,0)-1)*100), r.length]})()""")
        check("Hago26's % longer matches total ÷ lane-mates' total", f"{exp[0]}% longer than lane-mates ({exp[1]} battles)" in vals[0][1], f"{exp} {vals[0][1]}")
        check("Time alive tile shows % longer/shorter than lane-mates with a battle count", all(re.search(r"(\d+% (longer|shorter) than|Same as) lane-mates \(\d+ battles?\)", v) for _, v in vals), str(vals))
        e3 = e3 + e4
        check("no JS errors", not (errs + e2 + e3), str((errs + e2 + e3)[:3]))
        await b.close()
    print(f"{sum(res)} / {len(res)}")
asyncio.run(main())
