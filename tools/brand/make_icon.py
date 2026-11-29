# Recall app icon: a card turning over a second card, warm near-black ground.
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

S = 4096                      # supersampled canvas, downsampled to 1024
def hexc(h, a=255): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4)) + (a,)

def coeffs(src, dst):
    m = []
    for (x, y), (X, Y) in zip(dst, src):
        m.append([x, y, 1, 0, 0, 0, -X * x, -X * y]); m.append([0, 0, 0, x, y, 1, -Y * x, -Y * y])
    A = np.array(m, float); B = np.array(src, float).reshape(8)
    return np.linalg.solve(A, B).tolist()

# background: vertical warm gradient + faint copper glow
bg = Image.new('RGBA', (S, S))
top, bot = np.array(hexc('#221e19')[:3], float), np.array(hexc('#0e0d0b')[:3], float)
t = np.linspace(0, 1, S)[:, None]
grad = (top * (1 - t) + bot * t)
arr = np.repeat(grad[:, None, :], S, axis=1)
yy, xx = np.mgrid[0:S, 0:S]
glow = np.exp(-(((xx - S * 0.72) ** 2 + (yy - S * 0.22) ** 2) / (2 * (S * 0.33) ** 2)))[..., None]
arr = arr + glow * np.array([38, 22, 8])
bg = Image.fromarray(np.clip(arr, 0, 255).astype('uint8')).convert('RGBA')

def card(w, h, fill, r):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([0, 0, w - 1, h - 1], r, fill=fill)
    return im

W, H, R = 2200, 2840, 220
# back card (sage), tilted
back = card(W, H, hexc('#8fbf9c'), R).rotate(11, resample=Image.BICUBIC, expand=True)
# front card (ivory) with serif R in copper
front = card(W, H, hexc('#f2ece1'), R)
d = ImageDraw.Draw(front)
font = ImageFont.truetype('/System/Library/Fonts/NewYork.ttf', 1940)
try: font.set_variation_by_name('Semibold')
except Exception: pass
d.text((W / 2 + 26, H / 2 + 52), 'R', font=font, fill=hexc('#b8733a'), anchor='mm')
# fine rule under the letter, like a card's ruled line
d.rounded_rectangle([W * 0.24, H * 0.80, W * 0.76, H * 0.80 + 34], 17, fill=hexc('#d9cdb9'))
# turning: perspective squeeze of the right edge
sq = 0.16
dst = [(0, 0), (W * 0.88, H * sq / 2), (W * 0.88, H * (1 - sq / 2)), (0, H)]
front_t = front.transform((W, H), Image.PERSPECTIVE, coeffs([(0, 0), (W, 0), (W, H), (0, H)], dst), Image.BICUBIC)
front_t = front_t.rotate(-4, resample=Image.BICUBIC, expand=True)

canvas = bg.copy()
def paste_with_shadow(im, cx, cy, blur=90, off=(0, 70), alpha=150):
    a = im.split()[3]
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.putalpha(a.point(lambda v: v * alpha // 255))
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    x, y = int(cx - im.width / 2), int(cy - im.height / 2)
    canvas.alpha_composite(sh, (x + off[0], y + off[1]))
    canvas.alpha_composite(im, (x, y))
paste_with_shadow(back, S * 0.445, S * 0.505, blur=90, off=(0, 90), alpha=120)
paste_with_shadow(front_t, S * 0.555, S * 0.525, blur=140, off=(40, 140), alpha=170)

icon = canvas.convert('RGB').resize((1024, 1024), Image.LANCZOS)
icon.save('icon-1024.png')
for s in (512, 192, 180, 167, 152, 120, 32):
    icon.resize((s, s), Image.LANCZOS).save(f'icon-{s}.png')
print('ok')
