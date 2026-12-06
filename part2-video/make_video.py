#!/usr/bin/env python3
"""Renders part2-video/lp-letter.mp4 (1080x1350, 30 fps, about 47 s, silent with on-screen text).

    python part2-video/make_video.py            # full render
    python part2-video/make_video.py --stills   # key frames only, as PNGs, for checking layout

Needs Pillow and ffmpeg. Fonts: Inter if installed, else DejaVu Sans.
"""
import math
import os
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1350, 30
HERE = Path(__file__).resolve().parent
BG = (246, 244, 239)
INK = (27, 31, 36)
MUTED = (110, 116, 124)
BLUE = (42, 111, 151)
GREY = (196, 199, 204)
CARD = (255, 255, 255)
FADE = 0.35

FONT_DIRS = ["/usr/share/fonts/opentype/inter", "C:/Windows/Fonts", "/usr/share/fonts/truetype/dejavu"]


def font(weight: str, size: int):
    names = {"bold": ["Inter-Bold.otf", "InterDisplay-Bold.otf", "DejaVuSans-Bold.ttf", "arialbd.ttf"],
             "semi": ["Inter-SemiBold.otf", "DejaVuSans-Bold.ttf", "arialbd.ttf"],
             "reg": ["Inter-Regular.otf", "DejaVuSans.ttf", "arial.ttf"]}[weight]
    for d in FONT_DIRS:
        for n in names:
            p = Path(d) / n
            if p.exists():
                return ImageFont.truetype(str(p), size)
    return ImageFont.load_default()


def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def wrap(draw, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=f) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(img, text, f, x, y, maxw, color, alpha=1.0, dy=0, line_gap=1.22):
    """Draw wrapped text with opacity alpha, shifted up by dy px while appearing. Returns bottom y."""
    if alpha <= 0:
        d = ImageDraw.Draw(img)
        lines = wrap(d, text, f, maxw)
        return y + len(lines) * int(f.size * line_gap)
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    lines = wrap(d, text, f, maxw)
    yy = y + dy
    for ln in lines:
        d.text((x, yy), ln, font=f, fill=color + (int(255 * alpha),))
        yy += int(f.size * line_gap)
    img.alpha_composite(layer)
    return y + len(lines) * int(f.size * line_gap)


def appear(t, start, dur=0.6):
    a = ease((t - start) / dur)
    return a, int((1 - a) * 24)


def chrome(img, label=None):
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 10], fill=BLUE)
    if label:
        d.text((90, 92), label.upper(), font=font("semi", 26), fill=BLUE)
    d.text((90, H - 110), "Dana Whitlock  ·  Brindlepost", font=font("semi", 28), fill=INK)
    d.text((90, H - 70), "Fictional company. Made for a First Epic challenge.", font=font("reg", 22), fill=MUTED)


def base(label=None):
    img = Image.new("RGBA", (W, H), BG + (255,))
    chrome(img, label)
    return img


# ----------------------------------------------------------------------- scenes
def s1(t):
    img = base("For partners at small funds")
    a, dy = appear(t, 0.2, 0.8)
    text_block(img, "Your quarterly LP letter is built from whatever your founders sent you.", font("bold", 84), 90, 380, 900, INK, a, dy, 1.16)
    return img


def s2(t):
    img = base("Where the letter comes from")
    d = ImageDraw.Draw(img)
    boxes = ["Your founders", "You", "Your LPs"]
    top, bh, gap = 250, 130, 95
    for i, label in enumerate(boxes):
        a, dy = appear(t, 0.3 + i * 1.0, 0.6)
        if a <= 0:
            continue
        y = top + i * (bh + gap) + dy
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        ld.rounded_rectangle([90, y, W - 90, y + bh], radius=22, fill=CARD + (int(255 * a),), outline=(BLUE if i == 1 else GREY) + (int(255 * a),), width=4)
        f = font("bold", 50)
        tw = ld.textlength(label, font=f)
        ld.text(((W - tw) / 2, y + 36), label, font=f, fill=INK + (int(255 * a),))
        img.alpha_composite(layer)
        if i < 2:
            pa = ease((t - (0.9 + i * 1.0)) / 0.5)
            if pa > 0:
                x = W // 2
                y0 = top + i * (bh + gap) + bh + 10
                y1 = y0 + int((gap - 20) * pa)
                d.line([x, y0, x, y1], fill=BLUE, width=6)
                if pa >= 1:
                    d.polygon([(x - 16, y1 - 18), (x + 16, y1 - 18), (x, y1 + 2)], fill=BLUE)
    a, dy = appear(t, 3.2, 0.7)
    text_block(img, "Whatever reaches you from founders is what your LPs end up reading.", font("semi", 50), 90, 960, 900, INK, a, dy)
    return img


def s3(t):
    img = base("A typical quarter")
    d = ImageDraw.Draw(img)
    cols, rows, size, gap = 4, 3, 190, 30
    x0 = (W - (cols * size + (cols - 1) * gap)) // 2
    y0 = 200
    quiet = {2: 1.6, 5: 2.0, 9: 2.4, 11: 2.8}
    for k in range(cols * rows):
        r, c = divmod(k, cols)
        x, y = x0 + c * (size + gap), y0 + r * (size + gap)
        a = ease((t - 0.1 - k * 0.05) / 0.4)
        if a <= 0:
            continue
        q = ease((t - quiet[k]) / 0.5) if k in quiet else 0
        fill = tuple(int(CARD[i] * (1 - q) + (232, 233, 236)[i] * q) for i in range(3))
        d.rounded_rectangle([x, y, x + size, y + size], radius=18, fill=fill, outline=GREY, width=3)
        lines_col = tuple(int(BLUE[i] * (1 - q) + GREY[i] * q) for i in range(3))
        for j, wfrac in enumerate([0.62, 0.78, 0.5]):
            if q < 0.5:
                d.rounded_rectangle([x + 26, y + 40 + j * 38, x + 26 + int((size - 52) * wfrac), y + 56 + j * 38], radius=8, fill=lines_col)
        if q >= 0.5:
            f = font("semi", 26)
            msg = "no update"
            tw = d.textlength(msg, font=f)
            d.text((x + (size - tw) / 2, y + size / 2 - 16), msg, font=f, fill=MUTED)
    a, dy = appear(t, 3.4, 0.6)
    yb = text_block(img, "If a third of your companies went quiet,", font("semi", 52), 90, 900, 900, INK, a, dy)
    a2, dy2 = appear(t, 5.0, 0.6)
    text_block(img, "a third of your letter is guesswork.", font("bold", 52), 90, yb + 6, 900, BLUE, a2, dy2)
    return img


def s4(t):
    img = base("Why it matters more now")
    a, dy = appear(t, 0.2, 0.7)
    yb = text_block(img, "LPs now ask Fund I and Fund II managers how they report, as well as what they returned.", font("bold", 70), 90, 330, 900, INK, a, dy, 1.18)
    a2, dy2 = appear(t, 2.2, 0.6)
    text_block(img, "Sources: The Fund CFO newsletter, Jul 2026; Hustle Fund, Small Bets, Feb 2025.", font("reg", 28), 90, yb + 50, 900, MUTED, a2, dy2)
    return img


def s5(t):
    img = base("What to do")
    a, dy = appear(t, 0.2, 0.6)
    y = text_block(img, "So fix the inputs before quarter end:", font("bold", 64), 90, 230, 900, INK, a, dy) + 40
    items = [
        "One short list for every company: revenue or usage, cash, runway, what changed, one ask.",
        "The same date every month, with your own reminder.",
        "A running note per company as updates arrive.",
    ]
    d = ImageDraw.Draw(img)
    for i, it in enumerate(items):
        ai, dyi = appear(t, 1.4 + i * 1.6, 0.6)
        if ai > 0:
            layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
            ld = ImageDraw.Draw(layer)
            cy = y + dyi
            ld.ellipse([90, cy + 4, 150, cy + 64], fill=BLUE + (int(255 * ai),))
            f = font("bold", 34)
            n = str(i + 1)
            ld.text((120 - ld.textlength(n, font=f) / 2, cy + 13), n, font=f, fill=(255, 255, 255, int(255 * ai)))
            img.alpha_composite(layer)
        y = text_block(img, it, font("semi", 44), 180, y, 800, INK, ai, dyi) + 34
    return img


def s6(t):
    img = base()
    a, dy = appear(t, 0.2, 0.7)
    yb = text_block(img, "The list I'd send every portfolio company is in the comments.", font("bold", 72), 90, 330, 900, INK, a, dy, 1.16)
    a2, dy2 = appear(t, 1.4, 0.6)
    text_block(img, "Which part of your LP letter takes you longest?", font("bold", 60), 90, yb + 40, 900, BLUE, a2, dy2, 1.16)
    return img


SCENES = [(s1, 6.0), (s2, 8.0), (s3, 9.0), (s4, 7.0), (s5, 11.0), (s6, 6.0)]


def frame(fn, t, dur):
    img = fn(t)
    fade = min(1.0, t / FADE, (dur - t) / FADE)
    if fade < 1:
        img = Image.blend(Image.new("RGBA", (W, H), BG + (255,)), img, max(0.0, fade))
    return img.convert("RGB")


def render_scene(i, fn, dur):
    out = HERE / f"_scene{i}.mp4"
    tmp = HERE / f"_scene{i}.tmp.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", str(tmp)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for k in range(int(round(dur * FPS))):
        p.stdin.write(frame(fn, k / FPS, dur).tobytes())
    p.stdin.close()
    if p.wait() != 0:
        raise SystemExit(f"ffmpeg failed on scene {i}")
    os.replace(tmp, out)
    return out


def main():
    if "--stills" in sys.argv:
        for i, (fn, dur) in enumerate(SCENES):
            frame(fn, dur - 0.6, dur).save(HERE / f"_still{i + 1}.png")
        print("stills written")
        return
    parts = [render_scene(i, fn, dur) for i, (fn, dur) in enumerate(SCENES)]
    lst = HERE / "_concat.txt"
    lst.write_text("".join(f"file '{p.name}'\n" for p in parts))
    final = HERE / "lp-letter.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", "-movflags", "+faststart", str(final)], check=True, cwd=HERE)
    for p in parts + [lst]:
        p.unlink()
    print(f"wrote {final} ({sum(d for _, d in SCENES):.0f} s)")


if __name__ == "__main__":
    main()
