# 編集とPDFの更新

## ブラウザで修正する

1. [原稿一覧](src) から該当する `vol1.tex` 〜 `vol18.tex` を開き、鉛筆のボタンで編集します。各巻は図や文献を含む一つのファイルです。
2. 変更内容を短く書いて **Commit changes** を選びます。複数人で同じ章を直すときは新しいブランチを作り、Pull Request で差分を確認してから `main` にマージしてください。
3. [Actions](https://github.com/ROADSTER2014/arithmetic-tensor-geometry/actions/workflows/books.yml) で完了を確認し、[PDF一覧](pdf) で修正箇所とその前後を確認します。PDFと `pdf/build.json` は自動生成されます。手で書き換える必要はありません。

原典の記述と補足を区別し、定理の仮定を変えるときは出典と理由を明記してください。巻番号や版表示を変更する場合は、表紙と PDF のタイトルも合わせます。

## 共同編集者の追加

所有者は [Settings → Collaborators](https://github.com/ROADSTER2014/arithmetic-tensor-geometry/settings/access) で **Add people** を選び、GitHubユーザー名を確認して招待します。承諾した人はリポジトリ全体への書き込み権限を持ちます。外部の読者も変更を提案できますが、提案だけで本文は更新されません。[GitHubの案内](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/inviting-collaborators-to-a-personal-repository)

## 手元で組版する

Python 3.10 以降、XeLaTeX、Noto Serif CJK JP、Noto Sans CJK JP、pdfinfo を使います。Ubuntu 24.04 での準備例です。

```bash
sudo apt-get update
sudo apt-get install -y python3 texlive-xetex texlive-latex-extra texlive-fonts-recommended fonts-noto-cjk poppler-utils
python3 scripts/build.py --list
python3 scripts/build.py
```

各巻を3回コンパイルし、未解決の相互参照、欠字、PDFのページ数を確認します。全巻の再生成は `python3 scripts/build.py --all` で行えます。TeXやフォントの版により改行やページ数が変わる場合があります。

## 新しい巻を加える

次の連番の原稿を `src/vol番号.tex` の形で追加し、README の表と本ページの巻数を更新します。例として第7巻の原稿名は `src/vol7.tex` です。既存の巻番号は変更せず、PDFと生成台帳は自動更新に任せます。途中の原稿が欠けると検査が止まります。

## 更新に失敗したら

Actions の失敗した実行を開き、エラーの出た巻と行を特定します。TeXのエラーがあれば直して再度コミットしてください。すべての対象巻が成功するまで、新しいPDFは公開されません。処理が重なった場合も強制プッシュはせず、最新の原稿とPDFのハッシュから未反映の巻を再判定します。全巻をもう一度組むには Actions で **Update textbook PDFs → Run workflow** を選び、`main` を指定します。
