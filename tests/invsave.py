import os as _os
HERE = _os.path.dirname(_os.path.abspath(__file__))
APP = _os.path.join(HERE, "..", "app")
# Inventory autosave (Dec 18): your own inventory saves itself shortly after a change; no Save button for it.
import asyncio, threading, http.server, functools, json
from playwright.async_api import async_playwright
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8795), functools.partial(http.server.SimpleHTTPRequestHandler, directory=APP))
threading.Thread(target=srv.serve_forever, daemon=True).start()
MOCK = open(_os.path.join(HERE, "mock.js")).read(); res = []
def check(n, c, x=""): res.append(c); print("PASS" if c else "FAIL", n, x)
SAVED = "JSON.stringify(window.__store.get('data/users/u-officer/builds-account')||null)"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        ctx = await b.new_context(viewport={"width": 1280, "height": 900}); await ctx.add_init_script(MOCK)
        pg = await ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto("http://127.0.0.1:8795/index.html#inventory"); await pg.wait_for_timeout(1800)
        check("no Save button on your own inventory", await pg.is_hidden("#btn-save-inv"))
        check("page says changes save automatically", "save automatically" in (await pg.inner_text("#view-inventory")).lower())
        before = await pg.evaluate(SAVED)
        await pg.select_option("#c-Thor", "5"); await pg.wait_for_timeout(300)
        check("not saved on every click (waits a moment)", await pg.evaluate(SAVED) == before)
        await pg.wait_for_timeout(1500)
        s1 = await pg.evaluate(SAVED)
        check("saved by itself after a change", s1 and '"Thor":5' in s1, (s1 or "")[:120])
        check("says it saved", "Saved" in await pg.inner_text("#save-msg-inv"), await pg.inner_text("#save-msg-inv"))
        tick = await pg.evaluate("(()=>{const t=document.getElementById('c-Thor').closest('.pick').querySelector('.savetick'); return t ? [t.textContent, t.className] : null})()")
        check("green ✓ right next to the field that changed", tick and tick[0] == "✓" and "ok" in tick[1], str(tick))
        await pg.wait_for_timeout(3000)
        check("…and it fades after a moment", "fade" in await pg.evaluate("document.getElementById('c-Thor').closest('.pick').querySelector('.savetick').className"))
        # several quick changes: one save at the end with all of them
        await pg.select_option("#c-Cleo", "3"); await pg.evaluate("(()=>{const s=document.getElementById('m-Death-Mage'); s.value='8'; s.dispatchEvent(new Event('change',{bubbles:true}))})()"); await pg.fill("#ign", "daybee2"); await pg.wait_for_timeout(1800)
        s2 = await pg.evaluate(SAVED)
        ticks = await pg.evaluate("(()=>['c-Cleo','m-Death-Mage'].map(id=>document.getElementById(id).closest('.pick').querySelector('.savetick')?.textContent).concat([document.querySelector('#ign-label .savetick')?.textContent]))()")
        check("each quick change gets its own ✓ (the name's on its label)", ticks == ["✓", "✓", "✓"], str(ticks))
        check("quick changes all saved", s2 and '"Cleo":3' in s2 and '"Death Mage":8' in s2 and '"ign":"daybee2"' in s2, (s2 or "")[:200])
        check("guild's copy of the inventory updated too", '"Cleo":3' in await pg.evaluate("JSON.stringify([...window.__store.entries()].filter(([k])=>k.startsWith('presets/u-officer')))"))
        # a failed save shows ✗ beside the field
        await pg.evaluate("window.__failSave = true; (()=>{const st=window.__store; const orig=st.set.bind(st); st.set=(k,v)=>{ if (window.__failSave && k.includes('builds-account')) throw Object.assign(new Error('nope'),{code:'x'}); return orig(k,v); };})()")
        await pg.select_option("#c-Thor", "4"); await pg.wait_for_timeout(1700)
        bad = await pg.evaluate("document.getElementById('c-Thor').closest('.pick').querySelector('.savetick').textContent")
        check("a failed save shows ✗ beside the field", bad == "✗", bad)
        await pg.evaluate("window.__failSave = false")
        # leaving the page with a save pending saves it right away
        await pg.select_option("#c-Thor", "6"); await pg.wait_for_timeout(100)
        await pg.evaluate("Object.defineProperty(document,'visibilityState',{value:'hidden',configurable:true}); document.dispatchEvent(new Event('visibilitychange'))"); await pg.wait_for_timeout(500)
        check("pending change saved when the page is hidden", '"Thor":6' in (await pg.evaluate(SAVED) or ""))
        await pg.evaluate("Object.defineProperty(document,'visibilityState',{value:'visible',configurable:true})")
        # the example account isn't saved just by loading it
        s3 = await pg.evaluate(SAVED)
        await pg.click("#btn-example"); await pg.click("#inv-confirm-yes"); await pg.wait_for_timeout(1800)
        check("loading the example doesn't save it", await pg.evaluate(SAVED) == s3)
        check("no page errors", not errs, str(errs[:2]))
        await b.close()
    print(f"{sum(res)} / {len(res)}")
asyncio.run(main())
