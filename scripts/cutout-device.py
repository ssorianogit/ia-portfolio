#!/usr/bin/env python3
"""Cut an orange device out of its photo and centre it on a transparent 2:1 canvas.

usage: [CUTOUT_W=800 CUTOUT_H=400 CUTOUT_DEVICE_H=344] cutout-device.py OUT_DIR SRC:name [SRC:name ...]

The case is found by colour (hue 25-50 degrees, saturated), its convex hull becomes the
silhouette (so the screen area is kept), and each frame is scaled to the same height so the
case stays put while the screen changes. Needs ImageMagick (`magick`).
"""
import subprocess, sys, tempfile, os

CANVAS_W, CANVAS_H, DEVICE_H = (int(os.environ.get(k, d)) for k, d in
                                (("CUTOUT_W", 800), ("CUTOUT_H", 400), ("CUTOUT_DEVICE_H", 344)))
WORK_W, WORK_H = 756, 1008  # detection size; the cut is made at 2x


def magick(*args, capture=False):
    r = subprocess.run(["magick", *args], check=True, capture_output=capture)
    return r.stdout if capture else None


def hull(points):
    pts = sorted(set(points))
    def half(seq):
        h = []
        for p in seq:
            while len(h) >= 2 and (h[-1][0]-h[-2][0])*(p[1]-h[-2][1]) - (h[-1][1]-h[-2][1])*(p[0]-h[-2][0]) <= 0:
                h.pop()
            h.append(p)
        return h
    lower, upper = half(pts), half(reversed(pts))
    return lower[:-1] + upper[:-1]


def silhouette(src, tmp):
    mask = os.path.join(tmp, "mask.pgm")
    magick(src, "-auto-orient", "-resize", f"{WORK_W}x{WORK_H}", "-colorspace", "HSL",
           "-fx", "(r>0.07&&r<0.14&&g>0.55&&b>0.3&&b<0.8)?1:0", "-colorspace", "Gray",
           "-morphology", "Open", "Disk:5", "-compress", "none", "-depth", "8", mask)
    tok = open(mask).read().split()
    w, h = int(tok[1]), int(tok[2])
    px = tok[4:]
    pts = []
    for y in range(h):
        row = px[y*w:(y+1)*w]
        xs = [x for x, v in enumerate(row) if int(v) > 127]
        if xs:
            pts += [(xs[0], y), (xs[-1], y)]
    return hull(pts)


def cut(src, dst, tmp):
    poly = " ".join(f"{x*2},{y*2}" for x, y in silhouette(src, tmp))
    sil = os.path.join(tmp, "sil.png")
    magick("-size", f"{WORK_W*2}x{WORK_H*2}", "xc:black", "-fill", "white", "-draw", f"polygon {poly}",
           "-morphology", "Erode", "Disk:3", "-blur", "0x1.2", sil)
    magick(src, "-auto-orient", "-resize", f"{WORK_W*2}x{WORK_H*2}", "-modulate", "100,108", "-sharpen", "0x0.8",
           sil, "-alpha", "off", "-compose", "CopyOpacity", "-composite", "-compose", "Over", "-trim", "+repage",
           "-resize", f"x{DEVICE_H}", "-background", "none", "-gravity", "center",
           "-extent", f"{CANVAS_W}x{CANVAS_H}", "-define", "webp:alpha-quality=100", "-quality", "88", dst)


if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for spec in sys.argv[2:]:
            src, name = spec.rsplit(":", 1)
            cut(src, os.path.join(out, f"{name}.webp"), tmp)
            print("ok", name)
