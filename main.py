#!/usr/bin/env python3
"""One Image: The Fridge at 3 A.M. — the leftovers tribunal.

A bite is missing from the cake. At 3:00 the milk stands guard, the eggs
sit as jury, and the cake pleads "wasn't me!" to a bench of leftovers.

Usage:
  python3 main.py           copy mode (default): validate the committed
                            entry.png beside this file and copy it
                            byte-identical to $MAKEFUN_OUTPUT_DIR (or
                            beside this file when unset). Stdlib only;
                            this is how the grader runs it.
  python3 main.py --render  regenerate entry.png with PIL (deterministic).
"""

import hashlib
import os
import struct
import sys

W = H = 1024

NAVY = (13, 22, 43)
INK = (24, 38, 66)
FRIDGE_TOP = (214, 240, 248)
FRIDGE_BOT = (168, 214, 233)
SHELF = (110, 164, 190)
GLOW = (255, 243, 176)
PINK = (250, 158, 180)
PINK_D = (214, 92, 128)
CREAM = (255, 248, 231)
BROWN = (122, 72, 40)


def _font(size, bold=True):
    from PIL import ImageFont
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for base in ("/usr/share/fonts/truetype/dejavu/", ""):
        try:
            return ImageFont.truetype(base + name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def _eyes(d, cx, cy, gap=26, r=9, look=0, angry=False, worried=False):
    for s in (-1, 1):
        ex = cx + s * gap
        d.ellipse([ex - r - 5, cy - r - 7, ex + r + 5, cy + r + 7],
                  fill=(255, 255, 255), outline=INK, width=3)
        d.ellipse([ex + look - r + 3, cy - r + 3, ex + look + r - 3,
                   cy + r - 3], fill=INK)
        if angry:
            d.line([ex - 16, cy - 22 - (0 if s < 0 else 10),
                    ex + 16, cy - 22 - (10 if s < 0 else 0)],
                   fill=INK, width=6)
        if worried:
            d.line([ex - 16, cy - 20 - (10 if s < 0 else 0),
                    ex + 16, cy - 20 - (0 if s < 0 else 10)],
                   fill=INK, width=6)


def _shadow(d, box):
    d.ellipse(box, fill=(140, 190, 212))


def render():
    from PIL import Image, ImageDraw, ImageFilter

    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img, "RGBA")

    # fridge interior with vertical gradient
    for y in range(36, 988):
        t = (y - 36) / 952
        c = tuple(int(FRIDGE_TOP[i] + (FRIDGE_BOT[i] - FRIDGE_TOP[i]) * t)
                  for i in range(3))
        d.line([(56, y), (968, y)], fill=c)
    d.rounded_rectangle([40, 24, 984, 1000], 42, outline=(240, 250, 255),
                        width=14)
    # door bins hint on the sides
    for x in (66, 928):
        d.rounded_rectangle([x, 300, x + 30, 560], 12,
                            fill=(190, 225, 240), outline=SHELF, width=3)

    # top light + glow + spotlight cone onto the cake
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([372, 30, 652, 210], fill=(255, 240, 160, 190))
    gd.polygon([(470, 120), (554, 120), (720, 660), (330, 660)],
               fill=(255, 246, 190, 70))
    img.paste(Image.alpha_composite(img.convert("RGBA"),
                                    glow.filter(ImageFilter.GaussianBlur(28))
                                    ).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")
    d.rounded_rectangle([442, 62, 582, 104], 20, fill=GLOW, outline=INK,
                        width=4)

    # clock
    d.text((512, 196), "3:00", font=_font(96), fill=INK, anchor="mm")
    d.text((512, 258), "A . M .", font=_font(30), fill=(70, 110, 140),
           anchor="mm")

    # shelves
    for sy in (668, 952):
        d.rounded_rectangle([84, sy, 940, sy + 16], 8, fill=SHELF)
        d.line([(84, sy + 3), (940, sy + 3)], fill=(225, 245, 252), width=3)

    # ---- milk guard (left) ----
    _shadow(d, [128, 640, 300, 676])
    d.polygon([(150, 470), (278, 470), (258, 420), (170, 420)],
              fill=(235, 244, 252), outline=INK, width=5)
    d.rounded_rectangle([146, 466, 282, 662], 14, fill=(255, 255, 255),
                        outline=INK, width=5)
    d.rectangle([146, 560, 282, 662], fill=(66, 120, 190))
    d.text((214, 592), "MILK", font=_font(40), fill=(255, 255, 255),
           anchor="mm")
    # guard cap + badge + sunglasses
    d.polygon([(158, 424), (270, 424), (246, 386), (182, 386)],
              fill=(30, 52, 96), outline=INK, width=4)
    d.ellipse([196, 392, 232, 420], fill=(250, 204, 72), outline=INK,
              width=3)
    d.rounded_rectangle([168, 492, 212, 524], 10, fill=INK)
    d.rounded_rectangle([218, 492, 262, 524], 10, fill=INK)
    d.line([(212, 504), (218, 504)], fill=INK, width=6)
    d.line([(196, 544), (232, 544)], fill=INK, width=6)  # flat mouth
    # crossed arms
    d.line([(152, 622), (276, 656)], fill=INK, width=11)
    d.line([(276, 622), (152, 656)], fill=INK, width=11)

    # ---- the accused cake (centre) ----
    _shadow(d, [330, 636, 700, 680])
    # plate
    d.ellipse([322, 626, 706, 676], fill=(245, 250, 252), outline=INK,
              width=4)
    # body
    d.rounded_rectangle([362, 452, 666, 648], 26, fill=PINK, outline=INK,
                        width=6)
    d.rectangle([362, 560, 666, 588], fill=CREAM)
    d.rectangle([362, 588, 666, 648], fill=(244, 128, 160))
    # frosting drips on top
    for i, x in enumerate(range(376, 650, 42)):
        depth = 34 + (18 if i % 2 else 0)
        d.ellipse([x, 438, x + 44, 438 + depth + 26], fill=(255, 255, 255),
                  outline=INK, width=4)
    d.rounded_rectangle([362, 430, 666, 478], 22, fill=(255, 255, 255),
                        outline=INK, width=5)
    # THE BITE — scalloped chunk missing, top right
    # bite clipped to the cake silhouette so no pale halo spills out
    bite = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(bite)
    for bx, by, br in [(664, 438, 34), (676, 478, 30), (652, 512, 24)]:
        bd.ellipse([bx - br, by - br, bx + br, by + br],
                   fill=(202, 233, 244, 255))
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).rounded_rectangle([362, 430, 666, 648], 26,
                                           fill=255)
    img.paste(bite, (0, 0), Image.composite(bite.split()[3],
                                            Image.new("L", (W, H), 0), mask))
    d = ImageDraw.Draw(img, "RGBA")
    d.arc([632, 406, 696, 470], 100, 260, fill=INK, width=5)
    # bite edge crumbs
    for cx, cy in [(612, 470), (626, 512), (600, 440)]:
        d.ellipse([cx, cy, cx + 12, cy + 12], fill=(255, 226, 170),
                  outline=BROWN, width=2)
    # cherry, trembling
    d.line([(452, 430), (478, 392)], fill=(90, 60, 30), width=6)
    d.ellipse([420, 404, 472, 452], fill=(216, 40, 72), outline=INK,
              width=4)
    d.ellipse([432, 412, 448, 428], fill=(255, 170, 185))
    # worried face
    _eyes(d, 492, 528, gap=34, r=10, look=8, worried=True)
    d.arc([466, 548, 522, 592], 200, 340, fill=INK, width=6)  # wobble mouth
    d.ellipse([410, 540, 448, 566], fill=(250, 120, 150, 160))
    d.ellipse([540, 540, 578, 566], fill=(250, 120, 150, 160))
    # sweat drops
    for sx, sy in [(392, 470), (600, 556), (368, 540)]:
        d.polygon([(sx, sy - 20), (sx - 11, sy + 8), (sx + 11, sy + 8)],
                  fill=(120, 200, 245), outline=INK, width=3)
        d.ellipse([sx - 11, sy - 2, sx + 11, sy + 16],
                  fill=(120, 200, 245), outline=INK, width=3)
    # arms up, surrendering
    d.line([(366, 580), (306, 512)], fill=INK, width=13)
    d.line([(662, 596), (724, 540)], fill=INK, width=13)
    for hx, hy in [(306, 512), (724, 540)]:
        d.ellipse([hx - 15, hy - 15, hx + 15, hy + 15], fill=CREAM,
                  outline=INK, width=4)
    # speech bubble
    d.polygon([(560, 356), (612, 420), (640, 352)], fill=(255, 255, 255),
              outline=INK, width=4)
    d.rounded_rectangle([438, 282, 792, 368], 34, fill=(255, 255, 255),
                        outline=INK, width=5)
    d.text((615, 326), "wasn't me!", font=_font(54), fill=INK, anchor="mm")
    # guilty evidence: frosting-smeared fork + crumb trail
    d.line([(700, 652), (772, 596)], fill=(150, 165, 180), width=9)
    for i in range(4):
        d.line([(772 + i * 9, 596 - i * 3), (790 + i * 9, 566 - i * 3)],
               fill=(150, 165, 180), width=6)
    d.ellipse([748, 586, 796, 620], fill=PINK, outline=PINK_D, width=3)
    for cx, cy, r in [(716, 660, 7), (752, 668, 5), (688, 654, 5)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 226, 170),
                  outline=BROWN, width=2)

    # ---- egg jury (right) ----
    _shadow(d, [742, 640, 938, 676])
    d.rounded_rectangle([748, 596, 932, 662], 12, fill=(196, 160, 110),
                        outline=INK, width=5)
    for i, ex in enumerate((788, 848, 908)):
        d.ellipse([ex - 34, 486, ex + 34, 612], fill=CREAM, outline=INK,
                  width=5)
        _eyes(d, ex, 548, gap=15, r=6, look=-4, angry=True)
        d.line([(ex - 12, 578), (ex + 12, 578)], fill=INK, width=5)
    # judge egg's gavel
    d.line([(908, 612), (956, 560)], fill=BROWN, width=11)
    d.rounded_rectangle([930, 522, 986, 562], 10, fill=(160, 104, 58),
                        outline=INK, width=4)

    # ---- leftovers bench (bottom shelf) ----
    bench_y = 952
    # pizza slice
    _shadow(d, [110, 928, 290, 960])
    d.polygon([(122, 790), (282, 790), (202, 940)], fill=(250, 196, 92),
              outline=INK, width=5)
    d.rounded_rectangle([112, 766, 292, 806], 18, fill=(222, 158, 84),
                        outline=INK, width=5)
    for px, py in [(168, 838), (232, 830), (202, 884)]:
        d.ellipse([px - 20, py - 20, px + 20, py + 20], fill=(204, 64, 56),
                  outline=INK, width=3)
    _eyes(d, 202, 846, gap=22, r=7, look=5, angry=True)
    # noodle bowl
    _shadow(d, [316, 928, 512, 960])
    d.polygon([(322, 812), (506, 812), (472, 936), (356, 936)],
              fill=(70, 130, 200), outline=INK, width=5)
    d.ellipse([322, 786, 506, 842], fill=(255, 224, 150), outline=INK,
              width=5)
    for i in range(5):
        x = 348 + i * 34
        d.arc([x, 792, x + 40, 830], 180, 360, fill=(232, 178, 84), width=6)
    d.line([(470, 800), (540, 724)], fill=BROWN, width=8)
    d.line([(492, 806), (562, 734)], fill=BROWN, width=8)
    _eyes(d, 414, 880, gap=24, r=7, look=5, angry=True)
    d.arc([392, 902, 438, 934], 200, 340, fill=(255, 255, 255), width=5)
    # cheese wedge
    _shadow(d, [540, 928, 716, 960])
    d.polygon([(552, 946), (704, 946), (704, 806)], fill=(252, 206, 76),
              outline=INK, width=5)
    for px, py, r in [(664, 880, 20), (612, 916, 14), (686, 836, 12)]:
        d.ellipse([px - r, py - r, px + r, py + r], fill=(238, 178, 52),
                  outline=INK, width=3)
    _eyes(d, 648, 884, gap=20, r=7, look=-5, angry=True)
    # pickle jar
    _shadow(d, [742, 928, 922, 960])
    d.rounded_rectangle([756, 782, 908, 946], 20, fill=(196, 232, 196, 200),
                        outline=INK, width=5)
    d.rounded_rectangle([748, 752, 916, 792], 12, fill=(90, 150, 84),
                        outline=INK, width=5)
    for px in (792, 838, 876):
        d.rounded_rectangle([px - 20, 818, px + 20, 928], 20,
                            fill=(96, 168, 84), outline=INK, width=4)
        for py in (848, 884):
            d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=(140, 204, 120))
    _eyes(d, 832, 862, gap=22, r=7, look=-5, angry=True)
    d.line([(818, 894), (848, 894)], fill=INK, width=5)

    # cold mist at the bottom
    mist = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    md = ImageDraw.Draw(mist)
    for mx, my, mr in [(180, 972, 130), (470, 986, 160), (760, 972, 140)]:
        md.ellipse([mx - mr, my - 34, mx + mr, my + 34],
                   fill=(255, 255, 255, 90))
    img = Image.alpha_composite(
        img.convert("RGBA"), mist.filter(ImageFilter.GaussianBlur(18))
    ).convert("RGB")

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    print(f"wrote {out} ({os.path.getsize(out)} bytes)")


def copy_to_output():
    """Validate the committed entry.png and copy it to the output dir."""
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    try:
        with open(src, "rb") as fh:
            data = fh.read()
    except OSError as exc:
        print(f"entry: error: cannot read committed entry.png: {exc}",
              file=sys.stderr)
        return 1
    if len(data) < 12 or data[:8] != b"\x89PNG\r\n\x1a\n":
        print("entry: error: entry.png has no PNG signature", file=sys.stderr)
        return 1
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (W, H):
        print(f"entry: error: entry.png is {width}x{height}, "
              f"expected {W}x{H}", file=sys.stderr)
        return 1
    if len(data) > 1048576:
        print(f"entry: error: entry.png is {len(data)} bytes, over 1 MiB",
              file=sys.stderr)
        return 1
    src_hash = hashlib.sha256(data).hexdigest()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or here
    dst = os.path.join(out_dir, "entry.png")
    if os.path.abspath(dst) != os.path.abspath(src):
        os.makedirs(out_dir, exist_ok=True)
        with open(dst, "wb") as fh:
            fh.write(data)
    with open(dst, "rb") as fh:
        copied = fh.read()
    if hashlib.sha256(copied).hexdigest() != src_hash:
        print("entry: error: copied entry.png sha256 differs",
              file=sys.stderr)
        return 1
    print(f"ok: entry.png {width}x{height} {len(data)} bytes "
          f"sha256={src_hash}")
    return 0


def main(argv):
    if "--render" in argv:
        render()
        return 0
    return copy_to_output()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
