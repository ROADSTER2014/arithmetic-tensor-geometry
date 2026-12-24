# 算術テンソル幾何

**テンソル幾何学とabc予想 ／ 算術テンソル幾何の応用**　全10巻

整数の足し算、素数の分布、楕円曲線の有理点、数の代数的独立性に、テンソルを使ってどう近づけるか。小さな行列の計算から始め、局所での評価を大域的な不等式に結び付ける考え方を学ぶ、日本語の教科書です。

[![PDFの更新](https://github.com/ROADSTER2014/arithmetic-tensor-geometry/actions/workflows/books.yml/badge.svg?branch=main)](https://github.com/ROADSTER2014/arithmetic-tensor-geometry/actions/workflows/books.yml)

## 各巻を読む

| 巻 | 内容 | PDF | TeX |
| --- | --- | :---: | :---: |
| 第1巻　本編 | 整数の具体例から始め、テンソルの評価を使ってabc予想に至る論証をたどる | [読む](pdf/vol1.pdf) | [原稿](src/vol1.tex) |
| 第2巻　技術的補題とその証明 | 消滅と非消滅、equivariant polarization、Hermite interpolation を掘り下げる | [読む](pdf/vol2.pdf) | [原稿](src/vol2.tex) |
| 第3巻　予備知識と代数群への応用 | 付値や jet を復習し、旗多様体と Bruhat 分解を見る | [読む](pdf/vol3.pdf) | [原稿](src/vol3.tex) |
| 第4巻　算術テンソル幾何とリーマン予想 | ゼータ関数の零点から素数の偏りを取り出し、同じテンソルに対する上界と下界を比較する | [読む](pdf/vol4.pdf) | [原稿](src/vol4.tex) |
| 第5巻　算術テンソル幾何とBSD予想 | 有限体の点数を交点として数え、中心の零点の位数と有理点群の階数を結ぶ二つの不等式を追う | [読む](pdf/vol5.pdf) | [原稿](src/vol5.tex) |
| 第6巻　算術テンソル幾何とシャヌエル予想 | 入力と指数の代数的独立性を、経路の積分、ジェットの平均消滅次数、留数から読み解く | [読む](pdf/vol6.pdf) | [原稿](src/vol6.tex) |
| 第7巻　算術テンソル幾何と奇数ゼータ値の代数的独立性 | 反復積分と多重ゼータ値を具体的に計算し、周期の比較が形式的な関係を数の関係に結び付ける仕組みを追う | [読む](pdf/vol7.pdf) | [原稿](src/vol7.tex) |
| 第8巻　算術テンソル幾何とVojta予想 | 射影直線上の高さと切断された数え上げから、境界への接触と例外集合を考える | [読む](pdf/vol8.pdf) | [原稿](src/vol8.tex) |
| 第9巻　算術テンソル幾何とMumford–Tate予想 | アーベル多様体のホッジ構造と各素数でのガロア作用を、保存されるテンソルを通じて比べる | [読む](pdf/vol9.pdf) | [原稿](src/vol9.tex) |
| 第10巻　算術テンソル幾何とTate予想 | 正標数の因子の類を調べ、テンソル冪を使う議論と大域関数体上のBSD公式への応用をたどる | [読む](pdf/vol10.pdf) | [原稿](src/vol10.tex) |

**初めて読む方へ**　第1巻の巻頭図で全体を見渡し、用語に詰まったら第3巻を、補題の証明を追うときは第2巻を開いてください。リーマン予想から入りたい方には、第4巻の巻頭図、序章、第4章の二つの定理、第7章の順をおすすめします。

**BSD予想から読む方へ**　第5巻の序章と第1・2章で、2元体上に同じ五点を持つ二曲線を比べます。第7章で結論を見てから、第3章で点数と交点数の関係を確認してください。第4章は有理点から係数の消滅へ、第5・6章はその逆向きへ進みます。

**超越数論から読む方へ**　第6巻は序章と第1章から第7章に進むと、シャヌエル予想が五つの定数について何を意味するかが分かります。証明の構造を追うときは、第3章の評価行、第5章の消滅次数、第6章の同時比較を順に参照してください。

## 出典と範囲

第1〜4巻は、[原論文と関連資料](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints)の論証を読み解くために、生成AIを用いて作成した学習資料です。各巻に原典の節番号・参照箇所と、解説用の例・演習を記載しています。技術的な結果の一部は引用しています。解説全体を独立に査読・形式検証したものではありません。

第5巻は OpenAI, [*On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over ℚ*（2026年12月19日版）](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf) を読み解くために生成AIを用いて作成しました。主題は有理数体上の楕円曲線について主原稿が述べる階数等式です。一般の先頭係数の公式は予想として扱います。技術的な結果は一部を引用し、[形式化の対象](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/docs/386.md)と本巻独自の計算・演習を区別しています。本巻は独立査読・形式検証を受けていません。

第6巻以降は、[OpenAI の数学研究原稿集](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2) の各原稿を読むために、生成AIを用いて作成した学習資料です。原稿が主張する結果と、本シリーズで補った計算・証明・模型を区別しています。各巻の巻末から原典と該当箇所を確認できます。原稿や本解説の独立査読・形式検証は行っていません。

## 訂正・共同編集

誤植の報告は [Issues](https://github.com/ROADSTER2014/arithmetic-tensor-geometry/issues) へ、巻・節・該当箇所を添えてお寄せください。編集者は表の「原稿」から該当巻を開きます。変更が `main` に入ると、GitHub Actions が該当するPDFを同じリンクで更新します。[編集手順とビルド方法](CONTRIBUTING.md) をご覧ください。
