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
