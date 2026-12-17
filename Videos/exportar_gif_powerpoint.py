"""Exporta la animación con transparencia compatible con PowerPoint."""
from pathlib import Path
import numpy as np
from PIL import Image
from render_guillotina import COUNT, FPS, HEIGHT, TIMES, WIDTH, OUTPUT, render

OUTPUT.mkdir(exist_ok=True)
destination = OUTPUT / "simulacion_guillotina_powerpoint.gif"
frames = []
# Matriz de Bayer: aproxima el alfa parcial del vidrio con píxeles transparentes.
bayer = np.array([[0, 32, 8, 40, 2, 34, 10, 42], [48, 16, 56, 24, 50, 18, 58, 26], [12, 44, 4, 36, 14, 46, 6, 38], [60, 28, 52, 20, 62, 30, 54, 22], [3, 35, 11, 43, 1, 33, 9, 41], [51, 19, 59, 27, 49, 17, 57, 25], [15, 47, 7, 39, 13, 45, 5, 37], [63, 31, 55, 23, 61, 29, 53, 21]], dtype=np.uint8)
threshold = np.tile(bayer * 4 + 2, (HEIGHT // 8, WIDTH // 8))
for index in range(COUNT):
    time = float(TIMES[0] + (TIMES[-1] - TIMES[0]) * index / (COUNT - 1))
    pixels = np.asarray(render(time))
    visible = pixels[:, :, 3] > threshold
    indexed = Image.fromarray(pixels[:, :, :3], "RGB").quantize(colors=255, method=Image.Quantize.FASTOCTREE)
    data = np.asarray(indexed).copy()
    data[~visible] = 255
    frame = Image.fromarray(data, "P")
    frame.putpalette(indexed.getpalette()[:765] + [0, 0, 0])
    frame.info["transparency"] = 255
    frames.append(frame)
frames[0].save(destination, save_all=True, append_images=frames[1:], duration=round(1000 / FPS), loop=0, transparency=255, disposal=2, optimize=False)
print(f"Creado {destination} ({destination.stat().st_size:,} bytes, {len(frames)} cuadros)")
