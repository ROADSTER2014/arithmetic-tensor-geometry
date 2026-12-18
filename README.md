# 算術テンソル幾何

**テンソル幾何学とabc予想 ／ 算術テンソル幾何とリーマン予想**　全4巻

整数の足し算や素数の分布に、テンソルを使ってどう近づけるか。小さな行列の計算から始め、局所での評価を大域的な不等式に結び付ける考え方を学ぶ、日本語の教科書です。

[![PDFの更新](https://github.com/ROADSTER2014/arithmetic-tensor-geometry/actions/workflows/books.yml/badge.svg?branch=main)](https://github.com/ROADSTER2014/arithmetic-tensor-geometry/actions/workflows/books.yml)

## 四冊を読む

| 巻 | 内容 | PDF | TeX |
| --- | --- | :---: | :---: |
| 第1巻　本編 | 整数の具体例から始め、テンソルの評価を使ってabc予想に至る論証をたどる | [読む](pdf/vol1.pdf) | [原稿](src/vol1.tex) |
| 第2巻　技術的補題とその証明 | 消滅と非消滅、equivariant polarization、Hermite interpolation を掘り下げる | [読む](pdf/vol2.pdf) | [原稿](src/vol2.tex) |
| 第3巻　予備知識と代数群への応用 | 付値や jet を復習し、旗多様体と Bruhat 分解を見る | [読む](pdf/vol3.pdf) | [原稿](src/vol3.tex) |
| 第4巻　算術テンソル幾何とリーマン予想 | ゼータ関数の零点から素数の偏りを取り出し、同じテンソルに対する上界と下界を比較する | [読む](pdf/vol4.pdf) | [原稿](src/vol4.tex) |

**初めて読む方へ**　第1巻の巻頭図で全体を見渡し、用語に詰まったら第3巻を、補題の証明を追うときは第2巻を開いてください。リーマン予想から入りたい方には、第4巻の巻頭図、序章、第4章の二つの定理、第7章の順をおすすめします。

## 出典と範囲

このシリーズは、[原論文と関連資料](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints)の論証を読み解くために、生成AIを用いて作成した学習資料です。各巻に原典の節番号・参照箇所と、解説用の例・演習を記載しています。技術的な結果の一部は引用しています。解説全体を独立に査読・形式検証したものではありません。

## 訂正・共同編集

誤植の報告は [Issues](https://github.com/ROADSTER2014/arithmetic-tensor-geometry/issues) へ、巻・節・該当箇所を添えてお寄せください。編集者は表の「原稿」から該当巻を開きます。変更が `main` に入ると、GitHub Actions が該当するPDFを同じリンクで更新します。[編集手順とビルド方法](CONTRIBUTING.md) をご覧ください。
