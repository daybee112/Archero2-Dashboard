"""Backfill gear history per player (Daby 12/29, option C).

Sources: the seeded roster (Nov 19 snapshot), the activity log's dated preset gear changes, and the live roster's
current presets. Writes gearhist.json: { memberId: doc }.

Rules:
- Nov 19 start: weapon only (the seed filled other slots from the weapon), unless the seed already had mixed sets.
- Each logged change is kept with its log date (when the roster was updated, not necessarily when gear changed).
- A slot change undone within 14 days (A -> B, then B -> A) is marked a correction (corr: true) and hidden on the card.
- A logged "from" that disagrees with the running state means a change nobody logged (the Nov 26 copy from staging):
  added as an "unlogged" change, dated Nov 26 when that fits, else the date it was found.
- Same for the live roster's current gear at the end (dated presetDate).
Run: python3 -I build.py <seed json> <audit dump> <roster dump>
"""
import json, re, sys, datetime

SLOTS = ["weapon", "amulet", "ring", "helmet", "armor", "boots"]
COPY_DATE = "2026-11-26"   # v10.0.0: video-read presets copied from staging to live (logged as a summary only)


def load_dump(f):
    out = []
    for ln in open(f, encoding="utf-8"):
        i = ln.find("{")
        if i < 0:
            continue
        try:
            out.append(json.loads(ln[i:]))
        except Exception:
            pass
    return out


def val(s):
    s = s.strip()
    return None if s in ("empty", "", "—") else s


def day(ms):
    return datetime.datetime.fromtimestamp(ms / 1000, datetime.UTC).strftime("%Y-%m-%d")


def same(a, b):
    return (a or {}).get("set") == (b or {}).get("set") and (a or {}).get("q") == (b or {}).get("q")


def main(seed_f, audit_f, roster_f):
    _s = json.load(open(seed_f)); seed = {m["id"]: m for m in (_s["members"] if isinstance(_s, dict) else _s)}
    roster = {d["id"]: d["data"] for d in load_dump(roster_f)}
    by_ign = {}
    for mid, d in roster.items():
        by_ign[d["ign"]] = mid
    for mid, m in seed.items():
        by_ign.setdefault(m["ign"], mid)
    by_ign.setdefault("MHARU", by_ign.get("мнαяυ"))   # renamed Nov 26

    evs = [e for d in load_dump(audit_f) for e in (d.get("data") or {}).get("events", [])]
    per = {}
    for e in sorted(evs, key=lambda e: e.get("at", 0)):
        det = e.get("detail") or ""
        if det.startswith("scan of"):
            continue
        ch = [c for c in (e.get("changes") or []) if isinstance(c, str) and re.match(r"(preset\.)?gear\.(\w+)\.(set|q): ", c)]
        if not ch:
            continue
        ign = re.split(r":| \(", det)[0].strip()
        mid = by_ign.get(ign)
        if not mid:
            print("no member for", repr(ign), file=sys.stderr)
            continue
        src = ("preset video" if "presets video" in det else "Builds tab" if "Builds tab" in det
               else "added to roster" if e.get("action") == "added member" else "roster edit")
        slots = {}
        for c in ch:
            m = re.match(r"(?:preset\.)?gear\.(\w+)\.(set|q): (.*?) → (.*)$", c)
            if not m or m.group(1) not in SLOTS:
                continue
            s = slots.setdefault(m.group(1), {})
            s[m.group(2)] = (val(m.group(3)), val(m.group(4)))
        per.setdefault(mid, []).append({"date": day(e["at"]), "at": e["at"], "src": src, "slots": slots})

    out = {}
    for mid, d in roster.items():
        cur = ((d.get("preset") or {}).get("gear")) or {}
        state = {k: {"set": (cur.get(k) or {}).get("set") or "", "q": (cur.get(k) or {}).get("q") or ""} for k in SLOTS}
        evlist = per.get(mid, [])
        events, mism = [], 0
        # walk back from today's roster (complete), undoing each logged change
        for ev in reversed(evlist):
            changes = []
            for slot, parts in ev["slots"].items():
                after = dict(state[slot]); before = dict(after)
                for k, (a, b) in parts.items():
                    if (after.get(k) or None) != b:
                        mism += 1   # a later change wasn't logged; trust the log's values
                        after[k] = b or ""
                    before[k] = a or ""
                state[slot] = before
                changes.append({"slot": slot, "from": before if (before["set"] or before["q"]) else None, "to": after if (after["set"] or after["q"]) else None})
            changes = [c for c in changes if not same(c["from"], c["to"])]
            for c in changes:
                if not c["from"]:
                    c["first"] = True
            if changes:
                events.insert(0, {"date": ev["date"], "at": ev["at"], "src": ev["src"], "changes": changes})
        first_date = evlist[0]["date"] if evlist else (d.get("presetDate") or "2026-11-19")
        sm = seed.get(mid)
        start = None
        if sm:
            g = (sm.get("preset") or {}).get("gear") or {}
            mixed = len({(x or {}).get("set") for x in g.values() if x}) > 1
            keep = SLOTS if mixed else ["weapon"]
            sg = {k: {"set": g[k]["set"], "q": g[k].get("q") or ""} for k in keep if g.get(k) and g[k].get("set")}
            start = {"date": "2026-11-19", "gear": sg, "note": "Nov 19 roster" + ("" if mixed else ": weapon only")}
            # what changed between Nov 19 and the first logged state (the Nov 26 copy wasn't logged slot by slot)
            gap = [{"slot": k, "from": v, "to": state[k] if (state[k]["set"] or state[k]["q"]) else None} for k, v in sg.items() if not same(v, state[k])]
            first = [{"slot": k, "from": None, "to": state[k], "first": True} for k in SLOTS if k not in sg and (state[k]["set"] or state[k]["q"])]
            if gap or first:
                gdate = COPY_DATE if COPY_DATE <= first_date else first_date
                events.insert(0, {"date": gdate, "at": None, "src": "not logged" if gap else "first full record", "changes": gap + first})
        else:
            # joined after the seed: their first record is the earliest state we can rebuild
            g0 = {k: v for k, v in state.items() if v["set"] or v["q"]}
            while events and all(c.get("first") for c in events[0]["changes"]):   # the "added" record is their start
                for c in events[0]["changes"]:
                    g0[c["slot"]] = c["to"]
                first_date = events[0]["date"]; events.pop(0)
            start = {"date": first_date, "gear": g0, "note": "first record"}
        # corrections: a slot change undone within 14 days
        flat = [(i, c) for i, ev in enumerate(events) for c in ev["changes"] if c.get("from") and c.get("to")]
        for a in range(len(flat)):
            i, c = flat[a]
            if c.get("corr"):
                continue
            for b in range(a + 1, len(flat)):
                i2, c2 = flat[b]
                if c2["slot"] != c["slot"] or c2.get("corr"):
                    continue
                d1 = datetime.date.fromisoformat(events[i]["date"]); d2 = datetime.date.fromisoformat(events[i2]["date"])
                if same(c2["from"], c["to"]) and same(c2["to"], c["from"]) and (d2 - d1).days <= 14:
                    c["corr"] = True; c2["corr"] = True
                break
        for e in events:
            e.pop("at", None)
        out[mid] = {"ign": d["ign"], "start": start, "events": events, "builtBy": "claude", "builtAt": "2026-12-29", "v": 1, **({"logGaps": mism} if mism else {})}
    return out


if __name__ == "__main__":
    res = main(*sys.argv[1:4])
    json.dump(res, open("gearhist.json", "w"), ensure_ascii=False, indent=1)
    n = sum(len(v["events"]) for v in res.values())
    corr = sum(1 for v in res.values() for e in v["events"] for c in e["changes"] if c.get("corr"))
    print(len(res), "players,", n, "events,", corr, "changes marked corrections")
