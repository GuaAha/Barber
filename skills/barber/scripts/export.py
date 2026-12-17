"""Verify one local TapNow original and export a new, correctly sized PNG."""
import argparse
import io
from pathlib import Path

from PIL import Image, ImageOps

PRIMARY = (2496, 3312)
STRICT = (2484, 3312)


def export(source, output, strict=False):
    target = STRICT if strict else PRIMARY
    if output.suffix.lower() != ".png":
        raise ValueError("导出文件名需要 .png 扩展名")
    if output.exists() or output.is_symlink():
        raise FileExistsError(f"目标文件已存在，请换一个路径 {output}")

    raw = source.read_bytes()
    with Image.open(io.BytesIO(raw)) as src:
        if src.format not in {"PNG", "JPEG", "WEBP"} or getattr(src, "is_animated", False):
            raise ValueError("需要 PNG、JPEG 或 WebP 单张原图")
        orientation = src.getexif().get(274, 1)
        img = ImageOps.exif_transpose(src)
        width, height = img.size
        # Allow small rounding differences between the 4K canvases only.
        if width < target[0] * 0.99 or height < target[1] * 0.99:
            raise ValueError(f"像素不足 {width} × {height}，请从 TapNow 取回 4K 原图")
        if abs((width / height) / (3 / 4) - 1) > 0.02:
            raise ValueError(f"原图比例异常 {width} × {height}，请核对节点和画幅")
        if src.format == "PNG" and img.size == target and orientation == 1:
            data = raw
            action = "原样复制"
        else:
            if img.mode not in ("RGB", "RGBA", "L", "LA"):
                img = img.convert("RGBA" if "transparency" in img.info else "RGB")
            if img.size == target:
                action = "按原尺寸导出"
            else:
                action = "等比取景"
                if width < target[0] or height < target[1]:
                    action += "（因像素取整略微放大）"
                img = ImageOps.fit(img, target, method=Image.Resampling.LANCZOS)
            buf = io.BytesIO()
            img.save(buf, "PNG")
            data = buf.getvalue()
    with Image.open(io.BytesIO(data)) as check:
        if check.format != "PNG" or check.size != target:
            raise ValueError("PNG 尺寸校验失败")
        check.verify()
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("xb") as dest:
        dest.write(data)
    with Image.open(output) as result:
        result.load()
        if result.size != target:
            raise ValueError("导出文件回读失败")
    return f"{source.name}  {width} × {height} → {target[0]} × {target[1]}  {action}  {output}"


def main():
    parser = argparse.ArgumentParser(description="核验并导出 Barber 4K 成片，保留源文件")
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--strict", action="store_true", help="另存严格 3:4 的 2484 × 3312 副本")
    args = parser.parse_args()
    try:
        print(export(args.source, args.output, args.strict))
    except (OSError, ValueError, Image.DecompressionBombError) as error:
        parser.exit(1, f"导出失败　{error}\n")


if __name__ == "__main__":
    main()
