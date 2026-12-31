# Reports tab (v12.0.0): seasons, weekly recap (snapshot, edit, rebuild, image, xlsx), incomplete presets (officers only)
import os as _os
HERE = _os.path.dirname(_os.path.abspath(__file__))
APP = _os.path.join(HERE, "..", "app")
import asyncio, threading, http.server, functools, json, zipfile, io
from playwright.async_api import async_playwright
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8794), functools.partial(http.server.SimpleHTTPRequestHandler, directory=APP))
srv.RequestHandlerClass.log_message = lambda *a: None
threading.Thread(target=srv.serve_forever, daemon=True).start()
MOCK = open(_os.path.join(HERE, "mock.js")).read(); res = []
def check(n, c, x=""): res.append(bool(c)); print("PASS" if c else "FAIL", n, x)
async def page(b, member=False, vp=(1280, 900), freeze=False):
    ctx = await b.new_context(viewport={"width": vp[0], "height": vp[1]}, accept_downloads=True)
    await ctx.add_init_script(("window.__member = true;" if member else "") + ("window.__freezeData = true;" if freeze else "") + "window.__expose = true;" + MOCK)
    pg = await ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    await pg.goto("http://127.0.0.1:8794/index.html#reports"); await pg.wait_for_timeout(2500)
    return pg, errs
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg, errs = await page(b)
        tabs = await pg.eval_on_selector_all("nav.tabs a", "a=>a.map(x=>x.innerText)")
        check("Reports is a main tab right after Expedition", tabs.index("Reports") == tabs.index("Expedition") + 1, str(tabs))
        tiles = await pg.eval_on_selector_all("#rep-sub button:not([hidden])", "b=>b.map(x=>x.innerText.replace(/\\s+/g,' ').trim())")
        check("officer sees all seven report tiles", tiles == ["📰 Weekly recap", "🏆 Season recap", "🪪 Player cards", "📈 Trends", "🟩 DPS by week", "📝 Sign-ups", "🧩 Presets"], str(tiles))
        # seasons
        opts = await pg.eval_on_selector_all("#rep-week option", "o=>o.map(x=>x.textContent)")
        grp = await pg.eval_on_selector_all("#rep-week optgroup", "g=>g.map(x=>x.label)")
        import re as _re0
        check("week picker (Daby 12/21, option C): 'Week 11 · Dec 15–21', grouped by season, no status tags", len(opts) >= 1 and all(_re0.fullmatch(r"Week \d{1,2} · [A-Z][a-z]{2} \d{1,2}–([A-Z][a-z]{2} )?\d{1,2}", o) for o in opts) and grp and all(g.startswith("Season ") for g in grp), str(opts[:3]) + str(grp))
        sw = [o for o in opts if "Nov 17" in o]
        check("Week of Nov 16 (stored Monday) is Nov 17–23, Season 5 week 7", sw and sw[0] == "Week 7 · Nov 17–23", str(opts))
        await pg.click("#tab-expedition"); await pg.wait_for_timeout(300)
        eo = await pg.eval_on_selector_all("#exp-week option", "o=>o.map(x=>x.textContent)")
        eg = await pg.eval_on_selector_all("#exp-week optgroup", "g=>g.map(x=>x.label)")
        check("Expedition's week picker matches the recap's exactly", eo == opts and eg == grp, str(eo[:3]))
        await pg.click("#tab-reports"); await pg.wait_for_timeout(300)
        # snapshot saved by the officer's visit
        await pg.wait_for_timeout(800)
        when = await pg.inner_text("#rep-body .titlewrap .small.muted")
        check("a complete week's recap is saved automatically", when.startswith("Saved") and "Test Officer" in when, when)
        kp = await pg.eval_on_selector_all("#rep-kpis .kpi > span:first-child", "s=>s.map(x=>x.innerText)")
        check("four headline stats incl. survivability and power rank in group", (lambda v: [str(_).upper() for _ in v])(kp) == (lambda v: [str(_).upper() for _ in v])(["Record", "Guild Avg DPS", "Survivability", "Power rank in group"]), str(kp))
        h3 = await pg.eval_on_selector_all("#rep-body h3", "h=>h.map(x=>x.textContent)")
        check("sections: rounds, top 10 damage dealers, top 10 tanks, most improved DPS and tanks, takeaways", "Rounds" in h3 and "Takeaways" in h3 and any(x.startswith("Top 10 damage dealers") for x in h3) and any(x.startswith("Top 10 tanks") for x in h3) and any(x.startswith("Most improved DPS") for x in h3) and any(x.startswith("Most improved tanks") for x in h3), str(h3))
        lists = await pg.evaluate("""(()=>{const g=document.getElementById('rep-players'); const L=[...g.children].map(d=>[d.querySelector('h3').firstChild.textContent, d.querySelectorAll('.reprow').length]); return L})()""")
        cap = {"Top 10": 10, "Personal bests": 10, "Lane MVPs": 3, "Season": 3}
        check("recap lists: top 10s hold up to 10, most improved and healers up to 5", all(1 <= n <= next((v for k, v in cap.items() if h.startswith(k)), 5) for h, n in lists), str(lists))
        check("phone order: damage dealers, most improved DPS, tanks, most improved tanks, healers, personal bests", [h for h, n in lists][:6] == ["Top 10 damage dealers", "Most improved DPS", "Top 10 tanks", "Most improved tanks", "Top healers", "Personal bests"][:len(lists[:6])] or [h for h, n in lists][:4] == ["Top 10 damage dealers", "Most improved DPS", "Top 10 tanks", "Most improved tanks"], str([h for h, n in lists]))
        pos = await pg.evaluate("""(()=>Object.fromEntries([...document.querySelectorAll('#rep-players > div')].map(d=>{const r=d.getBoundingClientRect(); return [d.className, [Math.round(r.left), Math.round(r.top)]]})))()""")
        check("desktop: damage beside tanks, improved DPS beside improved tanks", pos.get("rg-top", [0, 0])[1] == pos.get("rg-tanks", [0, 1])[1] and pos["rg-tanks"][0] > pos["rg-top"][0] and (("rg-up" not in pos) or ("rg-tanksup" not in pos) or pos["rg-up"][1] == pos["rg-tanksup"][1]), str(pos))
        tk = await pg.eval_on_selector_all("#rep-players .rg-tanks .reprow", "r=>r.map(x=>x.querySelector('.l1').innerText)")
        import re as _re
        al = [x for x in tk if x.startswith("Alive")]; ab = [x for x in tk if x.startswith("Absorbed")]
        av = [int(_re.search(r"(\d+)%", x).group(1)) for x in al]; bv = [float(_re.search(r"([\d.]+)x", x).group(1)) for x in ab]
        check("top tanks: 'Alive x% longer' first, best first, then 'Absorbed Nx damage' (everyone survived) by damage", tk and tk == al + ab and av == sorted(av, reverse=True) and all(v > 0 for v in av) and bv == sorted(bv, reverse=True) and all(v > 1 for v in bv), str(tk))
        ctx = await pg.eval_on_selector_all("#rep-players .rg-tanks .reprow .l3", "r=>r.map(x=>x.innerText)")
        check("…each tank row has damage taken / healing vs lane-mates as context", len(ctx) == len(tk) and all("vs lane-mates" in x for x in ctx), str(ctx[:3]))
        await pg.set_viewport_size({"width": 390, "height": 900}); await pg.wait_for_timeout(200)
        rz = await pg.evaluate("""(()=>[...document.querySelectorAll('#rep-players .rg-tanks .tankrow')].map(r=>{const lh=parseFloat(getComputedStyle(r.querySelector('.l1')).lineHeight)||20; const n=r.firstElementChild.getBoundingClientRect(), a=r.querySelector('.l1').getBoundingClientRect(), b=(r.querySelector('.l3')||r.querySelector('.l2')).getBoundingClientRect(), rr=r.getBoundingClientRect(); return Math.abs(n.top-a.top)<4 && n.height<lh*1.3 && a.height<lh*1.3 && b.height<lh*1.3 && b.top >= a.bottom - 1 && rr.height < lh*2.6+14}))()""")
        check("recap tanks on a phone: name beside rank and headline, battles + context on a 2nd line, at most 2 lines", rz and all(rz), str(rz))
        for vw in (360, 320):
            await pg.set_viewport_size({"width": vw, "height": 900}); await pg.wait_for_timeout(200)
            sw = await pg.evaluate("[document.documentElement.scrollWidth, document.documentElement.clientWidth]")
            check(f"recap fits a {vw}px phone: nothing pushes the page sideways", sw[0] <= sw[1], str(sw))
        lm = await pg.evaluate("""(()=>{const b=document.getElementById('rep-lanemvp'), p=document.getElementById('rep-players'); return b && {above: !!(b.compareDocumentPosition(p) & 4), anchors: b.innerText.includes('⚓'), rows: [...b.querySelectorAll('.mvptr:not(.mvphd)')].map(r=>{const rr=r.getBoundingClientRect(), ls=[...r.querySelectorAll('.mn')].map(x=>x.getBoundingClientRect()); return {h: Math.round(rr.height), lines: new Set(ls.map(x=>Math.round(x.top))).size, oneLine: ls.every(x=>x.height < 30)}})}})()""")
        check(f"lane MVPs on a {vw}px phone: above the player lists, no anchors, every row the same shape (round line + 3 lane lines)", lm and lm["above"] and not lm["anchors"] and all(r["lines"] == 3 and r["oneLine"] for r in lm["rows"]) and len({r["h"] for r in lm["rows"]}) == 1, str(lm))
        mvh = await pg.inner_text("#rep-lanemvp h3")
        check("lane MVPs count anchors (Daby 12/20)", "anchors not counted" not in mvh.lower(), mvh)
        await pg.set_viewport_size({"width": 1280, "height": 900}); await pg.wait_for_timeout(200)
        mv3 = await pg.evaluate("""(()=>{const b=document.getElementById('rep-mvps'); return b ? {n:b.querySelectorAll('.mvpcard').length, badges:[...b.querySelectorAll('.mvpbadge')].map(x=>x.getAttribute('aria-label')), t:[...b.querySelectorAll('.mvpcard')].map(c=>c.innerText.replace(/\\s+/g,' '))} : null})()""")
        check("recap: Weekly MVPs shows 3 targets (1st, 2nd, 3rd) with points and how", mv3 and mv3["n"] == 3 and [x.split(", ")[-1] for x in mv3["badges"]] == ["1st", "2nd", "3rd"] and all(" pts" in t for t in mv3["t"]), str(mv3))
        wm = await pg.evaluate("""(()=>{const out=[]; for (const w of window.__allWeeks()) { const M=window.__weekMvps(w.id); if (M) out.push(M.top.map(p=>p.pts)); } return out})()""")
        check("weekly MVPs: 3 per week, best points first", wm and all(len(x) <= 3 and x == sorted(x, reverse=True) for x in wm), str(wm)[:200])
        ob = await pg.evaluate("""(()=>{const o=document.getElementById('rep-officer'); return o ? {h:[...o.querySelectorAll('h3')].map(h=>h.firstChild.textContent), a:o.querySelectorAll('.reprow').length, t:o.innerText.slice(0,60)} : null})()""")
        check("officers see Anchor check and Watch list, marked officers only", ob and ob["h"] == ["Anchor check", "Watch list"] and "Officers only" in ob["t"], str(ob))
        wl = await pg.evaluate("""(()=>{const W=window.__officerRecap; if(!W) return null; const r=[]; for (const w of window.__allWeeks()) { const o=W(w); for (const p of o.watch) r.push([p.ign, +(p.avg/p.usual).toFixed(2)]); } return r})()""")
        check("watch list: only players 30%+ below their own average", wl is not None and all(v <= 0.7 for _, v in wl), str(wl)[:200])
        tk = await pg.eval_on_selector_all("#rep-takeaways li", "l=>l.map(x=>x.innerText)")
        check("takeaways are prefilled and detailed", len(tk) >= 5 and tk[0].startswith("Went "), str(tk)[:300])
        # edit takeaways, then rebuild needs a second tap
        await pg.click("#rep-body button:has-text('Edit takeaways')"); await pg.fill("#rep-takeaways textarea", "- Custom line one\n- Custom line two")
        await pg.click("#rep-takeaways button:has-text('Save takeaways')"); await pg.wait_for_timeout(500)
        tk2 = await pg.eval_on_selector_all("#rep-takeaways li", "l=>l.map(x=>x.innerText)")
        when2 = await pg.inner_text("#rep-body .titlewrap .small.muted")
        check("officer edits the takeaways", tk2 == ["Custom line one", "Custom line two"] and "takeaways edited" in when2, str(tk2) + when2)
        await pg.click("#rep-rebuild"); await pg.wait_for_timeout(200)
        check("rebuild over edited takeaways asks for a second tap", "Tap again" in await pg.inner_text("#rep-rebuild"))
        await pg.click("#rep-rebuild"); await pg.wait_for_timeout(600)
        tk3 = await pg.eval_on_selector_all("#rep-takeaways li", "l=>l.map(x=>x.innerText)")
        check("…second tap rebuilds with fresh takeaways", tk3 and tk3[0].startswith("Went "), str(tk3)[:120])
        # image
        await pg.click("#rep-discord"); await pg.click(".copylist [role=menuitem]:text-is('Copy image')"); await pg.wait_for_timeout(600)
        sp = await pg.evaluate("(()=>{const s=window.__lastImgSpec; return {t:s.title, sub:s.subtitle, heads:s.sections.flatMap(x=>x.grid?x.grid.filter(Boolean):[x]).map(x=>x.heading||'').filter(Boolean), grids:s.sections.filter(x=>x.grid).map(x=>x.grid.filter(Boolean).map(g=>g.heading)), first:(s.sections[0].grid?s.sections[0].grid[0]:s.sections[0]).heading, lanes:(s.sections.flatMap(x=>x.grid?x.grid.filter(Boolean):[x]).find(x=>x.heading==='Rounds')||{table:{rows:[[0,{}]]}}).table.rows[0][1]}})()")
        check("recap image: title, season, final ranking first", "recap" in sp["t"] and "Season 5" in sp["t"] and "–" in sp["sub"] and "Takeaways" in sp["heads"] and sp["first"] in ("Final ranking", "Ranking so far"), str(sp)[:300])
        check("recap image: game-style ranking cards on top, then rounds, player tables two to a row (Daby 12/29)", sp["grids"] == [["Rounds"], ["Top 10 damage dealers", "Top 10 tanks"], ["Most improved DPS", "Most improved tanks"], ["Personal bests", "Top healers"]], str(sp["grids"]))
        check("recap image: Weekly MVPs table right after the headline numbers, with target badges", "Weekly MVPs" in sp["heads"] or "Weekly MVPs (so far)" in sp["heads"], str(sp["heads"]))
        check("recap image: lane MVPs table, no officer-only sections", any(h.startswith("Lane MVPs") for h in sp["heads"]) and not any(h in ("Anchor check", "Watch list") for h in sp["heads"]), str(sp["heads"]))
        segs = (sp["lanes"] or {}).get("segs") or []
        check("recap image: rounds' lanes colored (green won, red lost)", len(segs) == 3 and all(x["color"] in ("good", "bad", "muted") for x in segs) and any(x["color"] != "muted" for x in segs), str(segs))
        # the drawn image: side-by-side tables make it shorter than stacking them would
        hh = await pg.evaluate("(()=>{const im=new Image(); im.src=window.__lastImgUrl; return new Promise(r=>im.onload=()=>r([im.width, im.height]))})()")
        check("recap image renders (2x, 1000 wide)", hh[0] == 2000 and hh[1] > 600, str(hh))
        await pg.keyboard.press("Escape"); await pg.evaluate("document.querySelectorAll('dialog[open]').forEach(d=>d.close())")
        # xlsx
        async with pg.expect_download() as dl:
            await pg.click("#rep-body button:has-text('Download .xlsx')")
        path = await (await dl.value).path(); data = open(path, "rb").read()
        import openpyxl
        wb = openpyxl.load_workbook(io.BytesIO(data))
        check("recap .xlsx opens with 12 sheets (no officer-only ones)", wb.sheetnames == ["Summary", "Ranking", "Rounds", "Weekly MVPs", "Top damage dealers", "Top tanks", "Top healers", "Personal bests", "Lane MVPs", "Most improved tanks", "Most improved DPS", "Takeaways"], str(wb.sheetnames))
        check("…with data and a bold header row", wb["Rounds"].max_row >= 2 and wb["Rounds"]["A1"].font.b, str(wb["Rounds"].max_row))
        # picker changes week
        if len(opts) > 1:
            await pg.select_option("#rep-week", index=1); await pg.wait_for_timeout(300)
            check("picking another week shows its recap", (await pg.eval_on_selector("#rep-week", "s=>s.selectedIndex")) == 1)
        # every week is in the picker; a week without results says so
        opts2 = await pg.eval_on_selector_all("#rep-week option", "o=>o.map(x=>x.textContent)")
        check("weeks without results are listed too", len(opts2) == len(opts), str(opts2))
        # ranking like the game's results screen
        await pg.select_option("#rep-week", index=0); await pg.wait_for_timeout(300)
        st = await pg.eval_on_selector_all("#rep-standings .stand", "s=>s.map(x=>[x.querySelector('.splace').innerText, x.querySelector('.sname').innerText, x.querySelector('.sstats').innerText.replace(/\\s+/g,' ')])")
        check("ranking: places, guilds, points, flags, total damage", len(st) == 4 and st[0][0] == "1st" and "points" in st[0][2] and "flags" in st[0][2] , str(st))
        check("…our guild is highlighted", await pg.locator("#rep-standings .stand.us .sname:text-is('ArchAcademy')").count() == 1)
        await pg.click("#rep-discord"); await pg.click(".copylist [role=menuitem]:text-is('Copy image')"); await pg.wait_for_timeout(500)
        heads = await pg.evaluate("window.__lastImgSpec.sections.flatMap(x=>x.grid?x.grid.filter(Boolean):[x]).map(x=>x.heading||'')")
        check("…and in the image", any(h in ("Final ranking", "Ranking so far") for h in heads), str(heads))
        await pg.keyboard.press("Escape"); await pg.evaluate("document.querySelectorAll('dialog[open]').forEach(d=>d.close())")
        # presets report
        await pg.click("#rep-sub button[data-rep=presets]"); await pg.wait_for_timeout(300)
        summ = await pg.inner_text("#rep-presets-summary")
        check("presets report summary", "players have gaps" in summ, summ)
        hd = await pg.eval_on_selector_all("#rep-presets-table thead th", "t=>t.map(x=>x.innerText)")
        check("checklist columns", (lambda v: [str(_).upper() for _ in v])(hd) == (lambda v: [str(_).upper() for _ in v])(["Player", "Chars", "Gear", "Runes", "Myst", "Behav"]), str(hd))
        det = await pg.eval_on_selector_all("#rep-presets-table tr.detrow", "t=>t.map(x=>x.innerText)")
        check("every row has a detail line", len(det) > 0 and all(("Missing:" in d) or ("Nothing to fill in" in d) for d in det), str(det[:2]))
        # tags at the top filter the list
        chips = await pg.eval_on_selector_all("#rep-body .fchip", "c=>c.map(x=>x.innerText)")
        check("filter tags, no lock emoji on the etched tag", len(chips) == 6 and chips[-1].endswith("3rd etched slot locked") and "🔒" not in chips[-1], str(chips))
        n_all = await pg.locator("#rep-presets-table tbody tr:not(.detrow)").count()
        await pg.click("#rep-body .fchip[data-f=myst]"); await pg.wait_for_timeout(200)
        n_f = await pg.locator("#rep-presets-table tbody tr:not(.detrow)").count()
        want = int(chips[1].split()[0])
        check("tapping a tag filters to those players", n_f == want and await pg.get_attribute("#rep-body .fchip[data-f=myst]", "aria-pressed") == "true", f"{n_all} -> {n_f} (tag says {want})")
        await pg.click("#rep-body .fchip[data-f=myst]"); await pg.wait_for_timeout(200)
        check("…tapping it again shows everyone", await pg.locator("#rep-presets-table tbody tr:not(.detrow)").count() == n_all)
        # no per-row lock button; the name opens their Expedition preset, where officers set the lock
        check("no lock button on report rows", await pg.locator("#rep-presets-table .detrow button").count() == 0)
        first = await pg.eval_on_selector("#rep-presets-table tbody tr:first-child b", "b=>b.innerText")
        await pg.click("#rep-presets-table tbody tr:first-child b button"); await pg.wait_for_timeout(700)
        on_roster = await pg.evaluate("!document.querySelector('#view-roster').hidden && !!document.querySelector('#mp-preset')")
        mp = await pg.inner_text("#member-panel")
        check("tapping a name opens their Expedition preset on the Roster tab", on_roster and first.upper() in mp.upper(), first)
        if "not unlocked yet." not in await pg.inner_text("#member-panel"):
            await pg.click("#mp-etched-lock"); await pg.wait_for_timeout(700)
        check("officer marks the 3rd etched slot on the profile", "not unlocked yet" in await pg.inner_text("#member-panel"))
        await pg.goto("http://127.0.0.1:8794/index.html#reports"); await pg.wait_for_timeout(1500)
        await pg.click("#rep-sub button[data-rep=presets]"); await pg.wait_for_timeout(300)
        row = await pg.evaluate("(n)=>{const r=[...document.querySelectorAll('#rep-presets-table tbody tr:not(.detrow)')].find(r=>r.querySelector('b').innerText===n); return r? [r.children[3].innerText, r.nextElementSibling.innerText] : null}", first)
        check("…and the report counts their runes out of 12 with 🔒", row and "/12🔒" in row[0] and "3rd etched" in row[1], str(row))
        # inferred: a profile with exactly 2 etched runes means the slot isn't unlocked; an officer's "unlocked" wins
        inf = await pg.evaluate("""(async(first)=>{ const db = await window.claude.use("db");
            const names=[...document.querySelectorAll('#rep-presets-table tbody tr:not(.detrow) b')].map(x=>x.innerText).filter(n=>n!==first);
            const d = window.__memberGet(window.__memberByName(names[names.length-1])); delete d.etched3Locked;
            d.mainBuild = d.mainBuild || {}; d.mainBuild.runes = d.mainBuild.runes || {}; d.mainBuild.runes.etched = [{name:"A",q:"Legendary"},{name:"B",q:"Legendary"}];
            await db.doc('roster/'+d.id).set(d); return d.ign; })""", first)
        await pg.wait_for_timeout(600)
        row2 = await pg.evaluate("(n)=>{const r=[...document.querySelectorAll('#rep-presets-table tbody tr:not(.detrow)')].find(r=>r.querySelector('b').innerText===n); return r? r.children[3].innerText : null}", inf)
        check("2 etched runes on the profile = 3rd slot taken as locked (no officer tap needed)", row2 and "🔒" in row2, f"{inf}: {row2}")
        # a player with no preset at all shows under every "missing" tag, not just "no preset"
        np = await pg.evaluate("""(async(skip)=>{ const db = await window.claude.use("db");
            const names=[...document.querySelectorAll('#rep-presets-table tbody tr:not(.detrow) b')].map(x=>x.innerText).filter(n=>n!==skip[0]&&n!==skip[1]);
            const d = window.__memberGet(window.__memberByName(names[0])); d.preset = {}; await db.doc('roster/'+d.id).set(d); return d.ign; })""", [first, inf])
        await pg.wait_for_timeout(600); seen = []
        for f in ["none", "myst", "chars", "gear", "runes"]:
            await pg.click(f"#rep-body .fchip[data-f={f}]"); await pg.wait_for_timeout(150)
            if np in await pg.eval_on_selector_all("#rep-presets-table tbody tr:not(.detrow) b", "b=>b.map(x=>x.innerText)"): seen.append(f)
            await pg.click(f"#rep-body .fchip[data-f={f}]"); await pg.wait_for_timeout(150)
        check("a player with no preset shows under every missing tag", seen == ["none", "myst", "chars", "gear", "runes"], f"{np}: {seen}")
        # copy table (clipboard)
        await pg.context.grant_permissions(["clipboard-read", "clipboard-write"])
        await pg.click("#rep-presets-copy"); await pg.click(".copylist [role=menuitem]:has-text('Copy table') >> nth=0"); await pg.wait_for_timeout(200)
        clip = await pg.evaluate("navigator.clipboard.readText()")
        check("Copy table: a header plus one line per player with what's missing", clip.startswith("Incomplete Expedition presets") and "\n- " in clip, clip[:160])
        await pg.wait_for_timeout(2100); await pg.click("#rep-presets-copy"); await pg.click(".copylist [role=menuitem]:has-text('Copy names')"); await pg.wait_for_timeout(200)
        names = await pg.evaluate("navigator.clipboard.readText()")
        check("Copy names: comma-separated names", "," in names and "\n" not in names, names[:80])
        async with pg.expect_download() as dl:
            await pg.click("#rep-body button:has-text('Download .xlsx')")
        wb = openpyxl.load_workbook(io.BytesIO(open(await (await dl.value).path(), "rb").read()))
        ws = wb.active
        check("presets .xlsx has a row per listed player", ws.max_row == len(det) + 1 and ws["I1"].value == "Missing", f"{ws.max_row} rows")
        await pg.set_viewport_size({"width": 390, "height": 900}); await pg.wait_for_timeout(200)
        await pg.screenshot(path="/tmp/shots/reports-presets-phone.png", full_page=False)
        await pg.click("#rep-sub button[data-rep=recap]"); await pg.wait_for_timeout(300)
        await pg.select_option("#rep-week", index=0); await pg.wait_for_timeout(300); await pg.screenshot(path="/tmp/shots/reports-recap-phone.png", full_page=True)
        check("no page errors (officer)", not errs, str(errs[:2]))
        # read-only database records (as on the real platform): a saved recap without the ranking still shows
        pf, errf = await page(b, freeze=True)
        await pf.evaluate("""(async()=>{ const db = await window.claude.use("db"); const ids=[...window.__store.keys()].filter(k=>k.startsWith('reports/recap-'));
            for (const k of ids) { const d = JSON.parse(JSON.stringify(window.__store.get(k))); delete d.data.standings; await db.doc(k).set(d); } })()"""); await pf.wait_for_timeout(800)
        kf = await pf.locator("#rep-kpis .kpi").count()
        check("recap shows with read-only records (the blank-recap bug)", kf == 4 and not errf, f"{kf} {errf[:1]}")
        # current week: none yet vs partial
        pi, erri = await page(b)
        prog = await pi.evaluate("""(async()=>{ const db = await window.claude.use("db"); const w = window.__weeks().find(w => (w.rounds||[]).some(r=>r.result));
            const { rounds, label, ...h } = w; await db.doc('expedition/'+w.id).set({ ...h, final:false, standings:[] });
            for (const r of rounds) await db.doc('expedition/'+w.id+'/rounds/'+r.n).set(r.n===rounds[0].n ? r : { n:r.n, opponent:r.opponent, status:'planned', result:null, our:{left:{players:[]},middle:{players:[]},right:{players:[]}} });
            return [w.id, rounds.length]; })()""")
        await pi.wait_for_timeout(500)
        await pi.select_option("#rep-week", prog[0]); await pi.wait_for_timeout(400)
        part = await pi.locator("#rep-partial").count() and await pi.inner_text("#rep-partial")
        check("a week with some rounds in shows the results with a 'partial' note", part and "Partial results: 1 of 3" in part and await pi.locator("#rep-kpis").count() == 1, str(part))
        await pi.evaluate("""(async(id)=>{ const db = await window.claude.use("db"); const w = window.__weeks().find(w=>w.id===id);
            for (const r of w.rounds) await db.doc('expedition/'+id+'/rounds/'+r.n).set({ n:r.n, opponent:r.opponent, status:'planned', result:null, our:{left:{players:[]},middle:{players:[]},right:{players:[]}} }); })""", prog[0])
        await pi.wait_for_timeout(500); await pi.select_option("#rep-week", prog[0]); await pi.wait_for_timeout(400)
        nr = await pi.inner_text("#rep-noresults")
        check("the current week with nothing in yet says it's in progress", nr.startswith("This week is still in progress"), nr)
        # ---- player report card ----
        pc, errc = await page(b, vp=(390, 900))
        await pc.click("#rep-sub button[data-rep=card]"); await pc.wait_for_timeout(500)
        ck = await pc.eval_on_selector_all("#rep-card-kpis .kpi > span:first-child", "s=>s.map(x=>x.innerText)")
        check("player card: damage and survivability stats", (lambda v: [str(_).upper() for _ in v])(ck) == (lambda v: [str(_).upper() for _ in v])(["Avg DPS", "Best round DPS", "Lanes won", "Time alive", "Damage taken / s", "Healing / s", "Sustain", "Trade ratio"]), str(ck))
        sub = await pc.inner_text("#rep-card-kpis .kpi:first-child")
        check("…each compared with the guild median", "guild median" in sub, sub)
        nrow = await pc.locator("#rep-card-table tbody tr").count()
        check("player card: a row per round and a DPS chart", nrow >= 3 and await pc.locator("#rep-card-chart circle").count() >= 3, str(nrow))
        sh = await pc.eval_on_selector_all("#rep-card-table thead th", "t=>t.map(x=>x.innerText.trim().toUpperCase())")
        check("player card: one round table with damage and survival together (Daby 12/31)", sh == ["ROUND", "LANE", "DAMAGE", "DPS", "×LANE", "DAMAGE TAKEN", "×LANE", "HEALED", "×LANE", "TIME ALIVE", "×LANE"] and await pc.locator("#rep-card-surv").count() == 0, str(sh))
        two = await pc.eval_on_selector_all("#rep-card-avg .kpi2 > span", "l=>l.map(x=>x.innerText.replace(/\\s+/g,' '))")
        check("Avg DPS tile: two bold figures, the scope's average and its last 6 rounds", len(two) == 2 and "Last" in two[1] and await pc.locator("#rep-card-avg .kpi2 b").count() == 2, str(two))
        check("best round's row is highlighted", await pc.locator("#rep-card-table tbody tr.bestrow").count() == 1)
        check("no sign-up note on the card", await pc.locator("#rep-card-signups").count() == 0)
        # every season is pickable, newest first, plus All seasons; it opens on a season with rounds (Daby 12/30)
        opts = await pc.eval_on_selector("#rep-scope", "s => [...s.options].map(o => o.value)")
        check("season picker lists every season, newest first, then All seasons", len(opts) >= 2 and opts[-1] == "all" and all(o.startswith("s") for o in opts[:-1]) and [int(o[1:]) for o in opts[:-1]] == sorted([int(o[1:]) for o in opts[:-1]], reverse=True), str(opts))
        check("opens on a season the player has rounds in", (await pc.input_value("#rep-scope")).startswith("s") and await pc.locator("#rep-card-empty").count() == 0, await pc.input_value("#rep-scope"))
        if len(opts) > 2:
            await pc.select_option("#rep-scope", opts[1]); await pc.wait_for_timeout(300)
            check("an older season can be picked", await pc.input_value("#rep-scope") == opts[1] and f"Season {opts[1][1:]}" in await pc.inner_text("#rep-body"))
        await pc.select_option("#rep-scope", "all"); await pc.wait_for_timeout(300)
        check("scope switch to all seasons", await pc.input_value("#rep-scope") == "all" and await pc.locator("#rep-card-table tbody tr").count() >= nrow)
        others = await pc.eval_on_selector_all("#rep-player option", "o=>o.map(x=>x.value)")
        await pc.select_option("#rep-player", others[-1]); await pc.wait_for_timeout(300)
        check("pick another player", await pc.input_value("#rep-player") == others[-1])
        await pc.click("#rep-card-copy"); await pc.wait_for_timeout(500)
        sp = await pc.evaluate("(()=>{const s=window.__lastImgSpec; return {t:s.title, h:s.sections.map(x=>x.heading||'').filter(Boolean)}})()")
        # Daby 12/29: the screen's tiles, DPS chart, Damage by round and Survivability by round (the summary tables are gone)
        check("player card image: tiles, DPS chart, one Rounds table", "report card" in sp["t"] and all(h in sp["h"] for h in ["DPS by round", "Rounds"]) and "Damage by round" not in sp["h"], str(sp))
        await pc.evaluate("document.querySelectorAll('dialog[open]').forEach(d=>d.close())")
        wid = await pc.evaluate("document.documentElement.scrollWidth")
        check("player card fits a phone (no sideways scroll)", wid <= 392, str(wid))
        # ---- trends ----
        await pc.click("#rep-sub button[data-rep=trends]"); await pc.wait_for_timeout(500)
        tk = await pc.eval_on_selector_all("#rep-trend-kpis .kpi > span:first-child", "s=>s.map(x=>x.innerText)")
        check("trends: record, avg rank this season, DPS, survivability", (lambda v: [str(_).upper() for _ in v])(tk) == (lambda v: [str(_).upper() for _ in v])(["Record", "Avg rank this season", "Guild Avg DPS", "Survivability"]), str(tk))
        gf = await pc.inner_text("#rep-trend-kpis .kpi:nth-child(2)")
        check("avg rank reads 'x of 4' with a short count of each rank", " of 4" in gf and "×" in gf and "Ranked" not in gf, gf)
        th = await pc.eval_on_selector_all("#rep-trend-table thead th", "t=>t.map(x=>x.innerText)")
        check("week-by-week headers", (lambda v: [str(_).upper() for _ in v])(th) == (lambda v: [str(_).upper() for _ in v])(["Week", "Record", "Lanes", "Rank", "DPS", "Alive", "Registered"]), str(th))
        mid = await pc.evaluate("(()=>[...document.querySelectorAll('#rep-trend-table th')].filter(h=>{const r=document.createRange(); r.selectNodeContents(h); return [...r.getClientRects()].length>1 && !h.innerText.includes(' ')}).map(h=>h.innerText))()")
        check("no header breaks inside a word", not mid, str(mid))
        await pc.select_option("#rep-season", "all"); await pc.wait_for_timeout(300)
        check("trends: all-time option", await pc.input_value("#rep-season") == "all" and "All time" in await pc.inner_text("#rep-body"))
        tanks = await pc.eval_on_selector_all("#rep-trend-tanks .reprow", "r=>r.map(x=>x.innerText)")
        h3t = await pc.eval_on_selector_all("#rep-body h3", "h=>h.map(x=>x.textContent)")
        check("top 10 damage dealers and top 10 tanks", any(h.startswith("Top 10 damage dealers") for h in h3t) and any(h.startswith("Top 10 tanks") for h in h3t), str(h3t))
        # player card chart: x labels never overlap (Daby 12/19)
        await pc.click("#rep-sub button[data-rep=card]"); await pc.wait_for_timeout(300)
        for nm in ("Hago26", "SilverScope", "daybee"):
            await pc.select_option("#rep-player", label=nm); await pc.wait_for_timeout(200)
            ov = await pc.evaluate("""(()=>{const ls=[...document.querySelectorAll('#rep-card-chart text.xlbl')].map(t=>t.getBBox()).sort((a,b)=>a.x-b.x); let o=0; for(let i=1;i<ls.length;i++) if(ls[i].x < ls[i-1].x+ls[i-1].width+2) o++; const vb=document.querySelector('#rep-card-chart').viewBox.baseVal; return [ls.length, o, ls.length ? Math.round(ls[ls.length-1].x+ls[ls.length-1].width) <= vb.width : true]})()""")
            check(f"player card chart ({nm}): x labels don't overlap and stay inside", ov[0] >= 2 and ov[1] == 0 and ov[2], str(ov))
        await pc.click("#rep-sub button[data-rep=trends]"); await pc.wait_for_timeout(300)
        # tanks ranked by time alive vs lane-mates (12/19), 3+ battles, best first
        import re as _re
        def _lm(x):
            m = _re.search(r"(\d+)% (longer|shorter) than lane-mates", x); return (int(m.group(1)) * (1 if m.group(2) == "longer" else -1)) if m else (0 if "same as lane-mates" in x else None)
        lm = [_lm(x) for x in tanks]; nb = [int(_re.search(r"(\d+) battles?", x).group(1)) for x in tanks]
        # phones (Daby 12/19): rank + name on one line with the %, details on a 2nd line, never more than 2 lines
        rowsz = await pc.evaluate("""(()=>[...document.querySelectorAll('#rep-trend-tanks .reprow')].map(r=>{const lh=parseFloat(getComputedStyle(r.querySelector('.l1')).lineHeight)||20; const n=r.firstElementChild.getBoundingClientRect(), a=r.querySelector('.l1').getBoundingClientRect(), b=r.querySelector('.l2').getBoundingClientRect(); return [Math.abs(n.top-a.top)<4 && n.height<lh*1.3, b.height<lh*1.3, Math.round(r.getBoundingClientRect().height)]}))()""")
        check("tanks (phone): name beside rank and %, each row at most 2 lines", rowsz and all(x[0] and x[1] for x in rowsz), str(rowsz[:4]))
        h3s = await pc.eval_on_selector_all("#rep-trend-top-h .h3sub, #rep-trend-tanks-h .h3sub", "s=>s.map(x=>[x.textContent, getComputedStyle(x).display])")
        check("trends: headings put the (note) on its own line", h3s == [["(avg DPS, 3+ battles)", "block"], ["(time alive vs lane-mates, 3+ battles)", "block"]], str(h3s))
        nts = await pc.eval_on_selector_all("#rep-body .notes", "n=>n.map(x=>[x.id, x.querySelectorAll('p').length])")
        check("trends: notes split and placed by section", [n[0] for n in nts] == ["rep-trend-note-weeks", "rep-trend-note-mvp", "rep-trend-note-dps", "rep-trend-note-tanks"] and all(n[1] >= 1 for n in nts), str(nts))
        # phones: the battle count starts a second line (Daby 12/19)
        tl = await pc.evaluate("(()=>{const r=document.querySelector('#rep-trend-tanks .tankline'); const a=r.querySelector('.l1').getBoundingClientRect(), b=r.querySelector('.l2').getBoundingClientRect(); return [b.top >= a.bottom - 1, getComputedStyle(r.querySelector('.l2'),'::before').content]})()")
        check("tanks (phone): battle count starts a second line, no stray ·", tl == [True, 'none'], str(tl))
        await pc.set_viewport_size({"width": 1280, "height": 900}); await pc.wait_for_timeout(200)
        tl = await pc.evaluate("(()=>{const r=document.querySelector('#rep-trend-tanks .tankline'); const a=r.querySelector('.l1').getBoundingClientRect(), b=r.querySelector('.l2').getBoundingClientRect(); return [b.top >= a.bottom - 1, getComputedStyle(r.querySelector('.l2'),'::before').content]})()")
        check("tanks (desktop): one line with a · separator", tl == [False, '" · "'], str(tl))
        await pc.set_viewport_size({"width": 390, "height": 900}); await pc.wait_for_timeout(200)
        check("tanks: ranked by % longer than lane-mates, 3+ battles each", tanks and None not in lm and lm == sorted(lm, reverse=True) and min(nb) >= 3, str(tanks[:3]))
        wk = await pc.eval_on_selector_all("#rep-trend-table tbody tr td:first-child b", "b=>b.map(x=>x.innerText)")
        check("trends: weeks as 'Nov 17' dates, newest first", wk and all(not w.startswith("Week") for w in wk) and wk == sorted(wk, key=lambda x: (["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"].index(x[:3]), int(x[4:])), reverse=True), str(wk))
        top = await pc.eval_on_selector_all("#rep-trend-top .reprow", "r=>r.map(x=>x.innerText)")
        check("trends: top 10 with at least 3 battles each", 0 < len(top) <= 10 and all(int(t.split(" battles")[0].split("· ")[-1]) >= 3 for t in top), str(top[:2]))
        check("trends: DPS chart", await pc.locator("#rep-trend-chart circle").count() >= 2)
        # ---- sign-ups (officers) from the preset screens' lists ----
        reg = await pc.evaluate("""(async()=>{ const db = await window.claude.use("db"); const w = window.__weeks().find(w => (w.rounds||[]).some(r=>r.result && (r.stats||[]).length));
            const r = w.rounds[0], names = (r.stats||[]).map(s=>s.ign), absent = window.__weeks().flatMap(x=>(x.rounds||[]).flatMap(rr=>(rr.stats||[]).map(s=>s.ign))).find(n=>!names.includes(n)) ;
            const { rounds, label, ...h } = w; await db.doc('expedition/'+w.id).set(h);
            for (const x of rounds.slice(1)) await db.doc('expedition/'+w.id+'/rounds/'+x.n).set(x);
            await db.doc('expedition/'+w.id+'/rounds/'+r.n).set({ ...r, registered: { left: [], middle: [], right: [], subs: [...names, 'SomeoneUnknown'].map(n=>({name:n})), at: 1 } });
            return [w.id, absent]; })()""")
        await pc.wait_for_timeout(500)
        await pc.click("#rep-sub button[data-rep=signups]"); await pc.wait_for_timeout(500)
        sk = await pc.eval_on_selector_all("#rep-sign-kpis .kpi > span:first-child", "s=>s.map(x=>x.innerText)")
        check("sign-ups: latest week registered + missed a week", len(sk) == 2 and sk[0].upper().startswith("REGISTERED ") and sk[1].upper() == "MISSED A WEEK", str(sk))
        body = await pc.inner_text("#rep-body")
        check("sign-ups: who isn't registered for the latest week, and unmatched names", "not registered for" in body.lower() and "SomeoneUnknown" in body, body[:200])
        sth = await pc.eval_on_selector_all("#rep-sign-table thead th", "t=>t.map(x=>x.innerText)")
        check("grid: Player, Weeks registered, Rounds deployed, then one column per week", [x.replace("\n", " ").upper() for x in sth[:3]] == ["PLAYER", "WEEKS REGISTERED", "ROUNDS DEPLOYED"] and len(sth) >= 4, str(sth))
        th2 = await pc.evaluate("""(()=>[...document.querySelectorAll('#rep-sign-table th.th2')].map(h=>{const sp=[...h.querySelectorAll('span')]; const lh=parseFloat(getComputedStyle(sp[0]).lineHeight)||16; return [sp.length, sp.every(x=>x.getBoundingClientRect().height < lh*1.4), sp.every(x=>x.scrollWidth <= h.clientWidth)]}))()""")
        check("Weeks/Rounds headers: exactly 2 lines each, nothing cut off", th2 == [[2, True, True], [2, True, True]], str(th2))
        check("no week picker any more (season picker instead)", await pc.locator("#rep-signweek").count() == 0 and await pc.locator("#rep-signseason").count() == 1)
        # an officer's assumption for a week without the lists: everyone registered except the listed players; join/leave weeks respected
        asm = await pc.evaluate("""(async()=>{ const db = await window.claude.use("db"); const ws = window.__weeks();
            const w = ws.find(w => !(w.rounds||[]).some(r=>r.registered) && (w.rounds||[]).some(r=>r.result));
            const r0 = w.rounds[0], ex = window.__memberByName(r0.stats[0].ign), late = window.__memberByName(r0.stats[1].ign);
            const { rounds, label, ...h } = w; await db.doc('expedition/'+w.id).set({ ...h, regAssumed: { exceptions: [ex] } });
            for (const x of rounds) await db.doc('expedition/'+w.id+'/rounds/'+x.n).set(x);
            const lm = window.__memberGet(late); lm.joinedWeek = '2099-01-06'; await db.doc('roster/'+late).set(lm);
            return [w.id, window.__memberGet(ex).ign, lm.ign]; })()""")
        await pc.wait_for_timeout(600)
        await pc.select_option("#rep-signseason", "all"); await pc.wait_for_timeout(300)
        g = await pc.evaluate("""(a)=>{ const t=document.getElementById('rep-sign-table'); const hs=[...t.querySelectorAll('thead th')].map(x=>x.innerText);
            const row=(n)=>[...t.querySelectorAll('tbody tr')].find(r=>r.querySelector('b').innerText===n);
            const col=hs.findIndex(h=>h.endsWith('*')); const anyAssumed = col > 0 && [...t.querySelectorAll('tbody tr')].some(r=>r.children[col].classList.contains('assumed') && r.children[col].innerText==='✓');
            return { col, hs, ex: col>0 && row(a[1]) ? row(a[1]).children[col].innerText : null, late: col>0 && row(a[2]) ? row(a[2]).children[col].innerText : null, anyAssumed }; }""", asm)
        check("assumed week: marked * with faded ✓ for everyone else", g["col"] > 0 and g["anyAssumed"], str(g))
        check("…the officer's exception shows ✗ (not assumed)", g["ex"] == "✗", str(g))
        check("…a player who wasn't in the guild yet shows – for that week", g["late"] == "–", str(g))
        nw = await pc.evaluate("(()=>[...document.querySelectorAll('#rep-sign-table tbody td:first-child')].filter(td=>td.scrollHeight>td.clientHeight+2 || td.getClientRects().length>1 || td.offsetHeight>44).map(td=>td.innerText))()")
        check("player names stay on one line", not nw, str(nw[:3]))
        stick = await pc.evaluate("getComputedStyle(document.querySelector('#rep-sign-table tbody td')).position")
        check("player column stays put while the weeks scroll", stick == "sticky", stick)
        sw = await pc.evaluate("(()=>[...document.querySelectorAll('#rep-sign-table th:not(.th2)')].filter(h=>{const r=document.createRange(); r.selectNodeContents(h); const n=[...r.getClientRects()].length; return n > h.innerText.split(/\\s+/).length}).map(h=>h.innerText))()")
        check("sign-ups headers wrap only between words", not sw, str(sw))
        await pc.click("#rep-sub button[data-rep=trends]"); await pc.wait_for_timeout(400)
        await pc.select_option("#rep-season", "all"); await pc.wait_for_timeout(300)
        regs = await pc.eval_on_selector_all("#rep-trend-table tbody tr td:last-child", "t=>t.map(x=>x.innerText)")
        check("trends: assumed weeks' registered count marked *", any(x.endswith("*") for x in regs), str(regs))
        check("no page errors (round 2 reports)", not errc, str(errc[:2]))
        # member: no presets report
        pm, errm = await page(b, member=True)
        vis = await pm.eval_on_selector_all("#rep-sub button:not([hidden])", "b=>b.map(x=>x.dataset.rep)")
        check("members see the recaps, player cards, trends and DPS by week, not sign-ups or presets", vis == ["recap", "season", "card", "trends", "heat"], str(vis))
        check("members get no edit or rebuild buttons", await pm.locator("#rep-rebuild").count() == 0 and await pm.locator("text=Edit takeaways").count() == 0)
        check("members don't see the officers-only Anchor check / Watch list", await pm.locator("#rep-officer").count() == 0 and await pm.locator("#rep-players").count() == 1)
        check("no page errors (member)", not errm, str(errm[:2]))
        await b.close()
    print(f"{sum(res)} / {len(res)}")
asyncio.run(main())
