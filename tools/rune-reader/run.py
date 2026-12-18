# Run the app's rune reader on the test stills and the Dec 18 preset-video frames; save the slots.
import os, sys, json, glob, asyncio, threading, http.server, functools, base64
from playwright.async_api import async_playwright
APP="/home/claude/archero2-dashboard/app"; HERE="/home/claude/archero2-dashboard/tests"
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8953), functools.partial(http.server.SimpleHTTPRequestHandler, directory=APP))
threading.Thread(target=srv.serve_forever, daemon=True).start()
MOCK = open(os.path.join(HERE, "mock.js")).read()
G=json.load(open('/home/claude/pv/groups.json'))
files=[os.path.join(HERE,'fixtures/runes',f) for f in sorted(os.listdir(os.path.join(HERE,'fixtures/runes')))]
files+=['/home/claude/pv/frames/'+f for g in G for f in g['frames']]
async def main():
    out={}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        c = await b.new_context(); await c.add_init_script("window.__expose = true; window.__glyTune = " + os.environ.get("TUNE","null") + ";" + MOCK)
        pg = await c.new_page(); await pg.goto("http://127.0.0.1:8953/index.html#roster"); await pg.wait_for_timeout(2500)
        for f in files:
            data = base64.b64encode(open(f, "rb").read()).decode()
            r = await pg.evaluate("""async (b64) => { const bin = Uint8Array.from(atob(b64), c => c.charCodeAt(0));
               try { const r = await window.__readRunes(new Blob([bin])); return r && { layout: r.layout, slots: r.slots.map(s => ({ type: s.type, name: s.name, guess: s.guess, score: s.score, box: s.box, empty: !!s.empty, cand: s.cand })) }; } catch (e) { return { err: String(e) }; } }""", data)
            out[os.path.basename(f)] = r
        await b.close()
    json.dump(out, open(sys.argv[1],"w"))
asyncio.run(main())
