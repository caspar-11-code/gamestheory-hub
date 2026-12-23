# Regenerates og-image.jpg (1200x630). Usage: python tools/og-image.py og-image.jpg  (needs Pillow + Windows Segoe UI / Consolas fonts)
import sys
from PIL import Image, ImageDraw, ImageFont
out = sys.argv[1]
W, H = 1200, 630
img = Image.new('RGB', (W, H))
px = img.load()
c0, c1 = (17, 27, 48), (8, 11, 18)          # top-left -> bottom-right, like the old card
for y in range(H):
    for x in range(W):
        t = min(1.0, (x / W) * 0.45 + (y / H) * 0.75)
        px[x, y] = tuple(int(c0[i] + (c1[i] - c0[i]) * t) for i in range(3))
d = ImageDraw.Draw(img)
F = 'C:/Windows/Fonts/'
bold = lambda s: ImageFont.truetype(F + 'segoeuib.ttf', s)
reg = lambda s: ImageFont.truetype(F + 'segoeui.ttf', s)
mono = ImageFont.truetype(F + 'consolab.ttf', 24)
# logo: two circles, two rounded squares (hub palette)
d.ellipse((176, 222, 264, 310), fill=(239, 83, 80))
d.ellipse((276, 222, 364, 310), fill=(79, 140, 255))
d.rounded_rectangle((181, 335, 259, 413), 14, fill=(22, 199, 132))
d.rounded_rectangle((281, 335, 359, 413), 14, fill=(240, 168, 67))
x = 456
d.text((x, 158), 'GAMES THEORY', font=bold(82), fill=(230, 237, 243))
d.text((x, 268), 'Tiny games. Smart apps.', font=bold(44), fill=(166, 180, 199))
d.text((x, 322), 'Better decisions.', font=bold(44), fill=(79, 140, 255))
d.text((x, 400), '4 browser games  ·  2 apps  ·  no tracking', font=reg(27), fill=(154, 167, 184))
d.text((x, 452), 'gamestheory.org', font=mono, fill=(107, 119, 137))
img.save(out, 'JPEG', quality=88, optimize=True, progressive=True)
print('saved', out)
