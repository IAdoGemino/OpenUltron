from PIL import Image
import math, pathlib, shutil
src = pathlib.Path("frontend/public/gemino-logo-sem-fundo.png")
logo = Image.open(src).convert("RGBA")
# orbe: fundo na cor transparente da janela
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
# icone da area de trabalho sem fundo
logo.save("gemino.ico", sizes=[(256,256),(128,128),(64,64),(48,48),(32,32),(16,16)])
print("logo sem fundo aplicada")
