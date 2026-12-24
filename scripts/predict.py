"""上流の緑色岩（変成玄武岩・苦鉄質片岩）の割合から、川砂のクロムとニッケルを予測する。

式：濃度 = a×緑色岩の割合 + b×(1−緑色岩の割合)
a と b は、予測と実測の比（対数）のずれの合計が最小になるように、64試料から決める。
使い方：python3 scripts/predict.py
"""
import csv, math
P = 'data/processed/YOKOZEatlas2026_morigawa_'
rows = list(csv.DictReader(open(P + 'upstream-64samples_v1.0.0_AS.csv', encoding='utf-8-sig')))
D = [(r['sample_no'], float(r['mafic_metamorphic_percent']) / 100, float(r['Cr_mg_kg']), float(r['Ni_mg_kg'])) for r in rows]
CREEKS = [('A', 139.12751, 35.97988, 0.31, 99), ('C', 139.13112, 35.97752, 0.63, 92), ('D', 139.10966, 35.98044, 1.04, 74), ('E', 139.11429, 35.99085, 0.20, 100)]

def fit(d, j, grid):
    best = None
    for a in range(*grid[0]):
        for b in range(*grid[1]):
            e = sum(abs(math.log((a * x[1] + b * (1 - x[1])) / x[j])) for x in d)
            if best is None or e < best[0]:
                best = (e, a, b)
    return best[1:]

out = {}
for name, j, grid in (('Cr', 2, ((300, 2001, 20), (50, 201, 5))), ('Ni', 3, ((100, 801, 10), (20, 101, 5)))):
    a, b = fit(D, j, grid)
    # 1試料ずつ外して予測し、実測÷予測の散らばりを見る
    res = {}
    for x in D:
        a1, b1 = fit([y for y in D if y is not x], j, grid)
        res[x[0]] = x[j] / (a1 * x[1] + b1 * (1 - x[1]))
    s = sorted(res.values()); n = len(s)
    print(name, 'a', a, 'b', b, '半分〜2倍に入る', sum(.5 <= v <= 2 for v in s), '/', n, '4613027の実測÷予測', round(res['4613027'], 2), '上から', sum(v > res['4613027'] for v in s) + 1, '番目')
    print('   大きく外れる', sorted(((round(v, 2), k) for k, v in res.items() if v < .5 or v > 2)))
    out[name] = (a, b)

with open(P + 'prediction_v1.0.0_AS.csv', 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.writer(f)
    w.writerow(['creek', 'outlet_lon', 'outlet_lat', 'upstream_area_km2', 'metabasalt_percent', 'Cr_predicted_mg_kg', 'Cr_half', 'Cr_double', 'Ni_predicted_mg_kg', 'Ni_half', 'Ni_double', 'predicted_on', 'Cr_measured_mg_kg', 'Ni_measured_mg_kg'])
    for c, x, y, k, p in CREEKS:
        v = [round((a * p + b * (100 - p)) / 100, -1) for a, b in (out['Cr'], out['Ni'])]
        w.writerow([c, x, y, k, p] + [int(t) for q in v for t in (q, q / 2, q * 2)] + ['2026-12-24', '', ''])
print(open(P + 'prediction_v1.0.0_AS.csv', encoding='utf-8-sig').read())
