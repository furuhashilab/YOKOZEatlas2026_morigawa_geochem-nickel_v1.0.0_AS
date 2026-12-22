"""数値を元データから計算し直し、公開する文章と照合する。
使い方: python3 scripts/verify.py
1) 主な数値が kanto.csv から再計算した値と合うか
2) 言えないことを言っていないか（使わないと決めた言い回しが残っていないか）
"""
import csv, statistics as st, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
rows = list(csv.DictReader(open(ROOT / "data/raw/kanto.csv", encoding="utf-8-sig")))
ni = {r["No"]: float(r["Ni"]) for r in rows}  # 4615021 と 4615021' は別の試料なので、番号は元のまま使う
assert len(ni) == len(rows)
six = ["5101002", "4613027", "4613028", "4613029", "4613030", "4613023"]
kanto, basin = st.median(ni.values()), sorted(ni[s] for s in six)
med, med5 = st.median(basin), st.median(basin[:-1])
worst = max(1 + sum(v > ni[s] for v in ni.values()) for s in six)
checks = [
    ("関東の試料数", len(rows), 1457), ("関東全体の中央値", round(kanto, 1), 25.4), ("流域6試料の中央値", round(med, 1), 80.4),
    ("倍率", round(med / kanto, 2), 3.16), ("最高値", round(basin[-1], 1), 468.8), ("最高値は関東で最も高いか", basin[-1] == max(ni.values()), True),
    ("最高値を除いた中央値", round(med5, 1), 77.4), ("その倍率", round(med5 / kanto, 2), 3.04), ("6試料とも上位15%以内か", worst / len(rows) <= 0.15, True),
]
elements = [k for k in rows[0] if k not in ("No", "Keido", "Ido", "radiation")]
ratio, above = {}, {}
for e in elements:
    m = st.median(float(r[e]) for r in rows); v = [float(r[e]) for r in rows if r["No"] in six]
    ratio[e], above[e] = st.median(v) / m, sum(x > m for x in v)
checks += [
    ("関東の中央値の0.5〜2倍に入る元素の数", sum(0.5 <= x <= 2 for x in ratio.values()), 48), ("比が最も高い2元素", sorted(sorted(ratio, key=ratio.get)[-2:]), ["Cr", "Ni"]),
    ("クロムの倍率", round(ratio["Cr"], 2), 3.14), ("最高値を除いたクロムの倍率", round(st.median(sorted(float(r["Cr"]) for r in rows if r["No"] in six)[:-1]) / st.median(float(r["Cr"]) for r in rows), 2), 2.25), ("6試料とも関東の中央値より低い元素", sorted(e for e in elements if above[e] == 0), ["Cd", "Zn"]),
]
for e, want in (("Ni", (3.04, 3.27)), ("Cr", (2.25, 4.03))):  # どれか1試料を除いた倍率の幅
    v = sorted(float(r[e]) for r in rows if r["No"] in six); m = st.median(float(r[e]) for r in rows)
    one = [st.median(v[:i] + v[i + 1:]) / m for i in range(6)]
    checks.append((f"{e} 1試料を除いた倍率の幅", (round(min(one), 2), round(max(one), 2)), want))
checks.append(("6試料を除いた関東と比べた倍率", round(med / st.median(v for k, v in ni.items() if k not in six), 2), 3.17))
checks.append(("関東の中央値より高い試料の数（Cr, Mg, Co, Zn, Cd, Pb, Cu）", [above[e] for e in ("Cr", "Mg", "Co", "Zn", "Cd", "Pb", "Cu")], [6, 6, 4, 0, 0, 1, 4]))
import math


def km(a, b):  # 2点間の距離（球面）
    (x1, y1), (x2, y2) = [tuple(map(math.radians, p)) for p in (a, b)]
    return 6371 * 2 * math.asin(math.sqrt(math.sin((y2 - y1) / 2) ** 2 + math.cos(y1) * math.cos(y2) * math.sin((x2 - x1) / 2) ** 2))


def high(e):  # 目安1（対数の中央値＋2MAD）より高い試料の場所
    logs = [math.log10(float(r[e])) for r in rows if float(r[e]) > 0]; m = st.median(logs)
    cut = m + 2 * 1.4826 * st.median(abs(v - m) for v in logs)
    return [(float(r["Keido"]), float(r["Ido"])) for r in rows if float(r[e]) > 0 and math.log10(float(r[e])) > cut]


yokoze = next((float(r["Keido"]), float(r["Ido"])) for r in rows if r["No"] == "4613027"); tokyo = (139.7671, 35.6812)
every = [(float(r["Keido"]), float(r["Ido"])) for r in rows]
for e, name, c, want in (("Ni", "4613027", yokoze, (63, 41)), ("Zn", "東京駅", tokyo, (83, 66)), ("Ni", "東京駅", tokyo, (63, 24)), ("Zn", "4613027", yokoze, (83, 18))):
    h = high(e); checks.append((f"{e}が特に高い試料の数と、{name}から50km以内の数", (len(h), sum(km(p, c) <= 50 for p in h)), want))
checks.append(("50km以内の全試料（4613027、東京駅）", (sum(km(p, yokoze) <= 50 for p in every), sum(km(p, tokyo) <= 50 for p in every)), (325, 479)))
pos = {r["No"]: (float(r["Keido"]), float(r["Ido"])) for r in rows}
checks.append(("4613027と4613029の距離（km）、ニッケルの比", (round(km(pos["4613027"], pos["4613029"]), 1), round(ni["4613027"] / ni["4613029"], 1)), (1.0, 8.7)))
near = lambda e, d: [float(r[e]) for r in rows if r["No"] not in six and km(pos[r["No"]], yokoze) <= d]
checks.append(("近所と比べたニッケルの倍率（10、15、20、30 km以内）", [round(med / st.median(near("Ni", d)), 1) for d in (10, 15, 20, 30)], [2.3, 1.3, 1.4, 1.8]))
checks.append(("20 km以内の試料数と、関東の中央値より高い数", (len(near("Ni", 20)), sum(v > kanto for v in near("Ni", 20))), (58, 53)))
bad = 0
for label, got, want in checks:
    ok = got == want; bad += not ok
    print("合う  " if ok else "ちがう", label, got)
print(f"       6試料で最も低い順位 {worst}位（上位{worst / len(rows) * 100:.1f}%）")
NG = ["汚染を疑", "汚染が", "汚染され", "基準を超えています", "基準値を超えています", "危険な", "有害", "閾値を超え"]
for f in [ROOT / "index.html", ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md"))]:
    text = f.read_text(encoding="utf-8").replace("全国的な有害元素のバックグラウンド", "")  # 参考文献の題名は除く
    hit = [w for w in NG if w in text]; bad += len(hit)
    print("なし  " if not hit else "残り  ", f.name, "使わない言い回し", hit or "")
sys.exit(bool(bad))
