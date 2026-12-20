# Opponent lane cards on Expedition > Rounds (Daby 12/19): gear and anchors come from EVERY profile upload, not just the
# newest one, and "Oracle, all Chaotic" reads as Oracle. Uses the real 繁華客棧 records (4 uploads of 7) and the week of Dec 15.
import os as _os
HERE = _os.path.dirname(_os.path.abspath(__file__)); APP = _os.path.join(HERE, "..", "app")
import asyncio, threading, http.server, functools, json, re
from playwright.async_api import async_playwright
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8836), functools.partial(http.server.SimpleHTTPRequestHandler, directory=APP))
srv.RequestHandlerClass.log_message = lambda *a: None
threading.Thread(target=srv.serve_forever, daemon=True).start()
MOCK = open(_os.path.join(HERE, "mock.js")).read(); res = []
FIX = json.load(open(_os.path.join(HERE, "fixtures", "oppgear", "fanhua.json")))
def check(n, c, x=""): res.append(bool(c)); print("PASS" if c else "FAIL", n, x)
# what the uploads say, merged (newest upload wins per player)
GEAR = {}
for k in sorted(k for k in FIX if "/scans/" in k):
    for p in FIX[k]["players"]: GEAR[p["name"]] = p
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        ctx = await b.new_context(viewport={"width": 1280, "height": 900})
        await ctx.add_init_script("window.__expose = true; window.__preseed = " + json.dumps(FIX, ensure_ascii=False) + ";" + MOCK)
        pg = await ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto("http://127.0.0.1:8836/index.html#expedition"); await pg.wait_for_timeout(3000)
        wk = await pg.eval_on_selector("#exp-week", "s=>s.value")
        check("the week of Dec 15 is open", wk == "2026-12-15", wk + " errs=" + str(errs[:3]))
        await pg.click("#exp-rounds .buildtabs button:nth-child(3)"); await pg.wait_for_timeout(400)
        cards = await pg.eval_on_selector_all("#exp-rounds .lanecard.theirs", "c=>c.map(x=>x.innerText.replace(/\\s+/g,' '))")
        check("three opponent lane cards", len(cards) == 3, str(len(cards)))
        check("no lane says 'gear unknown'", cards and not any("gear unknown" in c for c in cards), str([c[:160] for c in cards]))
        their = FIX["expedition/2026-12-15/rounds/3"]["their"]
        for i, ln in enumerate(["left", "middle", "right"]):
            want = {}
            for n in their[ln]["players"]:
                g = (GEAR.get(n, {}).get("gear") or "").split(",")[0].strip()
                if g: want[g] = want.get(g, 0) + 1
            txt = cards[i] if i < len(cards) else ""
            got = dict((g, int(c)) for c, g in re.findall(r"(\d+) (Dragoon|Oracle|Griffin|Mixed|Other)", txt))
            check(f"{ln}: gear counts match the uploads", got == want, f"got {got} want {want}")
        # anchors come from all uploads too: the player with the most Mythic artifact stars in each lane
        for i, ln in enumerate(["left", "middle", "right"]):
            best = max((GEAR[n] for n in their[ln]["players"] if n in GEAR and GEAR[n].get("mythic") is not None), key=lambda x: (x["mythic"], x.get("leg") or 0))
            hp = round(best["mythic"] * 18 + (best.get("leg") or 0) * 1.8)
            check(f"{ln}: lane HP from the strongest anchor in any upload (+{hp}%)", f"+{hp}%" in (cards[i] if i < len(cards) else ""), (cards[i] if i < len(cards) else "")[:120])
        # lane cards list players by power, highest first (Daby 12/19)
        for i, ln in enumerate(["left", "middle", "right"]):
            shown = await pg.evaluate(f"[...document.querySelectorAll('#exp-rounds .lanecard.theirs')[{i}].querySelectorAll('.prow')].map(r=>r.innerText.replace(/^[A-Z?]\\s*/,'').replace(/\\s*⚓.*$/,'').split('\\n')[0].trim())")
            pw = [GEAR.get(n, {}).get("power") for n in shown]
            known = [x for x in pw if x is not None]
            check(f"{ln} (theirs): listed by power, highest first", known == sorted(known, reverse=True) and pw[:len(known)] == known, str(list(zip(shown, pw))))
        ours = await pg.evaluate("""[...document.querySelectorAll('#exp-rounds .lanecard:not(.theirs)')].map(c=>[...c.querySelectorAll('.prow')].map(r=>{const t=r.querySelector('.pchip, a, b'); const nm=(t?t.innerText:r.innerText).replace(/^[A-Z?]\\s*/,'').replace(/\\s*⚓.*$/,'').split('\\n')[0].trim(); const id=window.__memberByName(nm); const m=id&&window.__memberGet(id); const p=m&&m.power; return [nm, p&&typeof p==='object'?p.m:p]}))""")
        okours = all([x[1] for x in L if x[1] is not None] == sorted([x[1] for x in L if x[1] is not None], reverse=True) for L in ours)
        check("ours: each lane listed by power, highest first", okours and any(len(L) for L in ours), str([[(n, p) for n, p in L][:4] for L in ours]))
        # Uploads list: counts players across all of the week's uploads
        await pg.click('#exp-sub [data-sub="uploads"]'); await pg.wait_for_timeout(500)
        up = await pg.inner_text("body")
        m = re.search(r"(\d+) players from (\d+) uploads", up)
        check("Uploads: players counted across all 4 uploads", m and m.group(2) == "4" and int(m.group(1)) >= 25, m.group(0) if m else up[:300])
        check("no JS errors", not errs, str(errs[:2]))
        await b.close()
    print(f"{sum(res)} / {len(res)}")
asyncio.run(main())
