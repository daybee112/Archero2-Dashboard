"""Build the write plan for mirroring live's database into staging.

Usage: python3 plan.py <workdir>
Reads <workdir>/live/docs.jsonl and <workdir>/stg/docs.jsonl (made with add.py), writes one JSON file per live
record to <workdir>/out/NNN.json, batches of up to 50 writes (under 900 KB) to <workdir>/out/batchN.json, and the
staging-only records to delete to <workdir>/out/deletes.json. A record already on staging gets its staging version
as ifVersion (the database refuses to overwrite without it).
"""
import json, os, sys
w = sys.argv[1]
live = [json.loads(l) for l in open(os.path.join(w, "live", "docs.jsonl"))]
stg = {json.loads(l)["path"]: json.loads(l) for l in open(os.path.join(w, "stg", "docs.jsonl"))}
bad = [d["path"] for d in live if d.get("tooLarge")]
if bad: sys.exit(f"tooLarge on live (read these one by one with db_get): {bad}")
out = os.path.join(w, "out"); os.makedirs(out, exist_ok=True)
plan = []
for k, d in enumerate(live):
    fn = os.path.abspath(os.path.join(out, f"{k:03d}.json"))
    s = json.dumps(d["data"], ensure_ascii=False, separators=(",", ":")); open(fn, "w").write(s)
    e = {"op": "set", "path": d["path"], "file_path": fn, "size": len(s.encode())}
    if d["path"] in stg: e["ifVersion"] = stg[d["path"]]["version"]
    plan.append(e)
lp = {d["path"] for d in live}
dels = [{"op": "delete", "path": p, "ifVersion": v["version"]} for p, v in stg.items() if p not in lp]
batches, cur, sz = [], [], 0
for e in sorted(plan, key=lambda e: e["path"]):
    if len(cur) == 50 or sz + e["size"] > 900_000: batches.append(cur); cur, sz = [], 0
    cur.append(e); sz += e["size"]
if cur: batches.append(cur)
for i, b in enumerate(batches):
    json.dump([{k: v for k, v in e.items() if k != "size"} for e in b], open(os.path.join(out, f"batch{i}.json"), "w"), ensure_ascii=False)
json.dump(dels, open(os.path.join(out, "deletes.json"), "w"), ensure_ascii=False)
print(f"{len(plan)} writes ({sum('ifVersion' in e for e in plan)} overwrite staging), batches {[len(b) for b in batches]}, {len(dels)} deletes")
for d in dels: print("  delete", d["path"])
