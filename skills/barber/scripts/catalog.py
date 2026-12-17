"""Curate the bundled Barber catalog. A plain invocation only lists candidates."""
import argparse
import hashlib
import html
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
INDEX = ASSETS / "catalog.json"
INBOX = ASSETS / "inbox"
FORMATS = {"PNG": ".png", "JPEG": ".jpg", "WEBP": ".webp"}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inspect(path):
    with Image.open(path) as image:
        if image.format not in FORMATS or getattr(image, "is_animated", False):
            raise ValueError(f"需要 PNG、JPEG 或 WebP 静帧：{path.name}")
        image.load()
        return digest(path), FORMATS[image.format]


def browser():
    for cmd in ("chrome", "msedge", "chromium", "google-chrome"):
        exe = shutil.which(cmd)
        if exe:
            return exe
    for key in ("ProgramFiles", "ProgramFiles(x86)", "LOCALAPPDATA"):
        if key in os.environ:
            for name in ("Google/Chrome/Application/chrome.exe", "Microsoft/Edge/Application/msedge.exe"):
                candidate = Path(os.environ[key]) / name
                if candidate.is_file():
                    return str(candidate)
    raise RuntimeError("未找到本地 Chrome 或 Edge")


def sheet(group, page, total, paths, temp):
    cols = 6 if len(group) > 20 else 5 if len(group) > 12 else min(4, len(group))
    width = 64 + 344 * cols
    height = 128 + 500 * math.ceil(len(group) / cols)
    cards = "".join(
        f'<article><img src="{paths[s["id"]].as_uri()}"><div><b>{s["id"]}</b>'
        f'<span>{html.escape(s["name"])}</span></div></article>' for s in group
    )
    gap = (-len(group)) % cols
    if gap >= 2:
        cards += f'<aside style="grid-column:span {gap}"><strong>选发型</strong>发一张人像，告诉我想试的编号。<br>可以一次选多款。<br><br>没找到合适的？<br>也可以直接上传发型参考图。</aside>'
    source = temp / f"page-{page}.html"
    output = temp / f"page-{page}.png"
    source.write_text("""<!doctype html><meta charset="utf-8"><style>
*{box-sizing:border-box}body{background:#efeee9;color:#171b1c;margin:32px;
font:22px 'Microsoft YaHei',sans-serif}header,div{display:flex;align-items:center}
header{justify-content:space-between;height:64px;padding:0 8px 14px;font:700 36px Arial}
small{font:20px 'Microsoft YaHei',sans-serif}main{display:grid;grid-template-columns:repeat(COLS,344px)}
aside{margin:8px;background:#222721;color:white;padding:54px 42px;font-size:26px;line-height:1.65}
strong{display:block;font-size:38px;color:#d5ef89;margin-bottom:28px}
article{background:white;margin:8px}img{display:block;width:328px;height:420px;object-fit:contain}
div{height:64px;padding:0 12px;gap:12px}b{font:700 24px 'Arial',sans-serif;background:#d5ef89;
padding:5px 9px}span{font-weight:600;white-space:nowrap}
</style>""".replace("COLS", str(cols)) +
        f"<header>Barber<small>发型目录　 /　{group[0]['id']} – {group[-1]['id']}　 /　{page:02} of {total:02}</small></header><main>{cards}</main>",
        encoding="utf-8")
    subprocess.run([browser(), "--headless", "--disable-background-networking", "--no-first-run",
                    "--disable-sync", "--no-default-browser-check", "--allow-file-access-from-files",
                    "--force-device-scale-factor=1", "--hide-scrollbars", "--run-all-compositor-stages-before-draw",
                    f"--user-data-dir={temp / 'profile'}", f"--window-size={width},{height}",
                    f"--screenshot={output}", source.as_uri()], timeout=90, check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    with Image.open(output) as image:
        if image.size != (width, height):
            raise ValueError(f"集合图尺寸异常：{image.size}")
        image.verify()
    return output


def main():
    parser = argparse.ArgumentParser()
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--add", type=Path)
    modes.add_argument("--rebuild", action="store_true")
    args = parser.parse_args()
    rows = json.loads(INDEX.read_text(encoding="utf-8"))["styles"]
    known, paths = {}, {}
    for row in rows:
        path = ROOT / row["file"]
        if digest(path) != row["sha256"] or row["id"] in paths:
            raise ValueError(f"原图或编号异常：{row['id']}")
        paths[row["id"]] = path
        known[row["sha256"]] = row["id"]
    INBOX.mkdir(exist_ok=True)
    if not args.add and not args.rebuild:
        print(f"内置 {len(rows)} 款，投放目录 {INBOX}")
        key = lambda p: [int(t) if t.isdigit() else t.casefold() for t in re.split(r"(\d+)", p.name)]
        for path in sorted(INBOX.iterdir(), key=key):
            if path.is_file() and not path.is_symlink():
                try:
                    print(known.get(inspect(path)[0], "待选"), path.name)
                except (OSError, ValueError) as error:
                    print("跳过", path.name, error)
        return

    first = len(rows)
    number = max((int(row["id"][1:]) for row in rows), default=0)
    if args.add:
        for item in json.loads(args.add.read_text(encoding="utf-8-sig")):
            source, name = item["file"], item["name"].strip()
            path = INBOX / source
            if path.name != source or path.is_symlink() or path.resolve().parent != INBOX.resolve():
                raise ValueError(source)
            sha, ext = inspect(path)
            if sha in known:
                print("已收录", known[sha], source)
                continue
            if not 1 <= len(name) <= 9 or not name.isprintable():
                raise ValueError(f"请使用 1 至 9 字短名：{source}")
            number += 1
            code = f"B{number:03}"
            known[sha], paths[code] = code, path
            rows.append(dict(id=code, name=name, source=source, sha256=sha, file=f"assets/styles/{code}{ext}"))
        if len(rows) == first:
            return
    if not rows:
        print("尚未收录发型")
        return
    with tempfile.TemporaryDirectory(dir=ASSETS, ignore_cleanup_errors=True) as scratch:
        temp = Path(scratch)
        count = math.ceil(len(rows) / 30)
        pages = [sheet(rows[i*30:i*30+30], i+1, count, paths, temp) for i in range(count)]
        for row in rows[first:]:
            dest = ROOT / row["file"]
            dest.parent.mkdir(exist_ok=True)
            if not dest.exists():
                with dest.open("xb") as stream:
                    stream.write(paths[row["id"]].read_bytes())
            if digest(dest) != row["sha256"]:
                raise ValueError(f"原图校验失败：{dest}")
        sheets = []
        for i, page in enumerate(pages, 1):
            target = ASSETS / f"catalog-{i:02}.png"
            page.replace(target)
            sheets.append(target.relative_to(ROOT).as_posix())
        updated = temp / "catalog.json"
        updated.write_text(json.dumps(dict(styles=rows, sheets=sheets), ensure_ascii=False, indent=2) + "\n",
                           encoding="utf-8")
        updated.replace(INDEX)
    for row in rows[first:]:
        print(row["id"], row["source"], row["name"])
    print(f"共 {len(rows)} 款，{count} 页")


if __name__ == "__main__":
    main()
