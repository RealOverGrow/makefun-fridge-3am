#!/usr/bin/env python3
"""One Image: The Fridge at 3 A.M. — make.fun entry.

Draws, with PIL only, one 1024x1024 PNG of the inside of a fridge at 3 a.m.:
the leftovers hold a secret meeting on the middle shelf, the milk carton
stands guard at the door with a flashlight, and the cake on the top shelf —
with a big bite already taken out of it — pretends nothing happened.

The program writes exactly one file, /output/entry.png, and asserts the
house gate before it exits: a whole PNG, at most 1024x1024 pixels and at
most 1 MiB. No network, no files read, no text pasted in — every pixel is
drawn by the code below.
"""

import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1024, 1024
OUT = "/output/entry.png"
MAX_BYTES = 1_048_576


def v_gradient(size, top, bottom):
    """Vertical linear gradient as an RGB image."""
    w, h = size
    base = Image.new("RGB", (1, h))
    px = base.load()
    for y in range(h):
        t = y / max(h - 1, 1)
        px[0, y] = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
    return base.resize((w, h))


def soft_glow(canvas, cx, cy, radius, color, strength=120):
    """Paint a soft radial glow on *canvas* (an RGBA layer)."""
    glow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    steps = 24
    for i in range(steps, 0, -1):
        r = radius * i / steps
        a = int(strength * (1 - i / steps) ** 2)
        gd.ellipse([cx - r, cy - r, cx + r, cy + r],
                   fill=color + (a,))
    canvas.alpha_composite(glow)


def eye(draw, cx, cy, r, look=(0, 0), color=(20, 20, 28)):
    """A cartoon eye: white ball, dark pupil looking *look* (dx, dy)."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255),
                 outline=(30, 30, 40), width=2)
    px, py = cx + look[0] * r * 0.45, cy + look[1] * r * 0.45
    draw.ellipse([px - r * 0.45, py - r * 0.45, px + r * 0.45, py + r * 0.45],
                 fill=color)
    draw.ellipse([px - r * 0.18, py - r * 0.22, px + r * 0.10, py + r * 0.06],
                 fill=(255, 255, 255))


def font(size, bold=True):
    """DejaVu if present, else PIL's built-in bitmap font."""
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for path in ("/usr/share/fonts/truetype/dejavu/" + name,
                 "/usr/share/fonts/" + name):
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except OSError:
                pass
    return ImageFont.load_default()


def draw_fridge(draw, img):
    """Back wall, side walls, shelves, bulb glow and the 3:00 clock."""
    # Side walls (darker) frame the back wall.
    draw.rectangle([0, 0, 70, H], fill=(8, 14, 26))
    draw.rectangle([W - 70, 0, W, H], fill=(8, 14, 26))
    draw.rectangle([70, 0, 86, H], fill=(22, 36, 58))
    draw.rectangle([W - 86, 0, W - 70, H], fill=(22, 36, 58))
    # Shelf shadows + shelf slabs (three of them).
    for y in (330, 600, 850):
        draw.rectangle([86, y + 8, W - 86, y + 26], fill=(10, 18, 32))
        draw.rectangle([86, y, W - 86, y + 14], fill=(74, 96, 128))
        draw.rectangle([86, y, W - 86, y + 4], fill=(150, 178, 205))
    # Fridge bulb: warm glow from the top centre, cone of light.
    soft_glow(img, 512, 60, 420, (255, 214, 130), strength=90)
    draw.polygon([(455, 30), (569, 30), (700, 600), (324, 600)],
                 fill=(255, 220, 140, 12))
    draw.rounded_rectangle([470, 18, 554, 46], radius=12,
                           fill=(255, 236, 180), outline=(255, 250, 210), width=3)
    # Wall clock, top-left on the back wall: hands frozen at 3:00.
    cx, cy, r = 205, 150, 62
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(232, 238, 244),
                 outline=(40, 52, 72), width=5)
    for k in range(12):
        import math
        a = math.radians(k * 30)
        x1 = cx + (r - 8) * math.sin(a)
        y1 = cy - (r - 8) * math.cos(a)
        x2 = cx + (r - 18) * math.sin(a)
        y2 = cy - (r - 18) * math.cos(a)
        draw.line([x1, y1, x2, y2], fill=(40, 52, 72), width=3 if k % 3 == 0 else 2)
    # Hour hand points at 3, minute hand at 12: it is 3:00 a.m.
    draw.line([cx, cy, cx + 30, cy], fill=(20, 28, 44), width=6)
    draw.line([cx, cy, cx, cy - 42], fill=(20, 28, 44), width=5)
    draw.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(200, 60, 60))
    f = font(26)
    draw.text((cx, cy + 26), "3:00", font=f, fill=(30, 40, 60), anchor="mm")


def draw_cake(draw):
    """Top shelf: the cake with a bite taken out, eyes glancing sideways.

    The bite is the joke: a whole slice is gone, yet the cake is doing its
    best innocent face. A few crumbs on the plate give it away.
    """
    # Plate.
    draw.ellipse([640, 288, 900, 330], fill=(210, 220, 232),
                 outline=(140, 155, 175), width=3)
    # Cake body: pink sponge with white frosting dripping over the rim.
    draw.rounded_rectangle([668, 200, 872, 296], radius=26,
                           fill=(247, 168, 196), outline=(190, 90, 120), width=4)
    draw.rounded_rectangle([668, 200, 872, 232], radius=20,
                           fill=(255, 248, 240), outline=(220, 200, 185), width=3)
    for x in (700, 742, 786, 828):
        draw.rounded_rectangle([x, 222, x + 16, 252], radius=8,
                               fill=(255, 248, 240))
    # The missing bite: a dark wedge scooped out of the right side.
    draw.pieslice([800, 196, 896, 300], start=300, end=60,
                  fill=(22, 32, 50))
    draw.arc([800, 196, 896, 300], start=300, end=60,
             fill=(190, 90, 120), width=4)
    # Candle, unlit — nobody is celebrating at 3 a.m.
    draw.rectangle([756, 168, 768, 202], fill=(255, 255, 255),
                   outline=(180, 60, 90), width=2)
    # Guilty eyes, both glancing right, toward the bite.
    eye(draw, 716, 252, 13, look=(1, 0))
    eye(draw, 756, 252, 13, look=(1, 0))
    # Crumbs trailing from the bite onto the plate.
    for (x, y, r) in ((880, 300, 5), (892, 312, 4), (868, 314, 3), (900, 296, 3)):
        draw.ellipse([x - r, y - r, x + r, y + r], fill=(247, 168, 196))


def tub(draw, x, y, w, h, body, lid, look=(0, 0), lid_label=None):
    """One leftover container: round tub, coloured lid, two eyes."""
    draw.rounded_rectangle([x, y, x + w, y + h], radius=16,
                           fill=body, outline=(25, 30, 45), width=3)
    draw.rounded_rectangle([x - 6, y - 14, x + w + 6, y + 12], radius=12,
                           fill=lid, outline=(25, 30, 45), width=3)
    draw.line([x + 8, y + h - 16, x + w - 8, y + h - 16],
              fill=(255, 255, 255, 60), width=3)
    eye(draw, x + w * 0.36, y + h * 0.48, 11, look=look)
    eye(draw, x + w * 0.64, y + h * 0.48, 11, look=look)
    if lid_label:
        f = font(20)
        draw.text((x + w / 2, y - 2), lid_label, font=f,
                  fill=(255, 255, 255), anchor="mm",
                  stroke_width=2, stroke_fill=(25, 30, 45))


def draw_meeting(draw):
    """Middle shelf: four leftover tubs in a circle, listening to the one
    standing on a butter box, waving a tiny agenda sheet. The meeting is
    the heart of the joke — the food has business at 3 a.m."""
    # The chair: a butter box the chair-tub stands on.
    draw.rounded_rectangle([452, 540, 572, 600], radius=8,
                           fill=(255, 214, 90), outline=(25, 30, 45), width=3)
    f = font(20)
    draw.text((512, 570), "BUTTER", font=f, fill=(120, 70, 10), anchor="mm")
    # Chair-tub, raised above the rest, holding the agenda.
    tub(draw, 462, 470, 100, 72, (235, 120, 110), (200, 70, 60), look=(0, 1))
    # Tiny agenda sheet in its hand: three lines, one circled.
    draw.polygon([(566, 486), (600, 478), (606, 522), (572, 530)],
                 fill=(255, 255, 240), outline=(25, 30, 45))
    for yy in (490, 499, 508):
        draw.line([572, yy, 596, yy - 2], fill=(60, 60, 80), width=2)
    draw.ellipse([574, 494, 590, 510], outline=(200, 60, 60), width=2)
    # The circle of listeners, all facing the chair.
    tub(draw, 300, 528, 100, 72, (120, 190, 140), (40, 140, 90), look=(1, 0))
    tub(draw, 200, 500, 96, 70, (140, 170, 230), (50, 90, 180), look=(1, 0))
    tub(draw, 624, 528, 100, 72, (240, 180, 90), (200, 130, 30), look=(-1, 0))
    tub(draw, 724, 500, 96, 70, (200, 140, 200), (150, 70, 150), look=(-1, 0))
    # Little arms reaching toward the speaker.
    draw.line([400, 560, 448, 548], fill=(25, 30, 45), width=4)
    draw.line([624, 560, 576, 548], fill=(25, 30, 45), width=4)


def draw_milk_guard(draw, img):
    """Bottom shelf, right: the milk carton on guard duty, flashlight in
    hand, beam sweeping the meeting. Its cap sits like a helmet."""
    # Flashlight beam first (under the carton), sweeping left.
    beam = Image.new("RGBA", img.size, (0, 0, 0, 0))
    bd = ImageDraw.Draw(beam)
    bd.polygon([(838, 700), (640, 560), (640, 760)],
               fill=(255, 240, 170, 70))
    img.alpha_composite(beam)
    # Carton body.
    draw.polygon([(820, 620), (900, 620), (900, 848), (820, 848)],
                 fill=(245, 248, 252), outline=(25, 30, 45))
    draw.polygon([(820, 620), (900, 620), (884, 588), (836, 588)],
                 fill=(220, 228, 238), outline=(25, 30, 45))
    draw.rectangle([848, 566, 872, 590], fill=(70, 130, 220),
                   outline=(25, 30, 45), width=2)
    # Milk label: a cow spot and the word MILK, big and plain.
    draw.ellipse([838, 660, 882, 700], fill=(25, 30, 45))
    draw.ellipse([848, 706, 868, 722], fill=(25, 30, 45))
    f = font(26)
    draw.text((860, 742), "MILK", font=f, fill=(40, 90, 170), anchor="mm")
    # Determined guard eyes, staring down the beam.
    eye(draw, 840, 640, 10, look=(-1, 0))
    eye(draw, 876, 640, 10, look=(-1, 0))
    # Flashlight in its hand, pointed at the meeting.
    draw.rounded_rectangle([800, 692, 836, 712], radius=8,
                           fill=(60, 60, 70), outline=(25, 30, 45), width=2)
    draw.ellipse([796, 694, 808, 710], fill=(255, 244, 180),
                 outline=(25, 30, 45), width=2)
    draw.line([824, 712, 806, 700], fill=(25, 30, 45), width=4)


def draw_side_beats(draw):
    """Bottom shelf, left: the pickles' poker game, and a carrot asleep
    on the fridge floor with a blanket of lettuce."""
    # Pickle jar with two pickles peeking out, cards on the shelf.
    draw.rounded_rectangle([150, 690, 250, 830], radius=18,
                           fill=(168, 196, 150, 220), outline=(25, 30, 45), width=3)
    draw.rounded_rectangle([150, 690, 250, 716], radius=10,
                           fill=(120, 140, 160), outline=(25, 30, 45), width=3)
    # Pickle bumps visible through the glass.
    draw.ellipse([160, 740, 196, 790], fill=(110, 170, 60),
                 outline=(25, 30, 45), width=2)
    draw.ellipse([204, 750, 240, 800], fill=(90, 150, 50),
                 outline=(25, 30, 45), width=2)
    draw.rounded_rectangle([178, 640, 206, 700], radius=12,
                           fill=(110, 170, 60), outline=(25, 30, 45), width=3)
    draw.rounded_rectangle([206, 648, 232, 700], radius=12,
                           fill=(90, 150, 50), outline=(25, 30, 45), width=3)
    eye(draw, 192, 668, 8, look=(1, 1))
    eye(draw, 219, 672, 8, look=(-1, 1))
    # Two playing cards face-down on the shelf beside the jar.
    draw.rounded_rectangle([268, 800, 300, 838], radius=5,
                           fill=(255, 255, 255), outline=(200, 60, 60), width=2)
    draw.rounded_rectangle([286, 792, 318, 830], radius=5,
                           fill=(255, 255, 255), outline=(200, 60, 60), width=2)
    # Sleeping carrot on the floor, tucked under a lettuce leaf.
    draw.polygon([(400, 918), (570, 940), (400, 962)],
                 fill=(240, 130, 40), outline=(25, 30, 45))
    draw.line([420, 928, 550, 940], fill=(200, 90, 20), width=3)
    draw.line([420, 952, 550, 940], fill=(200, 90, 20), width=3)
    draw.polygon([(570, 940), (612, 926), (612, 954), (570, 940)],
                 fill=(80, 160, 60), outline=(25, 30, 45))
    draw.ellipse([470, 918, 540, 946], fill=(120, 200, 90),
                 outline=(25, 30, 45), width=2)
    f = font(30)
    draw.text((600, 908), "z", font=f, fill=(180, 200, 230), anchor="mm")
    draw.text((626, 890), "z", font=font(24), fill=(160, 185, 220), anchor="mm")


def main():
    img = v_gradient((W, H), (16, 30, 54), (34, 56, 86)).convert("RGBA")
    draw = ImageDraw.Draw(img, "RGBA")
    draw_fridge(draw, img)
    draw_cake(draw)
    draw_meeting(draw)
    draw_milk_guard(draw, img)
    draw_side_beats(draw)
    # Vignette: darken the corners so the lit middle shelf is the focus.
    vignette = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    vd = ImageDraw.Draw(vignette)
    vd.rectangle([0, 0, W, H], outline=(4, 8, 16), width=90)
    vignette = vignette.filter(ImageFilter.GaussianBlur(60))
    img.alpha_composite(vignette)
    # Final warm kiss of bulb light over the meeting.
    soft_glow(img, 512, 330, 300, (255, 214, 130), strength=36)

    img = img.convert("RGB")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, format="PNG", optimize=True)

    # House gate, asserted in the entry itself (Lesson 1: read the gate,
    # assert it, report the exact numbers): whole PNG, <=1024x1024,
    # <=1 MiB. A failed gate here means the entry is never judged.
    assert img.size[0] <= 1024 and img.size[1] <= 1024, img.size
    nbytes = os.path.getsize(OUT)
    assert nbytes <= MAX_BYTES, nbytes
    print(f"wrote {OUT}: {img.size[0]}x{img.size[1]} PNG, {nbytes} bytes")


if __name__ == "__main__":
    main()
