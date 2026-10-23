"""rescore_diff.py OLD.json NEW.json: what the scorer change moves, and whether HEAD reproduces the stored values."""
import json, sys
a, b = (json.load(open(p)) for p in sys.argv[1:3])
assert a.keys() == b.keys(), "different record sets"
files = sorted({k.rsplit(":", 1)[0] for k in a})
print(len(a), "records in", len(files), "files")
changed = [k for k in a if (a[k]["new"], a[k]["fji"], a[k]["jl"]) != (b[k]["new"], b[k]["fji"], b[k]["jl"])]
print("records whose score changes (HEAD -> tree):", len(changed))
for k in changed:
    d = {f: (a[k]["new"][f], b[k]["new"][f]) for f in a[k]["new"] if a[k]["new"][f] != b[k]["new"][f]}
    if a[k]["fji"] != b[k]["fji"]:
        d["first_join_index"] = (a[k]["fji"], b[k]["fji"])
    if a[k]["jl"] != b[k]["jl"]:
        d["joined_load"] = (a[k]["jl"], b[k]["jl"])
    print("  ", k, d)
# does HEAD's scorer reproduce the stored outcome? (per file; differences listed by field)
for f in files:
    ks = [k for k in a if k.rsplit(":", 1)[0] == f]
    bad = {}
    for k in ks:
        for fld, v in a[k]["new"].items():
            if a[k]["stored"].get(fld) != v and fld in a[k]["stored"] and a[k]["stored"].get(fld) is not None:
                bad.setdefault(fld, []).append(k.rsplit(":", 1)[1])
    print(f"stored vs HEAD {f}: {len(ks)} records;", "identical" if not bad else
          "; ".join(f"{fld} differs in {len(v)} (lines {', '.join(v[:8])}{' ...' if len(v) > 8 else ''})"
                    for fld, v in bad.items()))
