from PIL import Image
import random, math, pathlib
random.seed(7)
logo = Image.open("frontend/public/gemino-logo.png").convert("RGBA").resize((192, 192))
px = logo.load()
pts = [(x, y, px[x, y]) for y in range(192) for x in range(192) if px[x, y][3] > 40 and (x + y) % 2 == 0]
random.shuffle(pts)
pts = pts[:2600]
out = pathlib.Path("src/ultron/widget_orb")
out.mkdir(exist_ok=True)
frames = []
for i in range(24):
    d = abs(math.sin(i / 24 * math.pi))
    im = Image.new("RGBA", (192, 192), (0, 0, 0, 0))
    for x, y, c in pts:
        nx = max(0, min(191, int(x + math.cos((x + y) * .7) * d * 22)))
        ny = max(0, min(191, int(y + math.sin((x - y) * .7) * d * 22)))
        im.putpixel((nx, ny), (c[0], c[1], c[2], max(0, int(c[3] * (1 - d * .55)))))
    frames.append(im)
for name in ["idle.webp", "hearing.webp", "thinking.webp", "speaking.webp", "error.webp"]:
    frames[0].save(out / name, save_all=True, append_images=frames[1:], duration=70, loop=0, lossless=True)
print("orbe da logo criado")
