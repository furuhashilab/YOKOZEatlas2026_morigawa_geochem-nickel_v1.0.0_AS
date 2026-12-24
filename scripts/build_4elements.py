"""提出用データセットを作る：流域6試料 × 主要4元素（ニッケル、クロム、マグネシウム、亜鉛）
使い方: pip install geopandas pyogrio pyarrow tippecanoe のあと python3 scripts/build_4elements.py
GeoJSON、PMTiles、FlatGeobuf、GeoParquet の4形式（と、表で開く用のCSV）を書き出す。
data/raw/kanto.csv と、流域6試料の一覧（geochem-basin）から計算する。
"""
import csv, json, subprocess, statistics as st
from pathlib import Path
from coords import lonlat

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data/processed"
name = lambda kind, ext: OUT / f"YOKOZEatlas2026_morigawa_{kind}_v1.0.0_AS.{ext}"
rows = list(csv.DictReader(open(ROOT / "data/raw/kanto.csv", encoding="utf-8-sig")))
six = [f["properties"]["sample_no"] for f in json.load(open(name("geochem-basin", "geojson"), encoding="utf-8"))["features"]]
ELEMENTS = [("Ni", "mg_kg"), ("Cr", "mg_kg"), ("Mg", "pct"), ("Zn", "mg_kg")]  # MgはMgOとしての%

table = []
for r in (r for r in rows if r["No"] in six):
    p = {"sample_no": r["No"], "longitude": lonlat(r)[0], "latitude": lonlat(r)[1]}
    for e, unit in ELEMENTS:
        values = [float(x[e]) for x in rows]
        v, m = float(r[e]), st.median(values)
        p[f"{e}_{unit}"] = v
        p[f"{e}_kanto_median_{unit}"] = round(m, 3)
        p[f"{e}_ratio"] = round(v / m, 2)
        p[f"{e}_rank_of_1457"] = 1 + sum(x > v for x in values)
    p["cause"] = "未判定"
    p["sampled"] = "2011-12/2014-03"
    table.append(p)
table.sort(key=lambda p: -p["Ni_mg_kg"])

with open(name("geochem-4elements", "csv"), "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, table[0].keys()); w.writeheader(); w.writerows(table)
features = [{"type": "Feature", "geometry": {"type": "Point", "coordinates": [p["longitude"], p["latitude"]]},
             "properties": {k: v for k, v in p.items() if k not in ("longitude", "latitude")}} for p in table]
json.dump({"type": "FeatureCollection", "name": "YOKOZEatlas2026_morigawa_geochem-4elements_v1.0.0_AS",
           "attribution": "産総研地質調査総合センター「関東の地球化学図」を加工して作成", "license": "CC BY 4.0", "features": features},
          open(name("geochem-4elements", "geojson"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
import geopandas as gpd

gdf = gpd.GeoDataFrame([{k: v for k, v in p.items() if k not in ("longitude", "latitude")} for p in table],
                       geometry=gpd.points_from_xy([p["longitude"] for p in table], [p["latitude"] for p in table]), crs="EPSG:4326")
gdf.to_file(name("geochem-4elements", "fgb"), driver="FlatGeobuf", engine="pyogrio")
gdf.to_parquet(name("geochem-4elements", "parquet"))
subprocess.run(["tippecanoe", "-q", "--force", "-o", str(name("geochem-4elements", "pmtiles")), "-l", "geochem", "-Z", "5", "-z", "14", "-r1",
                "--no-feature-limit", "--no-tile-size-limit", "-n", "YOKOZEatlas2026_morigawa_geochem-4elements_v1.0.0_AS",
                "-A", "産総研地質調査総合センター「関東の地球化学図」を加工して作成", str(name("geochem-4elements", "geojson"))], check=True)
print(len(table), "試料 ×", len(ELEMENTS), "元素")
