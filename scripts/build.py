"""text.md の文を template.html に流し込み、docs/index.html を作る。

使い方: python3 scripts/build.py
text.md の【札】の下の文を直してから打つ。札ごと消した所は、ページからも消える。
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def read_text(path):
    """「# 節」と「【札】」で区切って {節/札: 文} にする。「メモ：」の行は捨てる。"""
    blocks, section, label = {}, "", None
    for line in path.read_text().splitlines():
        if line.startswith("# "):
            section, label = re.split(r"[ 　]", line[2:].strip())[0], None
            blocks[section + "/題"] = [line[2:].strip()]
        elif m := re.fullmatch(r"【(.+?)】\s*", line):
            label = f"{section}/{m[1]}"
            if label in blocks:
                sys.exit(f"札が重なっています: {label}")
            blocks[label] = []
        elif label and not line.startswith("メモ："):
            blocks[label].append(line.rstrip())
    out = {k: "\n".join(v).strip() for k, v in blocks.items()}
    return {k: v for k, v in out.items() if v and not v.startswith("（ここに")}


def inline(s):
    s = html.escape(s.strip())
    return re.sub(r"\[([^\]]+)\]\((https://[^)\s]+)\)", r'<a href="\2">\1</a>', s)


def lines(s):
    return [x for x in s.split("\n") if x.strip()]


def items(s):
    """1 行に 1 つ、または「 ／ 」（前後が半角の空き）で並べたもの。"""
    return [x.strip() for x in re.split(r"\n| ／ ", s) if x.strip()]


def render(key, how, s):
    if how == "":
        return "<br>".join(inline(x) for x in lines(s))
    if how == "p":
        return "\n".join(f"<p>{'<br>'.join(inline(x) for x in lines(p))}</p>" for p in re.split(r"\n\s*\n", s))
    if how.isdigit():
        found = items(s)
        if int(how) > len(found):
            sys.exit(f"{key} は {how} つ以上並べてください（今は {len(found)}）")
        return inline(found[int(how) - 1])
    if how == "num":  # 数字を大きく見せる
        return re.sub(r" ?(\d[\d,]*) ?", r"<b> \1 </b>", render(key, "", s))
    if how == "amount":  # 「42 万台」の行だけ
        n, unit = lines(s)[0].split(" ", 1)
        return f"{inline(n)}<small> {inline(unit)}</small>"
    if how == "share":
        return re.match(r"\d+", s)[0]
    if how == "rest":
        return "<br>".join(inline(x) for x in lines(s)[1:])
    if how == "spec":
        out = []
        for i, row in enumerate(lines(s)):
            name, value = re.split(r"　", row, maxsplit=1)
            m = re.fullmatch(r"([\d,]+) (\S+)", value)
            dd = f"<dd>{m[1]}<small>{m[2]}</small></dd>" if m else f'<dd class="type">{inline(value)}</dd>'
            out.append(f"<div><dt>{inline(name)}</dt>{dd}</div>")
        return "\n".join(out)
    if how == "steps":  # 「1　場面を決める。説明」
        out = []
        for row in lines(s):
            head, _, rest = re.sub(r"^\d+　", "", row).partition("。")
            out.append(f"<li><b>{inline(head)}</b>{inline(rest)}</li>")
        return "\n".join(out)
    if how == "json":
        return json.dumps(items(s), ensure_ascii=False).replace("<", "\\u003c")
    raise ValueError(how)


def build():
    text = read_text(ROOT / "text.md")
    page = (ROOT / "template.html").read_text()
    known = {m.split("|")[0] for m in re.findall(r"\{\{[?/]?([^{}]+)\}\}", page)}
    extra = [k for k in text if k not in known and not k.endswith("/題")]
    if extra:
        sys.exit("ページに置き場所の無い札があります（template.html に足す）: " + "、".join(extra))
    while (new := re.sub(r"\{\{\?([^{}]+)\}\}((?:(?!\{\{\?).)*?)\{\{/\1\}\}", lambda m: m[2] if m[1] in text else "", page, flags=re.S)) != page:
        page = new

    def fill(m):
        key, _, how = m[1].partition("|")
        if key not in text:
            sys.exit(f"消せない札です。text.md に戻してください: {key}")
        return render(key, how, text[key])

    page = re.sub(r"\{\{([^{}]+)\}\}", fill, page)
    return re.sub(r"\n\s*\n+", "\n", page)


if __name__ == "__main__":
    (ROOT / "docs/index.html").write_text(build())
    print("docs/index.html を作りました")
