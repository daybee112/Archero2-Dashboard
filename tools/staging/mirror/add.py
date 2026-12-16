import json, sys, os
# usage: add.py <outdir> <collection> <file>   -> appends docs to <outdir>/docs.jsonl as {"path","data","version"}
out, col, f = sys.argv[1], sys.argv[2], sys.argv[3]
n = 0
with open(os.path.join(out, "docs.jsonl"), "a") as o:
    for line in open(f, encoding="utf-8"):
        if "{" not in line: continue
        try: d = json.loads(line[line.index("{"):])
        except Exception: continue
        if "id" not in d: continue
        o.write(json.dumps({"path": f"{col}/{d['id']}", "data": d.get("data"), "version": d.get("version"), "tooLarge": d.get("tooLarge")}, ensure_ascii=False) + "\n"); n += 1
print(col, n)
