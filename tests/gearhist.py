# Player card gear history (Daby 12/29, option C): DPS chart shaded by gear set, dashed lines at gear changes, a change
# list with avg DPS before/after; backfill in gearhist/<member id>; gear saved per round at lane lock (gearsnap/<week>-r<n>)
import os as _os
HERE = _os.path.dirname(_os.path.abspath(__file__))
APP = _os.path.join(HERE, "..", "app")
import asyncio, threading, http.server, functools, json, datetime
from playwright.async_api import async_playwright
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8841), functools.partial(http.server.SimpleHTTPRequestHandler, directory=APP))
srv.RequestHandlerClass.log_message = lambda *a: None
threading.Thread(target=srv.serve_forever, daemon=True).start()
MOCK = open(_os.path.join(HERE, "mock.js")).read(); res = []
def check(n, c, x=""): res.append(bool(c)); print("PASS" if c else "FAIL", n, x)
D = lambda s, q: {"set": s, "q": q}
O6 = {k: D("Oracle", "Chaotic") for k in ["weapon", "amulet", "ring", "helmet", "armor", "boots"]}
# Ilportoghese's seed rounds: Nov 6, Nov 7, Nov 12, Nov 13, Nov 21
HIST = {"ign": "Ilportoghese", "start": {"date": "2026-11-01", "gear": O6, "note": "Nov 1 roster"}, "builtBy": "claude", "v": 1, "events": [
    {"date": "2026-11-14", "src": "preset video", "changes": [{"slot": k, "from": D("Oracle", "Chaotic"), "to": D("Dragoon", "Chaotic")} for k in O6]},
    {"date": "2026-11-15", "src": "preset video", "changes": [{"slot": "helmet", "from": D("Dragoon", "Chaotic"), "to": D("Dragoon", "Godforge ★5"), "corr": True}]},
    {"date": "2026-11-16", "src": "roster edit", "changes": [{"slot": "helmet", "from": D("Dragoon", "Godforge ★5"), "to": D("Dragoon", "Chaotic"), "corr": True}]},
    {"date": "2026-11-18", "src": "preset video", "changes": [{"slot": "armor", "from": D("Dragoon", "Chaotic"), "to": D("Dragoon", "Godforge ★1")}]},   # tier upgrade: not history (Daby 12/30)
    {"date": "2026-11-30", "src": "preset video", "changes": [{"slot": "weapon", "from": D("Dragoon", "Chaotic"), "to": D("Dragoon", "Godforge ★5")}]}]}
SETUP = f"""window.__store.set('gearhist/m-ilportoghese', {json.dumps(HIST)}); window.__fire();"""
async def page(b, member=False, vp=(1280, 900)):
    ctx = await b.new_context(viewport={"width": vp[0], "height": vp[1]})
    await ctx.add_init_script(("window.__member = true;" if member else "") + "window.__expose = true;" + MOCK)
    pg = await ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    await pg.goto("http://127.0.0.1:8841/index.html#reports"); await pg.wait_for_timeout(2500)
    await pg.evaluate(SETUP); await pg.wait_for_timeout(300)
    await pg.click("#rep-sub button[data-rep=card]"); await pg.wait_for_timeout(300)
    await pg.select_option("#rep-scope", "all"); await pg.wait_for_timeout(200)
    await pg.select_option("#rep-player", "m-ilportoghese"); await pg.wait_for_timeout(400)
    return pg, errs
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg, errs = await page(b)
        v = await pg.evaluate("window.__gearView('Ilportoghese')")
        check("history found", v["has"], json.dumps(v)[:200])
        bands = [(x["i0"], x["i1"], x["set"]) for x in v["bands"]]
        check("bands: Oracle (Nov 6-7), not recorded (Nov 12-13, >7 days after the record, set change to come), Dragoon (Nov 21)",
              bands == [(0, 1, "Oracle"), (2, 3, ""), (4, 4, "Dragoon")], str(bands))
        check("one dashed line, at the Nov 14 switch (the Nov 30 change is after the last round)", [m["i"] for m in v["marks"]] == [4], str(v["marks"]))
        items = v["items"]
        check("change list: the switch only (corrections hidden, tier upgrade not history, out-of-range change left out)", [i["date"] for i in items] == ["2026-11-14"], str([i["date"] for i in items]))
        g = items[0]["groups"]
        check("six slots grouped as All 6, Oracle Chaotic → Dragoon Chaotic", len(g) == 1 and g[0]["label"] == "All 6" and g[0]["from"]["set"] == "Oracle" and g[0]["to"]["set"] == "Dragoon", str(g))
        cmp = items[0]["cmp"]
        check("before/after skips the not-recorded rounds and says the sample is too small (2 and 1)", "2 and 1 rounds" in cmp["t"] and "too few" in cmp["t"] and not cmp.get("lbl"), str(cmp))
        check("start line: Nov 1, all Oracle Chaotic", v["start"]["date"] == "2026-11-01" and v["start"]["groups"][0]["label"] == "All 6", str(v["start"]))
        # on screen
        check("heading reads DPS and gear", "DPS AND GEAR" in (await pg.inner_text("#rep-body")).upper())
        nb = await pg.eval_on_selector_all("#rep-card-chart rect.gband", "r=>r.map(x=>x.getAttribute('class'))")
        check("chart has 3 shaded bands", nb == ["gband gb-Oracle", "gband gb-unk", "gband gb-Dragoon"], str(nb))
        check("chart has 1 dashed line", await pg.locator("#rep-card-chart line.gmark").count() == 1)
        txt = await pg.inner_text("#rep-card-gear")
        check("no stray 'null' text", "null" not in (await pg.inner_text("#rep-body")))
        check("change list on screen: Nov 14, chips, source, start", "Nov 14" in txt and "All 6" in txt and "O Chaotic" in txt and "D Chaotic" in txt and "preset video" in txt and "Started on" in txt and "Nov 15" not in txt, txt.replace("\n", " | ")[:300])
        key = await pg.inner_text("#rep-card-gear-key")
        check("key mentions gray and dashed lines", "gray = not recorded" in key and "dashed lines" in key, key)
        # a player with no history: plain chart and the "starts with the next round" line
        await pg.select_option("#rep-player", "m-hago26"); await pg.wait_for_timeout(300)
        none = await pg.locator("#rep-card-gear-none").count() and await pg.inner_text("#rep-card-gear-none")
        check("no history: plain chart, 'starts with the next round' line", none and "starts with the next round Hago26" in none and await pg.locator("#rep-card-chart rect.gband").count() == 0, str(none))
        # image spec
        await pg.select_option("#rep-player", "m-ilportoghese"); await pg.wait_for_timeout(300)
        await pg.click("#rep-card-copy"); await pg.wait_for_timeout(200)
        await pg.wait_for_timeout(600)
        sp = await pg.evaluate("(()=>{const s=window.__lastImgSpec; if(!s) return null; const c=s.sections.find(x=>x && x.chart); const g=s.sections.find(x=>x && x.heading==='Gear changes'); return {h:c&&c.heading, bands:c&&c.chart.bands.length, marks:c&&c.chart.marks.length, gear:g&&g.bullets}})()")
        check("image: DPS and gear chart with bands and marks, and a Gear changes list", sp and sp["h"] == "DPS and gear" and sp["bands"] == 3 and sp["marks"] == 1 and sp["gear"] and sp["gear"][0].startswith("Nov 14: All 6 Oracle Chaotic → Dragoon Chaotic"), str(sp))
        await pg.evaluate("document.querySelectorAll('dialog[open]').forEach(d=>d.close())")
        # lane-lock save: a round that locked a few hours ago gets each deployed player's gear
        now = datetime.datetime.now(datetime.UTC)
        rd = (now if now.hour >= 13 else now - datetime.timedelta(days=1)).strftime("%Y-%m-%d")
        wk = "2026-12-29"
        await pg.evaluate(f"""(()=>{{ window.__store.set('expedition/{wk}', {{label:'Week of Dec 29', group:[], standings:[], v:3}});
          window.__store.set('expedition/{wk}/rounds/1', {{n:1, date:'{rd}', opponent:'Testers', status:'planned', our:{{left:{{players:['Ilportoghese','Hago26']}}, middle:{{players:[]}}, right:{{players:[]}}}}, v:3}});
          window.__fire(); }})()""")
        await pg.wait_for_timeout(1200); await pg.evaluate("window.__gearSnap()"); await pg.wait_for_timeout(600)
        snap = await pg.evaluate(f"window.__store.get('gearsnap/{wk}-r1')")
        check("lane lock: gear saved for the deployed players", snap and set(snap["gear"]) == {"Ilportoghese", "Hago26"} and snap["round"] == 1 and snap["gear"]["Ilportoghese"]["weapon"]["set"], json.dumps(snap)[:200])
        logged = await pg.evaluate("JSON.stringify([...window.__store.entries()].filter(([k])=>k.startsWith('audit/')).map(([,v])=>v))")
        check("…and logged", "saved deployed players' gear at lane lock" in logged)
        # saved gear wins over the backfill for that round
        await pg.evaluate(f"""(()=>{{ const s=window.__store.get('gearsnap/{wk}-r1'); s.gear.Ilportoghese.weapon.set='Griffin'; s.gear.Ilportoghese.amulet={{set:'Griffin',q:'Chaotic'}}; s.gear.Ilportoghese.ring={{set:'Griffin',q:'Chaotic'}}; s.gear.Ilportoghese.helmet={{set:'Griffin',q:'Chaotic'}}; window.__store.set('gearsnap/{wk}-r1', s);
          const r=window.__store.get('expedition/{wk}/rounds/1'); r.stats=[{{lane:'left', ign:'Ilportoghese', dmg:900000, surv:10}}]; r.result='won'; r.laneResults={{left:{{result:'won',dur:10}}}}; window.__store.set('expedition/{wk}/rounds/1', r); window.__fire(); }})()""")
        await pg.wait_for_timeout(800)
        v2 = await pg.evaluate("window.__gearView('Ilportoghese')")
        check("a round with saved gear is shaded by it", v2["bands"][-1]["set"] == "Griffin", str(v2["bands"]))
        # a player's own gear swap (on their record) is copied into gear history once by an officer's dashboard (Daby 12/30)
        await pg.evaluate("""(()=>{ window.__store.set('presets/u-ilp', { memberId: 'm-ilportoghese', ign: 'Ilportoghese', at: 1796000000000, v: 2,
          gearSwaps: [{ date: '2026-11-20', at: 1795600000000, src: "player's own edit", changes: [{ slot: 'boots', from: { set: 'Dragoon', q: 'Chaotic' }, to: { set: 'Griffin', q: 'Chaotic' } }] }] });
          window.__store.set('presets/u-ilp/meta/link', { memberId: 'm-ilportoghese', linked: true, at: 1 }); window.__fire(); })()""")
        await pg.wait_for_timeout(1200)
        h = await pg.evaluate("window.__store.get('gearhist/m-ilportoghese')")
        keyed = [e for e in (h or {}).get("events", []) if e.get("key") == "p:u-ilp:1795600000000"]
        check("player's swap copied into gear history, once, with its key", len(keyed) == 1 and keyed[0]["changes"][0]["to"]["set"] == "Griffin", json.dumps((h or {}).get("events", []))[-300:])
        await pg.evaluate("window.__fire()"); await pg.wait_for_timeout(800)
        h2 = await pg.evaluate("window.__store.get('gearhist/m-ilportoghese')")
        check("…and not copied again", len([e for e in h2.get("events", []) if e.get("key") == "p:u-ilp:1795600000000"]) == 1)
        v3 = await pg.evaluate("window.__gearView('Ilportoghese')")
        check("the card lists it once", len([i for i in v3["items"] if i["date"] == "2026-11-20"]) == 1, str([i["date"] for i in v3["items"]]))
        check("no page errors", not errs, str(errs[:3]))
        # members: see the section, never write a save
        pm, e2 = await page(b, member=True)
        check("member sees the gear history", await pm.locator("#rep-card-gear").count() == 1)
        await pm.evaluate(f"""(()=>{{ window.__store.set('expedition/{wk}', {{label:'Week of Dec 29', group:[], standings:[], v:3}});
          window.__store.set('expedition/{wk}/rounds/1', {{n:1, date:'{rd}', opponent:'Testers', status:'planned', our:{{left:{{players:['Ilportoghese']}}, middle:{{players:[]}}, right:{{players:[]}}}}, v:3}}); window.__fire(); }})()""")
        await pm.wait_for_timeout(800); await pm.evaluate("window.__gearSnap()"); await pm.wait_for_timeout(400)
        check("member's page doesn't save gear", not await pm.evaluate(f"window.__store.get('gearsnap/{wk}-r1')"))
        # phone: nothing runs off the screen
        pp, e3 = await page(b, vp=(390, 844))
        w = await pp.evaluate("[document.documentElement.scrollWidth, document.querySelector('#rep-card-gear').scrollWidth, document.querySelector('#rep-card-gear').clientWidth]")
        check("phone: no sideways scroll", w[0] <= 390 and w[1] <= w[2] + 1, str(w))
        await pp.locator("#rep-card-chart").scroll_into_view_if_needed()
        await pp.screenshot(path="/tmp/gearhist-phone.png", full_page=False)
        await pp.evaluate("(()=>{const e=document.querySelector('#rep-card-chart'); window.scrollTo(0, e.getBoundingClientRect().top + window.scrollY - 140)})()"); await pp.wait_for_timeout(200)
        await pp.screenshot(path="/tmp/gearhist-phone.png")
        check("no page errors (member, phone)", not e2 and not e3, str((e2 + e3)[:3]))
        await b.close()
    print(f"{sum(res)}/{len(res)} passed")
asyncio.run(main())
