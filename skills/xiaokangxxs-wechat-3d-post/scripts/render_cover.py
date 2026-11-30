#!/usr/bin/env python3
"""Add exact V5 cover typography to the fixed art or a pre-edited local art base."""
import argparse
import base64
from io import BytesIO
from pathlib import Path
import os
import re
import sys

try:
    from PIL import Image, ImageDraw, ImageFont, ImageOps
except ImportError:
    raise SystemExit("This renderer needs Pillow. Or use assets/cover-editor.html offline.")

ROOT = Path(__file__).resolve().parents[1]
SIZE = (1122, 1402)
DEFAULTS = [
    ("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
     "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 2),
    (os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts", "msyh.ttc"),
     os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts", "msyhbd.ttc"), 0),
    ("/System/Library/Fonts/PingFang.ttc", "/System/Library/Fonts/PingFang.ttc", 0),
]


def asset(source, name):
    content = re.search(r"loaded\(" + name + r",'data:image/(?:png|webp);base64,([A-Za-z0-9+/=]+)'\)", source)
    if not content:
        raise ValueError(f"Missing bundled image: {name}")
    return Image.open(BytesIO(base64.b64decode(content[1], validate=True))).convert("RGBA")


def cover_art(source, args, parser):
    if not args.art:
        print("提示：离线底图使用固定手势，仅更换文字；未定制当期手势。", file=sys.stderr)
        canvas = asset(source, "art")
        if canvas.size != SIZE:
            raise ValueError("The bundled art does not match the 1122 × 1402 template")
        return canvas
    if args.art.resolve() == args.output.resolve():
        parser.error("--art and --output must be different files")
    try:
        with Image.open(args.art, formats=("PNG", "WEBP", "JPEG")) as image:
            if getattr(image, "n_frames", 1) != 1:
                parser.error("--art must be a static image, not an animation")
            w, h = image.size
            if max(w, h) > 8192:
                parser.error("--art must be at most 8192 pixels on either edge")
            # Read display orientation before checking the 4:5 geometry.
            image = ImageOps.exif_transpose(image)
            w, h = image.size
            if w < 800 or h < 1000 or abs(w / h - 0.8) > 0.004:
                parser.error("--art must be portrait 4:5 (minimum 800 × 1000 pixels)")
            if image.mode not in ("RGB", "RGBA"):
                image = image.convert("RGBA")
            if image.mode == "RGBA" and image.getchannel("A").getextrema() != (255, 255):
                parser.error("--art must be opaque; composite it onto its final background first")
            return image.convert("RGBA").resize(SIZE, Image.Resampling.LANCZOS)
    except (OSError, ValueError, Image.DecompressionBombError) as exc:
        parser.error(f"Cannot read --art as a static PNG, WebP, or JPEG: {exc}")


def font_pair(args, parser):
    if args.font or args.bold_font:
        return args.font or args.bold_font, args.bold_font or args.font, args.font_index
    for normal, bold, index in DEFAULTS:
        if Path(normal).is_file() and Path(bold).is_file():
            return normal, bold, index
    parser.error("No CJK font found. Pass --font and optionally --bold-font, or use the HTML editor.")


def font_fit(text, max_width, start, minimum, path, index):
    for size in range(start, minimum - 1, -1):
        font = ImageFont.truetype(str(path), size, index=index)
        if font.getlength(text) <= max_width:
            return font
    return font


def render(args, parser):
    topic, detail = args.topic.strip(), args.description.strip()
    for name, value, limit in (("topic", topic, 18), ("description", detail, 36)):
        if not value or len(value) > limit or any(ord(x) < 32 for x in value):
            parser.error(f"{name} must be one line of 1–{limit} characters")
    if args.output.suffix.lower() != ".png":
        parser.error("--output must end in .png")
    normal, bold, index = font_pair(args, parser)
    source = (ROOT / "assets/cover-editor.html").read_text(encoding="utf-8")
    canvas = cover_art(source, args, parser)
    mark = asset(source, "raw").crop((268, 275, 992, 970)).resize((31, 30), Image.Resampling.LANCZOS)
    emblem = Image.new("RGBA", mark.size, "#E8F2FF")
    emblem.putalpha(mark.getchannel("A"))
    canvas.alpha_composite(emblem, (144, 142))
    draw = ImageDraw.Draw(canvas)
    ivory, yellow = "#FFF3E2", "#FFD65C"
    draw.text((190, 169), "小康新鲜事儿", font=ImageFont.truetype(str(bold), 35, index=index), fill=ivory, anchor="ls")
    draw.text((758, 169), "新鲜实验室", font=ImageFont.truetype(str(bold), 24, index=index), fill=ivory, anchor="ls")
    draw.rectangle((891, 153, 912, 155), fill=yellow)
    rule = Image.new("RGBA", (770, 1), (255, 244, 226, 94))
    canvas.alpha_composite(rule, (145, 201))

    font = font_fit(topic, 790, 117, 48, bold, index)
    length = int(font.getlength(topic) + 8)
    headline = Image.new("RGBA", (length, 155))
    heading = ImageDraw.Draw(headline)
    first, last = (topic[:-2], topic[-2:]) if len(topic) > 4 else (topic, "")
    heading.text((0, 122), first, font=font, fill=ivory, anchor="ls")
    if last:
        heading.text((font.getlength(first), 122), last, font=font, fill=yellow, anchor="ls")
    if length > 796:
        headline = headline.resize((796, 155), Image.Resampling.LANCZOS)
    canvas.alpha_composite(headline, (138, 226))

    detail_font = font_fit(detail, 768, 35, 20, normal, index)
    if detail_font.getlength(detail) > 768:
        parser.error("description is too wide for the card; shorten it")
    ImageDraw.Draw(canvas).text((146, 414), detail, font=detail_font, fill="#E4E9FF", anchor="ls")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    canvas.convert("RGB").save(args.output, "PNG", optimize=True)
    print(args.output)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--topic")
    p.add_argument("--description")
    p.add_argument("--output", type=Path)
    p.add_argument("--extract-base", type=Path, help="Export the exact bundled blank V5 art as PNG, without adding text")
    p.add_argument("--art", type=Path, help="Optional pre-edited blank V5 art; static opaque 4:5 PNG/WebP/JPEG")
    p.add_argument("--font", type=Path, help="Path to a CJK regular font")
    p.add_argument("--bold-font", type=Path, help="Path to a CJK bold font")
    p.add_argument("--font-index", type=int, default=0, help="Font face index for a supplied TTC")
    args = p.parse_args()
    if args.extract_base:
        if any(x is not None for x in (args.art, args.topic, args.description, args.output)):
            p.error("--extract-base cannot be combined with --art, --topic, --description or --output")
        if args.extract_base.suffix.lower() != ".png":
            p.error("--extract-base must end in .png")
        source = (ROOT / "assets/cover-editor.html").read_text(encoding="utf-8")
        base = asset(source, "art")
        if base.size != SIZE:
            raise ValueError("The bundled art does not match the 1122 × 1402 template")
        args.extract_base.parent.mkdir(parents=True, exist_ok=True)
        base.save(args.extract_base, "PNG", optimize=True)
        print(args.extract_base)
    else:
        if not all(x is not None for x in (args.topic, args.description, args.output)):
            p.error("--topic, --description and --output are required unless extracting the base")
        render(args, p)
