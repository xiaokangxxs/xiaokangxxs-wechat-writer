#!/usr/bin/env python3
"""Render the bundled 4:5 3D cover with local fonts, without a browser or network."""
import argparse
import base64
from io import BytesIO
from pathlib import Path
import os
import re

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    raise SystemExit("This renderer needs Pillow. Or use assets/cover-editor.html offline.")

ROOT = Path(__file__).resolve().parents[1]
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
    canvas = asset(source, "art")
    if canvas.size != (1122, 1402):
        raise ValueError("The bundled art does not match the 1122 × 1402 template")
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
    p.add_argument("--topic", required=True)
    p.add_argument("--description", required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--font", type=Path, help="Path to a CJK regular font")
    p.add_argument("--bold-font", type=Path, help="Path to a CJK bold font")
    p.add_argument("--font-index", type=int, default=0, help="Font face index for a supplied TTC")
    render(p.parse_args(), p)
