#!/bin/python
# 分かち書きされた文章をひので字日記に埋め込むコード

import sys, argparse, json, re, markdown_to_json

def load_json(filename):
    # jsonを読み込む
    if filename == "":
        return None
    with open(filename, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.decoder.JSONDecodeError as e:
            print(f"{filename} Error: {e}")
            exit(1)

# orig_txtのtarg_txtをrepl_txtにする
def replacer(orig_txt, repl_txt, targ_txt):
    res = list()
    for i in orig_txt.split("\n"):
        if i == targ_txt:
            res.append(repl_txt)
        else:
            res.append(i)
    return "\n".join(res)

# %%% COPY_NIKKI_AREA %%%
# temp = "\\hinodejiMod{\n"
# temp += "\n}\n\n\\hinodejiMod{\n".join( data[0].split("\n\n") )
# temp += "\n}"
# temp = ""
def del_comment(txt):
    return re.sub(r"<!--.*?-->", "", txt, flags=re.DOTALL)
# markdown_to_jsonの多分完全な逆変換
def json_to_markdown(jsondata, layer=1):
    result = ""
    if jsondata == None:
        return ""
    elif isinstance(jsondata, dict):
        for title, i in jsondata.items():
            result += "\n" + "#" * layer + del_comment(title) + "\n"
            result += json_to_markdown(i, layer+1)
    elif isinstance(jsondata, list):
        for i in jsondata:
            if isinstance(i, str):
                result += "  " * layer + "* " + i
            else:
                result += json_to_markdown(i, layer+1)
    else:
        return del_comment(jsondata) + "\n"
    return result.rstrip()
# 上とほぼ同じだが、(sub)sectionとenumerateを追加した上, 通常の文字のところにhinodejiModが加えられている。
def json_to_tex(jsondata, layer=0):
    result = ""
    if jsondata == None:
        return ""
    elif isinstance(jsondata, dict):
        for title, i in jsondata.items():
            result += "\n\\" + "sub" * layer + "section{\\hinodejiMod{" + del_comment(title) + "}}" + "\n"
            result += json_to_tex(i, layer+1)
    elif isinstance(jsondata, list):
        result += "\\begin{enumerate}\n"
        for i in jsondata:
            if isinstance(i, str):
                result += "\\item " * layer + i + "\n"
            else:
                result += json_to_tex(i, layer+1)
        result += "\\end{enumerate}"
    else:
        temp = ""
        for i in del_comment(jsondata).split("\n\n"):
            if i == "":
                continue
            temp += "\\hinodejiMod{\n" + i.rstrip('\r\n') + "\n}\n\n"
        return temp.rstrip() + "\n"
    return result.rstrip() + "\n"

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument("-i", "--input", help="入力(JSON)")
    parser.add_argument("-o", "--output", help="出力(TeX)")
    parser.add_argument("-t", "--template", help="テンプレートファイル")
    args = parser.parse_args()

    inp_fname = args.input
    out_fname = args.output
    temp_fname = args.template

    with open(inp_fname, "r") as f:
        input_data = markdown_to_json.dictify(f.read())
    with open(temp_fname, "r") as f:
        result_text = f.read()

    CPAREA = "%%% COPY_NIKKI_AREA %%%"
    result_text = replacer(result_text, json_to_tex(input_data), CPAREA)

    if out_fname == None:
        print( result_text )
    else:
        with open(out_fname, "w") as f:
            f.write(result_text)
