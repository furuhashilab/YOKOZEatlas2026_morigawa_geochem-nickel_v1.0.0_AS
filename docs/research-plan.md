# これからやること：砂の値は、測る前に予測できるか

2026年12月24日時点の計画（案）です。採取に必要な許可と、測定の方法は確認中です。

## 問い

横瀬川流域の川砂のクロムとニッケルは、上流の緑色岩の割合だけで予測できるか。できない場所には、何があるか。

ここでの緑色岩は、地質図の「変成玄武岩」と「苦鉄質片岩」を合わせたものです。

## きっかけになった結果

横瀬の試料4613027は、ニッケルが関東の1,457試料で一番高い値でした。何と比べるかで、見え方が変わります。

| 比べる相手 | クロム | ニッケル |
|---|---:|---:|
| 関東の中央値 | 17.2倍 | 18.4倍 |
| 上流の緑色岩の割合から予測した値 | 約1.5倍 | 約1.9倍 |

予測した値と比べると、4613027より大きく上に外れた試料が、64試料のうちクロムで12、ニッケルで11あります。関東で一番高い砂も、この土地の石から考えると、飛び抜けた値ではないかもしれません。

## 測る前の予測

20 km以内の64試料から式を作り、このデータでは測られていない4つの沢の値を予測しました。

| 沢 | 緑色岩 | クロムの予測 (mg/kg) | ニッケルの予測 (mg/kg) |
|---|---:|---:|---:|
| A | 99% | 1,250（625〜2,500） | 430（215〜860） |
| B | 94% | 1,190（595〜2,380） | 410（205〜820） |
| C | 92% | 1,170（585〜2,340） | 400（200〜800） |
| E | 100% | 1,260（630〜2,520） | 430（215〜860） |

かっこ内は、予測の半分から2倍までの範囲です。比較のため、緑色岩のない沢も測ります。そこでの予測は、クロム100（50〜200）、ニッケル40（20〜80）です。場所は、採取の前にここへ書き足します。

- 表：[prediction.csv](../data/processed/YOKOZEatlas2026_morigawa_prediction_v1.0.0_AS.csv)
- 計算：[scripts/predict.py](../scripts/predict.py)
- 沢の位置：[scripts/candidates.html](../scripts/candidates.html)

### 当たり・外れの決め方

測る前に決めておきます。

- **当たり**：実測値が、予測の半分から2倍に入る
- **外れ**：その範囲に入らない

1試料ずつ外して試すと、この範囲に入ったのはクロムで64試料中51、ニッケルで52でした。関東全体で同じ値を予測した場合より良いかどうかも、合わせて示します。

## 現地でやること

1. **採る前に下見する。** 沢に水があるか、近づけるか、許可がいるかを確かめる
2. **砂を採る。** 4つの沢、緑色岩のない沢、4613027の近くの複数の場所
3. **川をさかのぼる。** 沢の分かれ道で両方の砂を測り、どこから値が高くなるかを追う
4. **石を数える。** 沢ごとに石の種類を記録し、地質図の割合と比べる
5. **結果を地図に足す。** 予測と実測を並べて表示する

砂は、元のデータと条件をそろえるため、0.175 mm以下にふるい、磁石で磁性鉱物を除きます。測るのは全量のクロムとニッケルです。

## 新しいところ、すでにあること

### すでにあること

- 上流の石の割合から、川砂の「ふつうの値」（背景値）を推定する方法は、鉱山を探す研究で以前から使われています［1］［2］
- 背景値の推定を、環境の評価に使う研究もあります［3］
- 日本でも、産総研が全国の川砂を対象に、流域で一番多い石と53元素の関係を調べています［4］
- 超苦鉄質岩の地域で、川砂のクロムやニッケルが高くなることも知られています［5］

そのため、**方法そのものや、「緑色岩が多いと高い」ことは、新しい発見ではありません。**

### この計画で加えたいこと

1. **測る前に、予測と判定の基準を公開する。** 測られていない小さな沢で、当たるかどうかを後から誰でも確かめられる
2. **広い調査では見えない、小さな沢まで調べる。** 今のデータでは、横瀬川の流域の試料は6つだけ
3. **関東で一番ニッケルが高い砂の出どころを、現地でさかのぼって調べる**
4. **公開データだけで、同じ計算をくり返せるようにする。** 計算のページ、予測の表、結果の地図をすべて公開する
5. **地域で値を読むときの比べ方を示す。** 「関東の何倍か」だけでなく、「その土地の石から予想される値の何倍か」を並べる

同じ組み合わせの研究は、2026年12月24日に行った2回の論文検索では見つかりませんでした。網羅的な調査ではないので、これから確かめます。

## 弱いところ

- 式は、流域が重なる試料も含む64試料から作ったもので、1つずつ独立したデータではありません
- 緑色岩が100%の試料は2つだけです。その実測値（クロム955と597）は、予測の1,260より低い値でした。A、B、C、Eの予測も高すぎる可能性があります
- 地質図は20万分の1で、境目がずれていることがあります
- 式は緑色岩の割合しか見ていません。蛇紋岩、重い鉱物の集まり、人の活動は入っていません
- 産総研と違う装置で測る場合は、値をそのまま比べられるか確かめる必要があります
- 川砂の値から、水や土の安全、危険は判断できません

## 参考文献

1. Shahrestani, S., Mokhtari, A. R., Alipour-Asll, M. (2018) Assessment of Estimated Bedrock and Stream Sediment Geochemical Backgrounds in Catchment Basin Analysis. *Natural Resources Research*. https://doi.org/10.1007/s11053-018-9437-9
2. Garousi Nezhad, S., Mokhtari, A. R., Roshani Rodsari, P. (2016) The true sample catchment basin approach in the analysis of stream sediment geochemical data. *Ore Geology Reviews*. https://doi.org/10.1016/j.oregeorev.2016.12.008
3. Iannone, A., Guarino, A., et al. (2025) Can contamination indices performance be improved by accounting for the dilution effect when dealing with stream sediments? *EGU General Assembly Conference Abstracts*. https://doi.org/10.5194/egusphere-egu24-16836 （学会要旨）
4. Ohta, A., Imai, N., et al. (2021) Watershed analysis for geochemical mapping in Japan based on a hydrologic model: The concentrations of 53 elements and the dominant lithology in a drainage basin. *Geochemical Journal*. https://doi.org/10.2343/geochemj.2.0618
5. Ohta, A., Imai, N., et al. (2005) Influence of surface geology and mineral deposits on the spatial distributions of elemental concentrations in the stream sediments of Hokkaido, Japan. *Journal of Geochemical Exploration*. https://doi.org/10.1016/j.gexplo.2005.04.002

どれも要旨で確認したもので、本文はこれから読みます。

---

計算と文章の作成には、AI（Claude）を使っています。
