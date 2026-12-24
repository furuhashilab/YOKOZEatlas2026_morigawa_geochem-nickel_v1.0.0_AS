# 横瀬川のニッケル、どこから来た？

横瀬川の川底の砂を調べたら、ニッケルが関東の約3倍でした。街の影響なのか、上流の石や地層なのかを、ほかの元素と比べて考えた地図です。

👉 **[地図を開く](https://furuhashilab.github.io/YOKOZEatlas2026_morigawa_geochem-nickel_v1.0.0_AS/)**（「▶ 1分で見る」で、8つの場面を順に見られます）

📖 [ブログ記事](docs/blog.md)


12月 YOKOZE Atlas ハッカソン by MORIGAWA の作品です。

## きっかけ

MORIGAWAでは「大地の健康診断」という体験会が開かれています。公開されている記事［11］には、金属の測定が見当たりませんでした。

そこで、周辺の流域ですでに調査されている川底の砂のデータを使い、横瀬川の周りに特徴的な値があるかどうかを調べました。

## 分かったこと

- **ニッケルが、関東の約3倍。** 中央値は、関東が25.4 mg/kg、横瀬川の6試料が80.4 mg/kg（[元データ](#比べた値の元データ)）
- **高いのは、横瀬だけではない。** 20 km以内の58試料のうち、53が関東の中央値より高い
- **関東で一番高い1か所は、曽沢（曽沢川）の試料。** 上流の約9割が緑色岩（変成玄武岩）で、これが有力な候補です。まだ確かめていないので、砂を採り直して調べる予定です。[くわしく](#なぜ1か所だけ飛び抜けて高い)

### 比べた値の元データ

関東の値は、産総研「[関東の地球化学図](https://gbank.gsj.jp/geochemmap/kanto/kantodata.html)」の1,457試料から計算した**中央値**（小さい順に並べた真ん中の値）です。平均値ではありません。

- 産総研の元データ：[kanto.csv](https://gbank.gsj.jp/geochemmap/kanto/data/kanto.csv)
- このリポジトリに保存したもの：[data/raw/kanto.csv](data/raw/kanto.csv)

| 元素 | kanto.csvの列 | 関東の中央値 | 横瀬川6試料の中央値 | 比 |
|---|---|---:|---:|---:|
| ニッケル | `Ni` | 25.4 mg/kg | 80.4 mg/kg | 3.2倍 |
| クロム | `Cr` | 64.2 mg/kg | 201.8 mg/kg | 3.1倍 |
| マグネシウム（酸化物） | `Mg` | 3.4 % | 5.2 % | 1.5倍 |
| 亜鉛 | `Zn` | 152.1 mg/kg | 104.4 mg/kg | 0.7倍 |

## 提出データセット

### RAWデータ（加工していない元データ）

| ファイル | 中身 | 入手元 |
|---|---|---|
| **[data/raw/kanto.csv](data/raw/kanto.csv)** | **主データ。関東1,457試料、53元素** | [産総研「関東の地球化学図」](https://gbank.gsj.jp/geochemmap/kanto/kantodata.html)（[CSV](https://gbank.gsj.jp/geochemmap/kanto/data/kanto.csv)） |
| [data/raw/yokozegawa_osm.geojson](data/raw/yokozegawa_osm.geojson) | 横瀬川の線 | [OpenStreetMap](https://www.openstreetmap.org/copyright) |
| [data/raw/YOKOZEriverWatershed.geojson](data/raw/YOKOZEriverWatershed.geojson) | 横瀬川の流域界 | [YOKOZE Atlas 2026](https://github.com/furuhashilab/YOKOZEatlas2026) |

### 変換したデータ

**横瀬川の6試料 × 主要4元素（ニッケル、クロム、マグネシウム、亜鉛）**

同じデータを、4つの形式で用意しました。

| 形式 | ファイル |
|---|---|
| GeoJSON | [YOKOZEatlas2026_morigawa_geochem-4elements_v1.0.0_AS.geojson](data/processed/YOKOZEatlas2026_morigawa_geochem-4elements_v1.0.0_AS.geojson) |
| PMTiles | [YOKOZEatlas2026_morigawa_geochem-4elements_v1.0.0_AS.pmtiles](data/processed/YOKOZEatlas2026_morigawa_geochem-4elements_v1.0.0_AS.pmtiles) |
| FlatGeobuf | [YOKOZEatlas2026_morigawa_geochem-4elements_v1.0.0_AS.fgb](data/processed/YOKOZEatlas2026_morigawa_geochem-4elements_v1.0.0_AS.fgb) |
| GeoParquet | [YOKOZEatlas2026_morigawa_geochem-4elements_v1.0.0_AS.parquet](data/processed/YOKOZEatlas2026_morigawa_geochem-4elements_v1.0.0_AS.parquet) |

表で開く場合は [CSV](data/processed/YOKOZEatlas2026_morigawa_geochem-4elements_v1.0.0_AS.csv)、元のRAWデータは [kanto.csv](data/raw/kanto.csv) です。測定値、関東の中央値、比、1,457試料中の順位が入っています。`python3 scripts/build_4elements.py` で作り直せます。

### 使ったデータ

使ったデータは5つです。

| | データ | 役割 | ファイル |
|---|---|---|---|
| **1** | **産総研「[関東の地球化学図](https://gbank.gsj.jp/geochemmap/kanto/kantodata.html)」** | **主データ（申請したもの）** | [kanto.csv](data/raw/kanto.csv) |
| 2 | [OpenStreetMap](https://www.openstreetmap.org/copyright) | 横瀬川の線 | [yokozegawa_osm.geojson](data/raw/yokozegawa_osm.geojson) |
| 3 | [YOKOZE Atlas 2026](https://github.com/furuhashilab/YOKOZEatlas2026) | 横瀬川の流域界 | [YOKOZEriverWatershed.geojson](data/raw/YOKOZEriverWatershed.geojson) |
| 4 | 国土地理院「[地理院タイル](https://maps.gsi.go.jp/development/ichiran.html)」 | 背景地図と立体の地形 | ファイルなし（表示するときに読み込む） |
| 5 | 産総研「[20万分の1日本シームレス地質図V2](https://gbank.gsj.jp/seamless/)」 | 上流の石を調べる | 結果：[upstream-geology.csv](data/processed/YOKOZEatlas2026_morigawa_upstream-geology_v1.0.0_AS.csv)、[upstream-4613027.geojson](data/processed/YOKOZEatlas2026_morigawa_upstream-4613027_v1.0.0_AS.geojson) |

この5つから作ったデータは、次のとおりです。主な成果は、横瀬川の6試料をまとめた `geochem-basin` です。

| 種類 | ファイル | 中身 |
|---|---|---|
| **変換後** | [YOKOZEatlas2026_morigawa_geochem-basin_v1.0.0_AS.geojson](data/processed/YOKOZEatlas2026_morigawa_geochem-basin_v1.0.0_AS.geojson) | **横瀬川の流域の6試料、53元素** |
| 変換後 | [YOKOZEatlas2026_morigawa_geochem-basin_v1.0.0_AS.csv](data/processed/YOKOZEatlas2026_morigawa_geochem-basin_v1.0.0_AS.csv) | 流域の6試料（表で開く用） |
| 変換後 | [YOKOZEatlas2026_morigawa_geochem-kanto_v1.0.0_AS.geojson](data/processed/YOKOZEatlas2026_morigawa_geochem-kanto_v1.0.0_AS.geojson) | 関東1,457試料の点 |
| 変換後 | [YOKOZEatlas2026_morigawa_geochem-53elements_v1.0.0_AS.csv](data/processed/YOKOZEatlas2026_morigawa_geochem-53elements_v1.0.0_AS.csv) | 53元素の比較表 |
| 変換後 | [YOKOZEatlas2026_morigawa_geochem-stats_v1.0.0_AS.json](data/processed/YOKOZEatlas2026_morigawa_geochem-stats_v1.0.0_AS.json) | 関東の中央値など |
| 変換後 | [YOKOZEatlas2026_morigawa_watershed_v1.0.0_AS.geojson](data/processed/YOKOZEatlas2026_morigawa_watershed_v1.0.0_AS.geojson) | 流域界（地図用） |
| 変換後 | [YOKOZEatlas2026_morigawa_river-osm_v1.0.0_AS.geojson](data/processed/YOKOZEatlas2026_morigawa_river-osm_v1.0.0_AS.geojson) | 横瀬川の線（地図用、ODbL） |
| 記録 | [YOKOZEatlas2026_morigawa_survey-records_v1.0.0_AS.csv](data/records/YOKOZEatlas2026_morigawa_survey-records_v1.0.0_AS.csv) | 試料ごとの調査記録 |

## どこから来た？

| もし原因が… | こうなるはず | 横瀬川の6試料 |
|---|---|---|
| 街の影響 | ニッケル、クロムと一緒に、亜鉛も高い［9］ | 亜鉛は、6つとも関東の中央値より**低い** |
| 上流の石や地層 | ニッケル、クロム、マグネシウムが高い［2］［10］ | クロムもマグネシウムも、6つとも関東の中央値より**高い** |

街よりも、石や地層のほうがデータと合います。

## なぜ1か所だけ飛び抜けて高い？

試料4613027は、横瀬川の流域にある**曽沢（曽沢川）**の試料です。ニッケルは関東の中央値の18.4倍で、1,457試料中1位でした。クロムは17.2倍です。地質図と標高を重ねて、理由を考えました。

> **2026年12月24日の訂正：** 産総研の座標のうち、番号が46で始まる試料は、古い基準（日本測地系）の値とみられます。地図の上で約450 mずれていたため、直して計算をやり直しました。以前の「0.25 km²の小さな沢」「平らな面の上」という説明は誤りでした。[くわしく](#座標の直し方)

### 上流の石を見る

| 試料 | 水が集まる範囲 | 上流の緑色岩 | クロム |
|---|---:|---:|---:|
| 4613027（曽沢） | 約3.9 km² | 89% | 1,103 mg/kg |
| 4613028（横瀬川の本流） | 約41 km² | 8% | 358 mg/kg |
| 4613029（横瀬川の本流とは別の沢） | 約13 km² | 0% | 114 mg/kg |

緑色岩は、地質図の「変成玄武岩」と「苦鉄質片岩」を合わせたものです。曽沢はほとんどが緑色岩で、本流ではほかの石の砂で薄まると考えられます。

![境目の拡大図と断面](docs/images/boundary-closeup.png)

### ほかの試料でも同じか

4613027から約20 km以内の64試料で調べました（[表](data/processed/YOKOZEatlas2026_morigawa_upstream-64samples_v1.0.0_AS.csv)、[計算に使ったページ](scripts/compare.html)）。

| 上流の緑色岩 | 試料数 | ニッケルの中央値 | クロムの中央値 |
|---|---:|---:|---:|
| 0% | 35 | 36 mg/kg | 76 mg/kg |
| 0〜15% | 11 | 83 mg/kg | 196 mg/kg |
| 15〜45% | 8 | 189 mg/kg | 456 mg/kg |
| 45%より多い | 10 | 251 mg/kg | 647 mg/kg |

- 緑色岩が多いほど、高い傾向があります（順位相関は、ニッケル0.76、クロム0.81）
- クロムの高い上位10試料は、すべて緑色岩の境目から1 km以内でした。ただし、近いだけでは高くなりません。1 km以内でも、上流の緑色岩が10%未満の9試料は中央値172、10%以上の13試料は665 mg/kgです

### 石から予想すると、飛び抜けていない

緑色岩の割合から値を予想する式を作りました（[計算](scripts/predict.py)）。4613027を除いて作った式で予想し、実測と比べると、次のようになります。

| 比べる相手 | クロム | ニッケル |
|---|---:|---:|
| 関東の中央値 | 17.2倍 | 18.4倍 |
| 上流の石から予想した値 | **約1.0倍** | **約1.3倍** |

64試料のうち、実測が予想の半分から2倍に入ったのは、クロムで56、ニッケルで54でした。関東で一番高い砂も、この土地の石からは予想できる値かもしれません。

合わない試料もあります。5102004は緑色岩が52%なのにクロム79 mg/kg、5101013は15%なのに1,080 mg/kgです。理由は分かっていません。

![クロムと地質図を重ねた地図](docs/images/overlay-geology-chromium.png)

### まだ確かめていないこと

**緑色岩が本当に供給源かは、未確認です。** 分かったのは「緑色岩が多い沢ほど高い」という関係までで、沢の石は見ていません。

- 海底の玄武岩の平均は、クロム254 mg/kgです［12］。この地域の緑色岩の沢は、それより高い値になります。クロムの多い**ピクライト**や**蛇紋岩**、クロムを含む重い鉱物が混じっている可能性があります
- 横瀬町の苅米から丸山にかけては、御荷鉾（みかぶ）緑色岩類という玄武岩の溶岩などが分布しています［14］。約7 km北東の堂平山のあたりでは、同じ御荷鉾の石の中にピクライトが報告されています［15］
- 蛇紋岩の産地は、定峰峠や皆野町、毛呂山町［13］などで知られています。横瀬町内の産地は見つかりませんでした。地質図でも、曽沢の上流には描かれていません

**街や産業の影響も試しました。** 増えやすい元素を見ると、4613027では鉛が0.30倍（1,457試料中1,417位）、ヒ素が0.19倍（1,453位）、亜鉛が0.68倍（1,188位）と低く、合いにくい結果でした。ただし、砕いた石や盛り土が運び込まれた可能性は、元素だけでは否定できません。

流域が重なる試料もあるため、64件は独立していません。境目の位置は20万分の1地質図によるもので、ずれることがあります。

### 座標の直し方

`kanto.csv` には、どの基準の座標かが書かれていません。そのまま地図に置くと、番号が46で始まる試料の多くが、川から離れていました。日本測地系とみて世界測地系に直すと、約20 km以内の35試料すべてが、2 km²以上の水を集める川から50 m以内に来ました（[確かめたページ](scripts/datum.html)）。

ほかの番号（37、38、51、52）は、直さないほうが川に合います。47は、平らな土地が多く判断できなかったので、直していません。これは計算から分かったことで、産総研にはまだ確認していません。

元の `kanto.csv` は変えていません。変換後のファイルの座標だけを直しています（[scripts/coords.py](scripts/coords.py)）。測定値、中央値、順位、「関東の約3倍」という結果は変わりません。

## 注意

- 川底の砂のデータです。MORIGAWAの土の代わりにはなりません
- 「高い」は、関東のほかの試料と比べた結果です。このデータだけでは、汚染とも安全とも言えません［8］
- 6試料の採取は2011年12月〜2014年3月です。今の値ではありません

## これからやること

**砂の値は、測る前に予測できるか。** 上流の石の割合から値を予測し、まだ測られていない沢で確かめる計画です（2026年12月24日時点の案。採取の許可と測定の方法は確認中）。

曽沢の試料のニッケルは、関東の中央値の18.4倍です。でも、上流の緑色岩の割合から予測した値と比べると、約1.3倍でした。何と比べるかで、「高い」の意味が変わります。

| 沢（A、C、D、E） | 予測 |
|---|---|
| クロム | 約910〜1,200 mg/kg |
| ニッケル | 約320〜410 mg/kg |

実測値が予測の半分から2倍に入れば「当たり」とします。測る前に公開し、外れても結果を残します。

**新しいところ：** 上流の石から値を推定する方法は、以前からあります。この計画で加えたいのは、次の3つです。

1. 測る前に、予測と判定の基準を公開して確かめる
2. 広い調査では見えない小さな沢まで調べ、関東で一番ニッケルが高い曽沢の砂の出どころを追う
3. 公開データだけでくり返せる形にし、結果を地図に足していく

📄 [計画、先行研究、弱いところ](docs/research-plan.md)

---

# くわしい説明

### 6試料の値

| 試料 | ニッケル (mg/kg) | 関東の中央値との比 | 1,457試料中の順位 | 理由 |
|---|---:|---:|---:|---|
| 4613027 | 468.8 | 18.4倍 | 1位（上位0.1%） | 予測あり（未確認） |
| 4613028 | 146.2 | 5.7倍 | 30位（上位2.1%） | 未判定 |
| 5101002 | 83.3 | 3.3倍 | 85位（上位5.8%） | 未判定 |
| 4613023 | 77.4 | 3.0倍 | 98位（上位6.7%） | 未判定 |
| 4613030 | 54.2 | 2.1倍 | 199位（上位13.7%） | 未判定 |
| 4613029 | 53.8 | 2.1倍 | 210位（上位14.4%） | 未判定 |

ニッケル、クロム、亜鉛を並べると、こうなります（mg/kg、かっこ内は関東の中央値との比）。

| 試料 | ニッケル | クロム | 亜鉛 |
|---|---:|---:|---:|
| 4613027 | 468.8（18.4倍） | 1102.7（17.2倍） | 103.4（0.7倍） |
| 4613028 | 146.2（5.7倍） | 357.6（5.6倍） | 89.5（0.6倍） |
| 5101002 | 83.3（3.3倍） | 258.9（4.0倍） | 93.8（0.6倍） |
| 4613023 | 77.4（3.0倍） | 144.8（2.3倍） | 119.2（0.8倍） |
| 4613030 | 54.2（2.1倍） | 117.9（1.8倍） | 108.6（0.7倍） |
| 4613029 | 53.8（2.1倍） | 113.6（1.8倍） | 105.4（0.7倍） |
| **関東の中央値** | 25.4 | 64.2 | 152.1 |

ニッケルとクロムは6つとも1倍より高く、亜鉛は6つとも1倍より低い値です。

倍率は、丸める前の値で計算しています（80.379÷25.445＝3.16）。

クロムは3.14倍です。ただし、どの1試料を外すかで2.25〜4.03倍と大きく動くので、安定しているニッケルを主役にしました。53元素のうち48元素は、関東の中央値の0.5〜2倍に入ります。

最も高い4613027では、Mg、Cr、Co、Ni、Euの5元素が、関東全体で見た外れ値の目安（中央値＋2MAD）より高い値でした。Mgは8.72 %で、目安の8.69 %をわずかに上回るだけです。

秩父の北隣の寄居地域には、超苦鉄質岩があると報告されています［6］。4613027の上流については[予測](#なぜ1か所だけ飛び抜けて高い)まで進めましたが、現地調査はしていません。

### 近くの試料と比べた結果

| 比べる相手 | 試料数 | 横瀬川の6試料は |
|---|---:|---:|
| 関東全体 | 1,457 | 3.16倍 |
| 30 km以内 | 125 | 1.8倍 |
| **20 km以内** | **58** | **1.4倍** |
| 15 km以内 | 32 | 1.3倍 |
| 10 km以内 | 14 | 2.3倍 |

距離は、最も高い試料4613027から測りました。流域の6試料は、近くの試料に含めていません。倍率は範囲の取り方で変わりますが、20 km以内の58試料のうち53が関東の中央値より高いことから、この一帯が高いと判断しました。

同じ流域の中でも差は大きく、4613027と約1 km離れた4613029では、ニッケルが8.7倍違います。

### 関東全体の地図で見ると

関東の1,457試料すべてで「特に高い場所」を探しました（特に高い＝外れ値の目安、中央値＋2MADより高い）。

| | 特に高い試料 | 横瀬（4613027）から50 km以内 | 東京駅から50 km以内 |
|---|---:|---:|---:|
| ニッケル | 63 | **41（65%）** | 24（38%） |
| 亜鉛 | 83 | 18（22%） | **66（80%）** |
| 参考：全試料 | 1,457 | 325（22%） | 479（33%） |

ニッケルが高い場所は、横瀬から埼玉西部へ帯のように並びます。亜鉛が高い場所は、東京の周りに集まります。**横瀬は、ニッケルの側にありました。**

50 kmという区切りは、分布を見たあとに決めた目安です。2つの円は一部重なります。砂は川で運ばれるので、平野の高い試料が上流から来た可能性もあります。

### このデータで言えないこと

- **基準値と比べたものではない。** 「高い」は、関東の1,457試料の中で見て高いという意味です。環境基準などを超えたという意味ではありません。汚染かどうかは判定していません。人の活動の影響も分けていません。
- **中央値はバックグラウンド値ではない。** 中央値も外れ値の目安も、ISO 19258の手順で決めた値ではありません。
- **独立した6地点ではない。** 試料は6件だけで、同じ水系にあり集水域が重なります。そのため、1件ずつ記録しました。
- **植栽地の土の値の代わりにならない。** 河川堆積物は上流の地質を反映し、植栽地の土はその場所でできた土です。でき方が違います。この値は80メッシュ（0.175 mm）以下の細かい粒を、磁性鉱物を除いて測ったものです［4］。土全体の値ではなく、6試料の中央値も代わりになりません。
- **植物が吸える量ではない。** 全量濃度です。交換性Ca・Mg・K、pH、有効態リン酸は別に測る必要があります。
- **クロムは全量の値。** 六価クロムの量を示すものではありません。
- **今の値とは言えない。** 6試料の採取は2011年12月〜2014年3月です。試料ごとの日付は公開されていません。
- **偶然に目安より高くなる元素もありえる。** 53元素を同時に見ているためです。

### いつのデータ？

| | 時期 |
|---|---|
| 横瀬川の6試料の採取 | 2011年12月〜2014年3月 |
| 関東のほかの試料の採取 | 同じ。ただし千葉周辺の一部（5万分の1図幅の姉崎、千葉、佐倉、龍ケ崎）は2002年8月〜2003年8月 |
| 試料ごとの採取日、分析した日 | 確認した産総研の資料に書かれていない |

採取の時期は、今井・岡井（2017）の63ページによります［4］。

### 計算の方法

1. 元素ごとに値を常用対数にする。0と記録された12個の値は、対数を使う計算から除く
2. 外れ値の目安を2通り計算する
   - 中央値＋2MAD（MADは1.4826倍）
   - 箱ひげ図の上側の内側フェンス（第3四分位＋1.5×四分位範囲）
3. 目安より高い元素を、試料ごとの個別調査記録に書く

平均＋2標準偏差は外れ値の影響を受けやすいため、使っていません［1］。同じ2つの目安は、河川堆積物の研究でも使われています［3］。

### 確かめ方

`python3 scripts/verify.py` で、数値が元データと合うか、言えないことを言っていないかを調べられます。`python3 scripts/build_data.py` で、データを作り直せます。

### ファイル

```
index.html                 ウェブマップ（MapLibre GL JS）
data/raw/                  元データ（加工なし）
data/records/              個別調査記録（毎年ここを更新する）
data/processed/            GeoJSON・JSON・CSV
scripts/build_data.py      変換と集計
scripts/build_4elements.py 提出データセット（4形式）を作る
scripts/verify.py          数値と言い回しの検証
docs/blog.md               ブログ原稿
docs/talk.md               発表の原稿
docs/research-plan.md      これからやることと、測る前の予測
scripts/coords.py          試料の座標を世界測地系にそろえる
scripts/predict.py         緑色岩の割合から値を予測する
scripts/upstream.html      水が集まる範囲と、上流の石の割合を計算する
```

## 参考文献

1. Reimann, C., Filzmoser, P., Garrett, R. G. (2005) Background and threshold: critical comparison of methods of determination. *Science of the Total Environment* 346, 1–16. https://doi.org/10.1016/j.scitotenv.2004.11.023
2. Ohta, A., Imai, N., et al. (2005) Influence of surface geology and mineral deposits on the spatial distributions of elemental concentrations in the stream sediments of Hokkaido, Japan. *Journal of Geochemical Exploration*. https://doi.org/10.1016/j.gexplo.2005.04.002 ／ https://consensus.app/papers/details/w:c36e5106-70b4-4e71-902a-8ad4d35555d9/
3. Medeiros Filho, L. C., Salomão, G. N., et al. (2025) Spatial distribution, potential sources and geochemical baseline of Fe and potentially toxic elements in stream sediments in Quadrilátero Ferrífero, Brazil. https://consensus.app/papers/details/w:052182e3-0685-4fc5-8ec7-fbfa424b904d/
4. 今井登・岡井貴司（2017）関東の地球化学図．GSJ地質ニュース 6(2), 62–72（採取と分析の方法は63〜64ページ）. https://www.gsj.jp/data/gcn/gsj_cn_vol6.no2_p62-72.pdf
5. 産業技術総合研究所「地球化学図による全国的な有害元素のバックグラウンドと環境汚染評価手法の高度化に関する研究」. https://www.env.go.jp/policy/digest/h16/pdf/mat06.pdf
6. 牧本博・竹内圭史（1992）寄居地域の地質．地域地質研究報告（5万分の1地質図幅），地質調査所. https://www.gsj.jp/data/50KGM/PDF/GSJ_MAP_G050_08027_1992_D.pdf
7. Ohta, A., Imai, N., et al. (2005) Application of multi-element statistical analysis for regional geochemical mapping in Central Japan. *Applied Geochemistry*. https://doi.org/10.1016/j.apgeochem.2004.12.005
8. 国土交通省「河川水質調査要領 第Ⅶ章 底質調査」. https://www.mlit.go.jp/river/shishin_guideline/kasen/suishitsu/youryou_ref7.pdf
9. Ohta, A., Imai, N., et al. (2011) Regional geochemical mapping in eastern Japan including the nation's capital, Tokyo. *Geochemistry: Exploration, Environment, Analysis*. https://doi.org/10.1144/1467-7873/10-042
10. Laterza, V., Franceschini, F. (2013) Influence of ophiolitic rocks on the spatial distribution of chromium and nickel in stream sediments of the Cecina River basin (Tuscany, Italy). *Ofioliti*. https://doi.org/10.4454/ofioliti.v38i1.416
11. モリジェネ「横瀬町MORIGAWA『大地の健康診断』体験会」. https://mori-gene.jp/morigawa-cfg/
12. Gale, A., Dalton, C. A., et al. (2013) The mean composition of ocean ridge basalts. *Geochemistry, Geophysics, Geosystems* 14, 489–518. https://doi.org/10.1029/2012GC004334 （表2の平均値）
13. 原英俊・久田健一郎（2021）関東山地東縁部に分布する蛇紋岩のクロムスピネル化学組成．地質調査研究報告 72(5), 447–458. https://www.gsj.jp/data/bulletin/72_05_03.pdf
14. 松岡喜久次・長谷川美行・沖村雄二・八尾昭（2016）埼玉県秩父市影森～横瀬町芦ヶ久保の秩父帯北帯の地質と産出したフズリナ類と放散虫化石．川博紀要 16, 33–42. https://www.river-museum.jp/wp/wp-content/uploads/2019/03/kawahaku-kiyouNo16_P33-42.pdf
15. Ichiyama, Y., Ishiwatari, A., et al. (2014) Jurassic plume-origin ophiolites in Japan: accreted fragments of oceanic plateaus. *Contributions to Mineralogy and Petrology* 168, 1019. https://doi.org/10.1007/s00410-014-1019-1

［2］［7］［9］［10］［15］は要旨で確認しました。

## ライセンスと出典

この作品のコード・文章・図は [CC BY 4.0](LICENSE.md) です。元データは次の条件に従います。

| データ | 出典 | 条件 |
|---|---|---|
| 地球化学図 | [産総研地質調査総合センター「関東の地球化学図」](https://gbank.gsj.jp/geochemmap/kanto/kantodata.html)を加工して作成 | [利用規約](https://www.gsj.jp/license/license.html)（CC BY 4.0互換） |
| 地質図 | [産総研地質調査総合センター「20万分の1日本シームレス地質図V2」](https://gbank.gsj.jp/seamless/)を加工して作成 | [利用条件](https://gbank.gsj.jp/seamless/agreement_en.html) |
| 横瀬川の線 | [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright) | ODbL 1.0（`yokozegawa_osm.geojson` と `river-osm` のGeoJSON） |
| 流域界 | [YOKOZE Atlas 2026](https://github.com/furuhashilab/YOKOZEatlas2026) | CC0 |
| 背景地図、立体の地形（標高タイルを変換し、高さを1.5倍に強調） | [地理院タイル](https://maps.gsi.go.jp/development/ichiran.html) | 出典を表示して利用 |

産総研やMORIGAWAが作成したものではありません。

集計、地図の制作、文章の作成に、生成AI（Claude）を使いました。

![グラフィックレコーディング](docs/images/graphic-recording.png)
