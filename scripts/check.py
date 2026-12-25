"""公開してよい状態かを調べる。1 つでも引っかかれば終了コード 1。

使い方: python3 scripts/check.py          手元だけで済む点検
        python3 scripts/check.py --links  出典のリンクも開いてみる

外に出したくない語は private-words.txt に 1 行 1 語で書く。
このファイル自体は git に入らない。
"""
import re
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

import build

ROOT = build.ROOT
SITE = ROOT / "docs"
PATTERNS = {
    "手元のパス": r"/Users/[^/\s]+|/home/[^/\s]+|[A-Z]:\\Users\\",
    "メールアドレス": r"[\w.+-]+@[\w-]+\.[A-Za-z][\w.]+",
    "鍵らしい文字列": r"gh[pousr]_\w{30,}|github_pat_\w{20,}|sk-[\w-]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY",
}
problems = []


def git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True).stdout


def bad(where, what):
    problems.append(f"{where}: {what}")


# 1. git に入る物すべてを、文字として読む
words_file = ROOT / "private-words.txt"
words = [w.strip() for w in words_file.read_text().splitlines() if w.strip()] if words_file.exists() else []
if not words:
    bad("private-words.txt", "外に出さない語の一覧が無い")
names = git("ls-files", "--cached", "--others", "--exclude-standard", "-z").split("\0")
files = [ROOT / n for n in names if n and (ROOT / n).is_file()]
if words_file in files:
    bad("private-words.txt", "git に入る状態になっている（.gitignore を見る）")
for f in files:
    data = f.read_bytes()
    name = str(f.relative_to(ROOT))
    media = f.suffix in (".webp", ".mp4", ".png", ".jpg")
    text = name + "\n" + data.decode("utf-8", "ignore")
    for w in words:
        if w.lower() in text.lower():
            bad(name, "private-words.txt の語が入っている")
            break
    for what, p in PATTERNS.items():
        if media and what == "メールアドレス":  # 画像の並びが偶然当てはまるので見ない
            continue
        if re.search(p, text) and name != "scripts/check.py":
            bad(name, f"{what}が入っている")
    if media and any(tag in data for tag in (b"EXIF", b"XMP ", b"Exif\0", b"http://ns.adobe.com")):
        bad(name, "写真に撮影情報が残っている")
    if f.suffix in (".png", ".jpg", ".blend") and name != "docs/images/og.jpg":  # og.jpg は SNS 用
        bad(name, "変換していない元の素材が入っている")

# 2. 過去のコミットにも残っていないか
for w in words:
    if git("log", "--all", "--oneline", "-i", f"-G{re.escape(w)}") or git("log", "--all", "--oneline", "-i", "-F", f"--grep={w}"):
        bad("Git の履歴", "private-words.txt の語が残っている")
        break
for mail in set(git("log", "--all", "--format=%ae%n%ce").split()):
    if not mail.endswith("noreply.github.com"):
        bad("Git の履歴", "匿名用ではないメールアドレスでコミットしている")

# 3. ページ
page = (SITE / "index.html").read_text()
if page != build.build():
    bad("docs/index.html", "text.md と合っていない（scripts/build.py を打つ）")
used = set(re.findall(r'(?:src|poster)="(images/[^"]+)"', page))
used |= set(re.findall(r'content="https://[^"]+/(images/[^"]+)"', page))
used |= {f"images/{c}_{v}.webp" for c in ("A", "B", "C", "D", "L25", "L50", "L100", "L125") for v in ("side", "seat", "lowseat", "highseat")}
have = {str(p.relative_to(SITE)) for p in (SITE / "images").iterdir() if p.name != ".DS_Store"}
for n in sorted(used - have):
    bad(n, "ページが使っているのに無い")
for n in sorted(have - used):
    bad(n, "どこからも使っていない")
for anchor in set(re.findall(r'href="#([^"]+)"', page)):
    if f'id="{anchor}"' not in page:
        bad("docs/index.html", f"#{anchor} の行き先が無い")

# 4. 出典
if "--links" in sys.argv:
    for url in sorted(set(re.findall(r'href="(https://[^"#]+)', page))):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            urllib.request.urlopen(req, timeout=20).close()
        except urllib.error.HTTPError as e:
            print(f"人が開いて確かめる（{e.code}）: {url}")
        except Exception as e:
            bad(url, f"開けない（{e}）")

for p in problems:
    print("×", p)
print(f"{len(files)} 個を点検。" + (f"直す所が {len(problems)} 件あります。" if problems else "引っかかった所はありません。"))
sys.exit(bool(problems))
