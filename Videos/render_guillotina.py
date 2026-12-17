"""Render a transparent close view of the measured gate result."""

import json
import math
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "Objetos" / "Canal_Hidraulico"
OUTPUT = ROOT / "Videos"
RESULTS = json.loads((DATA / "resultados.json").read_text(encoding="utf-8"))
CASE = json.loads((DATA / "caso.json").read_text(encoding="utf-8"))
FFMPEG = Path(r"C:\Users\vicen\Documents\ffmpeg-8.1.1-essentials_build\ffmpeg-8.1.1-essentials_build\bin\ffmpeg.exe")
WIDTH, HEIGHT, FPS, COUNT = 1280, 720, 12, 180
X0, X1, GATE = 2.1, 3.9, CASE["gates"][0]["x"]
OPENING = CASE["gates"][0]["clearance"]
BACK, FRONT = -.36, 0.
XS = np.asarray(RESULTS["x"], dtype=float)
ZS = np.asarray(RESULTS["z"], dtype=float)
TIMES = np.asarray(RESULTS["times"], dtype=float)
DEPTHS = np.asarray(RESULTS["depth"], dtype=float).reshape(len(TIMES), len(XS), len(ZS)).mean(axis=2)
BED = np.asarray(RESULTS["bed"], dtype=float).reshape(len(XS), len(ZS)).mean(axis=1)
FACES = RESULTS["gateFaces"][0]


def point(x, y, z):
    return (round(100 + (x - X0) * 560 - z * 190), round(620 - y * 870 + z * 120))


def poly(layer, coords, fill, outline=None, width=1):
    draw = ImageDraw.Draw(layer, "RGBA")
    draw.polygon([point(*p) for p in coords], fill=fill)
    if outline:
        draw.line([point(*p) for p in coords] + [point(*coords[0])], fill=outline, width=width, joint="curve")


def line(layer, coords, fill, width=2):
    ImageDraw.Draw(layer, "RGBA").line([point(*p) for p in coords], fill=fill, width=width, joint="curve")


def profile_at(time):
    lo = min(int(np.searchsorted(TIMES, time, side="right") - 1), len(TIMES) - 2)
    lo = max(lo, 0)
    blend = (time - TIMES[lo]) / (TIMES[lo + 1] - TIMES[lo])
    depth = DEPTHS[lo] * (1 - blend) + DEPTHS[lo + 1] * blend
    west = np.interp(time, TIMES, FACES["west"])
    east = np.interp(time, TIMES, FACES["east"])
    submerged = east / max(west, 1e-6)
    weight = max(0., min(1., (submerged - .67) / .13))
    weight = weight * weight * (3 - 2 * weight)
    jet = OPENING * (1 - weight) + min(east, OPENING) * weight
    chosen = [x for x in XS if X0 <= x <= X1 and abs(x - GATE) > 0.025]
    chosen.extend([X0, GATE - .014, GATE - .006, GATE + .006, GATE + .025, GATE + .075, X1])
    xx = np.asarray(sorted(set(chosen)))
    yy = np.interp(xx, XS, depth + BED)
    yy[np.argmin(abs(xx - (GATE - .014)))] = west
    yy[np.argmin(abs(xx - (GATE - .006)))] = west
    yy[np.argmin(abs(xx - (GATE + .006)))] = jet
    yy[np.argmin(abs(xx - (GATE + .025)))] = jet
    yy[np.argmin(abs(xx - (GATE + .075)))] = (jet + np.interp(GATE + .1, XS, depth + BED)) / 2
    return xx, yy


def render(time):
    image = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    metal = Image.new("RGBA", image.size)
    poly(metal, [(X0, -.018, BACK), (X1, -.018, BACK), (X1, -.018, FRONT), (X0, -.018, FRONT)], (101, 117, 122, 105), (94, 106, 111, 170), 2)
    poly(metal, [(X0, 0, BACK), (X1, 0, BACK), (X1, .36, BACK), (X0, .36, BACK)], (141, 176, 184, 35), (110, 141, 149, 115), 2)
    line(metal, [(X0, .36, BACK), (X1, .36, BACK)], (141, 156, 160, 210), 7)
    line(metal, [(X0, 0, BACK), (X1, 0, BACK)], (87, 101, 104, 160), 5)
    image.alpha_composite(metal)

    xx, yy = profile_at(time)
    water = Image.new("RGBA", image.size)
    top = Image.new("RGBA", image.size)
    for i in range(len(xx) - 1):
        x, xnext = xx[i:i + 2]
        h, hnext = yy[i:i + 2]
        if x < GATE < xnext:
            continue
        poly(water, [(x, 0, FRONT), (xnext, 0, FRONT), (xnext, hnext, FRONT), (x, h, FRONT)], (15, 111, 184, 166))
        poly(top, [(x, h, FRONT), (xnext, hnext, FRONT), (xnext, hnext, BACK), (x, h, BACK)], (54, 188, 227, 144))
    image.alpha_composite(water)
    image.alpha_composite(top)

    shine = Image.new("RGBA", image.size)
    for i in range(len(xx) - 1):
        if xx[i] < GATE < xx[i + 1]:
            continue
        line(shine, [(xx[i], yy[i], FRONT), (xx[i + 1], yy[i + 1], FRONT)], (128, 224, 245, 205), 3)
    for phase in np.arange(X0 + .15, X1, .23):
        x = phase + (time * .055) % .23
        if x >= X1 or abs(x - GATE) < .09:
            continue
        y = float(np.interp(x, xx, yy))
        line(shine, [(x, y + .001, -.24), (x + .065, float(np.interp(min(x + .065, X1), xx, yy)) + .001, -.24)], (224, 250, 255, 125), 2)
    image.alpha_composite(shine)

    gate = Image.new("RGBA", image.size)
    # The gate leaf leaves the measured 50 mm opening above the channel bed.
    poly(gate, [(GATE - .012, OPENING, BACK), (GATE + .012, OPENING, BACK), (GATE + .012, .49, BACK), (GATE - .012, .49, BACK)], (90, 102, 110, 238), (31, 46, 55, 245), 2)
    poly(gate, [(GATE - .012, OPENING, FRONT), (GATE + .012, OPENING, FRONT), (GATE + .012, .49, FRONT), (GATE - .012, .49, FRONT)], (125, 137, 144, 242), (35, 47, 55, 245), 3)
    poly(gate, [(GATE - .012, .49, BACK), (GATE + .012, .49, BACK), (GATE + .012, .49, FRONT), (GATE - .012, .49, FRONT)], (175, 185, 190, 244))
    for z in (BACK - .013, FRONT + .013):
        line(gate, [(GATE + .034, -.012, z), (GATE + .034, .58, z)], (50, 61, 67, 238), 12)
        line(gate, [(GATE + .034, -.012, z), (GATE + .034, .58, z)], (163, 172, 173, 245), 6)
    line(gate, [(GATE + .034, .49, BACK - .013), (GATE + .034, .49, FRONT + .013)], (60, 72, 76, 235), 9)
    line(gate, [(GATE + .034, .49, BACK - .013), (GATE + .034, .49, FRONT + .013)], (171, 181, 184, 240), 5)
    image.alpha_composite(gate)

    glass = Image.new("RGBA", image.size)
    poly(glass, [(X0, 0, FRONT), (X1, 0, FRONT), (X1, .36, FRONT), (X0, .36, FRONT)], (174, 216, 231, 12))
    line(glass, [(X0, .36, FRONT), (X1, .36, FRONT)], (141, 163, 168, 210), 7)
    line(glass, [(X0, 0, FRONT), (X1, 0, FRONT)], (87, 106, 112, 200), 6)
    for x in (X0, X1):
        line(glass, [(x, 0, FRONT), (x, .36, FRONT)], (126, 153, 159, 175), 4)
    image.alpha_composite(glass)
    return image


def main():
    OUTPUT.mkdir(exist_ok=True)
    render(35).save(OUTPUT / "simulacion_guillotina_vista.png")
    path = OUTPUT / "simulacion_guillotina_transparente.webm"
    command = [str(FFMPEG), "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{WIDTH}x{HEIGHT}", "-r", str(FPS), "-i", "pipe:0", "-an", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-auto-alt-ref", "0", "-crf", "27", "-b:v", "0", str(path)]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as process:
        for frame in range(COUNT):
            time = float(TIMES[0] + (TIMES[-1] - TIMES[0]) * frame / (COUNT - 1))
            process.stdin.write(render(time).tobytes())
        process.stdin.close()
        if process.wait():
            raise RuntimeError("FFmpeg no pudo codificar el video.")
    print(f"Created {path} ({path.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
