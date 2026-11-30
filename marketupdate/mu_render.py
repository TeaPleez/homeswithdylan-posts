"""Market update renderer: reuses Dylan's own Canva slides and swaps only the changing text.

Usage: python3 mu_render.py data.json outdir
data.json = {"month_long": "NOVEMBER", "month_short": "NOV/26",
             "types": {"det":   {"sold": "303", "sold_chg": -13, "price": "$1,146,100", "price_chg": -0.2,
                                  "new": "446", "new_chg": -10, "dom": "49", "dom_chg": -3},
                       "town":  {...}, "condo": {...}}}
Change values are year-over-year % (as on VREB's release); positive = up arrow, negative = down arrow.
Templates live in tpl/: cover.png (1080x1350), det.png / town.png / condo.png (2160x2700).
Output: lossless PNGs at the template's own resolution (cover 1080x1350, stat slides 2160x2700).
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FD = "/usr/share/fonts/opentype/inter/"
BG = (10, 14, 36)
SUB = (143, 160, 208)
ARROW = (91, 123, 214)
WHITE = (255, 255, 255)

# All measured from Dylan's October slides (2160x2700). x = left edge of ink, base = text baseline.
SUBTITLE = dict(x=1127, base=1715, clear=(1110, 1662, 2140, 1735))
STATS = {
    "sold":  dict(x=219,  base=1931, clear=(150, 1815, 1085, 1962)),
    "price": dict(x=1131, base=1931, clear=(1100, 1815, 2150, 1962)),
    "new":   dict(x=219,  base=2306, clear=(150, 2190, 1085, 2337)),
    "dom":   dict(x=1131, base=2306, clear=(1100, 2190, 2150, 2337)),
}
COVER = dict(x=108, base=1028, clear=(95, 994, 745, 1040), color=(168, 173, 212))

# Labels (only redrawn on the whole-market slide, which is built from the detached template)
TYPE_LABEL = dict(x=1127, base=1496, clear=(1110, 1462, 2140, 1506))
LABELS = {
    "sold":  dict(x=215,  base=2021, clear=(150, 1978, 1085, 2032)),
    "price": dict(x=1128, base=2021, clear=(1100, 1978, 2150, 2032)),
    "new":   dict(x=215,  base=2396, clear=(150, 2353, 1085, 2407)),
    "dom":   dict(x=1128, base=2396, clear=(1100, 2353, 2150, 2407)),
}
LABF = ImageFont.truetype(FD + "Inter-Regular.otf", 49)
TYPEF = ImageFont.truetype(FD + "Inter-Regular.otf", 37)

NUM = ImageFont.truetype(FD + "Inter-Light.otf", 115)
PCT = ImageFont.truetype(FD + "Inter-Regular.otf", 44)
SUBF = ImageFont.truetype(FD + "Inter-Regular.otf", 48)
COVF = ImageFont.truetype(FD + "Inter-Regular.otf", 32)


def _draw(d, x, base, text, font, fill, tracking):
    if tracking == 0:
        d.text((x, base), text, font=font, fill=fill, anchor="ls")
        return
    for ch in text:
        d.text((x, base), ch, font=font, fill=fill, anchor="ls")
        x += font.getlength(ch) + tracking


def _ink(text, font, tracking):
    """Actual ink extent (left, right) relative to the draw origin, measured by rendering."""
    m = Image.new("L", (4000, 400), 0)
    _draw(ImageDraw.Draw(m), 200, 300, text, font, 255, tracking)
    bb = m.point(lambda v: 255 if v > 110 else 0).getbbox()
    return bb[0] - 200, bb[2] - 200


def text_at(d, x, base, text, font, fill, tracking=0.0):
    """Draw text so its ink starts at x and sits on baseline `base`. Returns ink right edge."""
    left, right = _ink(text, font, tracking)
    _draw(d, x - left, base, text, font, fill, tracking)
    return x - left + right


def arrow(d, x, base, up, w=36, h=32):
    if up:
        d.polygon([(x, base), (x + w, base), (x + w / 2, base - h)], fill=ARROW)
    else:
        d.polygon([(x, base - h), (x + w, base - h), (x + w / 2, base)], fill=ARROW)
    return x + w


def stat(d, box, value, chg):
    d.rectangle(box["clear"], fill=BG)
    end = text_at(d, box["x"], box["base"], value, NUM, WHITE)
    if chg is None:
        return
    if chg == 0:
        text_at(d, end + 34, box["base"], "0%", PCT, SUB)
        return
    a_end = arrow(d, end + 34, box["base"], chg > 0)
    text_at(d, a_end + 16, box["base"], f"{abs(chg):g}%", PCT, SUB)


def export_jpgs(pngs, outdir):
    """JPEG copies for Business Suite (the GitHub relay serves image/jpeg). Native size, high quality."""
    out = []
    for p in pngs:
        j = os.path.join(outdir, os.path.basename(p).replace(".png", ".jpg"))
        Image.open(p).convert("RGB").save(j, quality=95, subsampling=0)
        out.append(j)
    return out


def render(data, outdir):
    os.makedirs(outdir, exist_ok=True)
    out = []
    cov = Image.open(os.path.join(HERE, "tpl", "cover.png")).convert("RGB")
    d = ImageDraw.Draw(cov)
    d.rectangle(COVER["clear"], fill=BG)
    text_at(d, COVER["x"], COVER["base"], f"{data['month_long']} MARKET UPDATE", COVF, COVER["color"], 5.05)
    p = os.path.join(outdir, "slide-01.png"); cov.save(p, optimize=True); out.append(p)

    # Slide 2: whole market, built from the detached template with new labels.
    # data["all"] = {"sold": "573", "sold_chg": -7.1, "volume": "$558.5M", "volume_chg": -16,
    #                "new": "1,138", "new_chg": 1, "active": "3,594", "active_chg": 5}
    slides = []
    if "all" in data:
        a = data["all"]
        slides.append(("det", {"sold": a["sold"], "sold_chg": a.get("sold_chg"),
                               "price": a["volume"], "price_chg": a.get("volume_chg"),
                               "new": a["new"], "new_chg": a.get("new_chg"),
                               "dom": a["active"], "dom_chg": a.get("active_chg")},
                       {"type": "ALL PROPERTY TYPES", "sold": "TOTAL SALES", "price": "SALES VOLUME",
                        "new": "NEW LISTINGS", "dom": "ACTIVE LISTINGS"}))
    for key in ("det", "town", "condo"):
        slides.append((key, data["types"][key], None))

    for i, (key, t, labels) in enumerate(slides, start=2):
        im = Image.open(os.path.join(HERE, "tpl", key + ".png")).convert("RGB")
        d = ImageDraw.Draw(im)
        d.rectangle(SUBTITLE["clear"], fill=BG)
        text_at(d, SUBTITLE["x"], SUBTITLE["base"], f"{data['month_short']} MARKET UPDATE", SUBF, SUB, 6.58)
        if labels:
            d.rectangle(TYPE_LABEL["clear"], fill=BG)
            text_at(d, TYPE_LABEL["x"], TYPE_LABEL["base"], labels["type"], TYPEF, SUB, 7.38)
            for k, box in LABELS.items():
                d.rectangle(box["clear"], fill=BG)
                text_at(d, box["x"], box["base"], labels[k], LABF, SUB, 3.75)
        for k in ("sold", "price", "new", "dom"):
            stat(d, STATS[k], t[k], t.get(k + "_chg"))
        p = os.path.join(outdir, f"slide-{i:02d}.png"); im.save(p, optimize=True); out.append(p)
    return out


if __name__ == "__main__":
    pngs = render(json.load(open(sys.argv[1])), sys.argv[2])
    print("\n".join(pngs + export_jpgs(pngs, sys.argv[2])))
