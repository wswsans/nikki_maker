# ひので字日記自動作成プログラム
## requirements
### pip
requirements.txt があります。
```sh
pip install -r requirements.txt
```

### GitHub
* [pdf2png](https://github.com/kaorukobo/pdf2png-mac)

### config
日記に関するコンフィグは `configs/README_config.md` にテンプレートがあります。
```sh
NIKKI_CONFIG="nikki config path here"
PDF2PNG_PATH="pdf2png path here"
```

### ひので字
* [kana2hinodeji](https://github.com/wswsans/kana2hinodeji)
* [NKC02 Hinodeji](https://www.pixiv.net/artworks/20528558)
* LuaLaTeX

## 動作
* `{config.output}/nikki{YYYY}/M{MM}/{MMDD}/` が作られる。(以下、作業ディレクトリ)
* `templates/origin.md` が作業ディレクトリにコピーされる。これが日記のファイルになる。
* あなたが `{MMDD}_origin.md` を編集する。
* wakachi2latex.py により、表音表記と文節切りになったファイル `{MMDD}_edited.md` が作成される。
* あなたが `{MMDD}_edited.md` に間違いがないか確認する。
* 確認後、texファイル `{MMDD}.tex` が作成される。
* あなたが `{MMDD}.tex` からpdfにする。
* ページ数が`{config.page}`以下ならそのまま画像が作られる。これより多い場合、進まない。
* ツイートするかどうか聞かれ、する場合はツイートされる。(ツイートAPIの無料枠が消えたことにより、この部分はコメントアウトされている)

## TL;DR
### nikki_makerをlnにより別の場所に置く場合
helper_programとtemplatesフォルダもlnしてください。
```sh
ln -s .../nikki_maker/helper_program ...
ln -s .../nikki_maker/templates ...
```

### GitHubに別にリポジトリがあるファイル
* [hyouon.py](https://github.com/wswsans/hyouon_bunsetsu)

### ひので字じゃなくて普通に日記にしたい場合
* wakachi2latex.pyのjson_to_tex関数に対し、
```
- result += "\n\\" + "sub" * layer + "section{\\hinodejiMod{" + del_comment(title) + "}}" + "\n"
+ result += "\n\\" + "sub" * layer + "section{" + del_comment(title) + "}" + "\n"
```
```
- temp += "\\hinodejiMod{\n" + i.rstrip('\r\n') + "\n}\n\n"
+ temp += i.rstrip('\r\n') + "\n\n"
```
hinodejiModの部分を削除するだけ。

* nikki_maker
```
- python $HELPERS/hyouon.py -f ${MAINFILE}_origin.md -o ${MAINFILE}_edited.md
+ ln ${MAINFILE}_origin.md ${MAINFILE}_edited.md
```
editedをなくして全てoriginの方にしても良いが、編集する行数が多いのでlnで対応させる。