"""data/raw の元データから data/processed を作る。標準ライブラリだけで動く。
使い方: python3 scripts/build_data.py [流域界のGeoJSON]
流域界を渡すと、関東の別の流域で切り出せる（省略すると横瀬川）。

外れ値の目安を、対数変換した値で2通り計算する。環境基準やバックグラウンド値ではない（Reimann, Filzmoser & Garrett 2005）。
  mad   : 中央値 + 2 x MAD（MADは1.4826倍して標準偏差に相当させる）
  tukey : 箱ひげ図の内側フェンス（第3四分位 + 1.5 x 四分位範囲）
"""
import csv, json, math, statistics as st, sys
from pathlib import Path
from coords import lonlat

ROOT = Path(__file__).resolve().parent.parent
RAW, OUT = ROOT / "data/raw", ROOT / "data/processed"
name = lambda n, ext: OUT / f"YOKOZEatlas2026_morigawa_{n}_v1.0.0_AS.{ext}"
SRC = "産総研地質調査総合センター「関東の地球化学図」を加工して作成 https://gbank.gsj.jp/geochemmap/kanto/kantodata.html"
MORIGAWA = (139.106441, 35.989121)

rows = list(csv.DictReader(open(RAW / "kanto.csv", encoding="utf-8-sig")))
elements = [k for k in rows[0] if k not in ("No", "Keido", "Ido", "radiation")]
assert len(rows) == 1457 and len(elements) == 53

stats = {}
for e in elements:
    # 0と記録された値（全体で12個）は対数にできないので、統計の計算から除く
    logs = sorted(math.log10(float(r[e])) for r in rows if float(r[e]) > 0)
    med = st.median(logs)
    mad = 1.4826 * st.median(abs(x - med) for x in logs)
    q1, _, q3 = st.quantiles(logs, n=4, method="inclusive")
    stats[e] = {"n": len(logs), "median": st.median(float(r[e]) for r in rows), "log_median": med, "log_mad": mad,
                "threshold_mad": 10 ** (med + 2 * mad), "threshold_tukey": 10 ** (q3 + 1.5 * (q3 - q1))}
    v = [float(r[e]) for r in rows]
    stats[e]["over_mad"] = sum(x > stats[e]["threshold_mad"] for x in v)
    stats[e]["over_tukey"] = sum(x > stats[e]["threshold_tukey"] for x in v)

BASIN = Path(sys.argv[1]) if len(sys.argv) > 1 else RAW / "YOKOZEriverWatershed.geojson"
geometry = json.load(open(BASIN, encoding="utf-8"))["features"][0]["geometry"]
ring = geometry["coordinates"][0][0] if geometry["type"] == "MultiPolygon" else geometry["coordinates"][0]
def inside(x, y):
    c = False
    for (x1, y1), (x2, y2) in zip(ring, ring[1:] + ring[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            c = not c
    return c

features, basin = [], []
for r in rows:
    x, y = lonlat(r)
    p = {"sample_no": r["No"], "in_watershed": inside(x, y), **{e: float(r[e]) for e in elements}}
    geom = {"type": "Point", "coordinates": [x, y]}
    features.append({"type": "Feature", "geometry": geom, "properties": p})
    if p["in_watershed"]:
        q = {**p, "distance_to_morigawa_m": round(math.hypot((x - MORIGAWA[0]) * 90150, (y - MORIGAWA[1]) * 110950))}
        q["over_mad"] = ",".join(e for e in elements if p[e] > stats[e]["threshold_mad"])
        q["over_tukey"] = ",".join(e for e in elements if p[e] > stats[e]["threshold_tukey"])
        q["Ni_rank"] = 1 + sum(float(o["Ni"]) > p["Ni"] for o in rows)
        q["Ni_top_percent"] = round(q["Ni_rank"] / len(rows) * 100, 1)
        basin.append({"type": "Feature", "geometry": geom, "properties": q})
assert basin, "この流域に試料がありません"

fc = lambda f: {"type": "FeatureCollection", "source": SRC, "features": f}
def dump(n, o): name(n, "geojson").write_text(json.dumps(o, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
OUT.mkdir(exist_ok=True)
dump("geochem-kanto", fc(features))
dump("geochem-basin", fc(basin))
name("geochem-stats", "json").write_text(json.dumps({"source": SRC, "samples": len(rows), "elements": stats}, ensure_ascii=False, indent=1), encoding="utf-8")
with open(name("geochem-basin", "csv"), "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f)
    w.writerow(["sample_no", "longitude", "latitude", "element", "value", "kanto_median", "ratio_to_median", "robust_z_log", "threshold_mad", "over_mad", "threshold_tukey", "over_tukey"])
    for b in basin:
        p = b["properties"]
        for e in elements:
            s, v = stats[e], p[e]
            w.writerow([p["sample_no"], *b["geometry"]["coordinates"], e, v, f"{s['median']:.4g}", f"{v / s['median']:.3f}",
                        f"{(math.log10(v) - s['log_median']) / s['log_mad']:.2f}", f"{s['threshold_mad']:.4g}", v > s["threshold_mad"], f"{s['threshold_tukey']:.4g}", v > s["threshold_tukey"]])

summary = []
for e in elements:
    v, m = [b["properties"][e] for b in basin], stats[e]["median"]
    summary.append({"element": e, "basin_median": round(st.median(v), 4), "kanto_median": round(m, 4), "ratio": round(st.median(v) / m, 3),
                    "ratio_min": round(min(v) / m, 3), "ratio_max": round(max(v) / m, 3), "samples_above_kanto_median": sum(x > m for x in v), "samples": len(v)})
summary.sort(key=lambda x: -x["ratio"])
with open(name("geochem-53elements", "csv"), "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, summary[0]); w.writeheader(); w.writerows(summary)

dump("watershed", {"type": "FeatureCollection", "features": [{"type": "Feature", "properties": {"name": "横瀬川流域", "license": "CC0"},
     "geometry": {"type": "Polygon", "coordinates": [ring]}}]})
river = json.load(open(RAW / "yokozegawa_osm.geojson"))
dump("river-osm", {"type": "FeatureCollection", "features": [{"type": "Feature", "geometry": f["geometry"],
     "properties": {"name": "横瀬川", "license": "ODbL 1.0", "attribution": "© OpenStreetMap contributors"}} for f in river["features"]]})

for b in basin:
    p = b["properties"]
    print(p["sample_no"], p["distance_to_morigawa_m"], "m | 中央値+2MADより高い:", p["over_mad"], "| 箱ひげ図の目安より高い:", p["over_tukey"] or "なし")
