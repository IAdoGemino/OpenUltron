from PIL import Image
import math, pathlib
logo = Image.open("frontend/public/gemino-logo.png").convert("RGBA")
# remove fundo escuro: pixels quase pretos viram a cor transparente da janela
px = logo.load()
for y in range(logo.height):
    for x in range(logo.width):
        r, g, b, a = px[x, y]
        if max(r, g, b) < 45:
            px[x, y] = (1, 2, 3, 255)
logo = logo.crop(logo.convert("L").point(lambda v: 255 if v > 45 else 0).getbbox())
frames = []
for i in range(24):
    s = 0.86 + 0.10 * abs(math.sin(i / 24 * math.pi))
    size = int(192 * s)
    im = Image.new("RGBA", (192, 192), (1, 2, 3, 255))
    small = logo.resize((size, size))
    im.paste(small, ((192 - size) // 2, (192 - size) // 2), small)
    frames.append(im)
out = pathlib.Path("src/ultron/widget_orb")
for name in ["idle.webp", "hearing.webp", "thinking.webp", "speaking.webp", "error.webp"]:
    frames[0].save(out / name, save_all=True, append_images=frames[1:], duration=70, loop=0, lossless=True)
print("orbe logo pulsando criado")
