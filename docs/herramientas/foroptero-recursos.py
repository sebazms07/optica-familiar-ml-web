"""Recorta el foróptero de la foto del consultorio para el paso 2 (img/pasos/foroptero.webp y dial-*.webp).

Uso, desde la raíz del repositorio: python3 docs/herramientas/foroptero-recursos.py
Las coordenadas están en píxeles de un recorte de 500x880 de img/consultorio-1752.webp.
"""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

foto = Image.open('img/consultorio-1752.webp').convert('RGB').crop((640, 280, 1140, 1160))
# Silueta del equipo: blanco sobre pared blanca, por eso va a mano y no por color.
SIL = [(90,150),(90,184),(90,190),(97,197),(90,200),(86,206),(85,294),(92,302),(104,309),(108,312),(108,334),(98,336),(91,343),(89,350),(93,360),(105,365),(130,366),(155,363),(163,356),(165,348),(161,339),(150,335),(147,333),(147,312),(153,311),(188,348),(183,349),(183,360),(187,370),(206,394),(206,427),(176,427),(173,431),(170,429),(163,429),(158,433),(157,438),(148,438),(141,442),(134,449),(128,458),(127,466),(131,473),(139,476),(156,477),(151,480),(150,540),(143,540),(141,529),(134,529),(133,538),(125,535),(118,533),(108,532),(98,534),(90,540),(85,549),(78,550),(71,555),(67,565),(67,578),(72,589),(80,594),(88,592),(84,600),(84,606),(88,609),(85,620),(86,633),(89,643),(96,653),(103,656),(98,664),(90,663),(80,661),(68,665),(60,674),(55,688),(54,702),(56,716),(62,729),(69,737),(80,739),(89,740),(93,752),(101,771),(95,772),(88,776),(80,776),(68,778),(62,784),(61,793),(62,803),(67,809),(80,811),(88,813),(95,817),(99,820),(99,827),(102,835),(110,841),(125,843),(150,844),(175,842),(190,835),(205,823),(213,819),(228,820),(230,829),(236,838),(246,846),(258,850),(280,852),(300,853),(340,853),(357,851),(361,844),(364,810),(367,796),(375,787),(388,766),(398,740),(404,710),(406,680),(405,650),(400,620),(393,600),(388,588),(396,577),(402,560),(405,540),(403,520),(396,506),(385,497),(370,493),(372,487),(376,478),(378,463),(375,451),(367,442),(356,439),(340,442),(326,447),(313,447),(306,436),(309,430),(311,422),(308,414),(303,412),(295,413),(282,415),(267,419),(267,345),(264,338),(264,314),(273,306),(274,298),(273,292),(273,279),(268,275),(245,273),(225,275),(219,279),(219,300),(220,306),(232,312),(226,317),(223,321),(171,263),(171,208),(166,200),(164,196),(167,191),(166,184),(166,150)]
X0, X1, Y0, Y1, TUBO, S = 50, 410, 150, 858, 300, 1.4
K = 4
m = Image.new('L', (500 * K, 880 * K))
ImageDraw.Draw(m).polygon([(x * K, y * K) for x, y in SIL], fill=255)
m = m.resize((500, 880), Image.LANCZOS).filter(ImageFilter.GaussianBlur(.7))

px = np.asarray(foto).astype('f4') / 255
yy, xx = np.mgrid[:880, :500]
def elipse(cx, cy, rx, ry): return np.hypot((xx - cx) / rx, (yy - cy) / ry)

# Diales con números: cara plana de cada lente, desdoblada a un círculo para poder girarla.
OJOS = dict(izq=((72, 699, 11.5, 23.5), (73, 700, 19.5, 38.5)), der=((228.5, 692, 13.5, 27), (226.5, 692.5, 24, 42.5)))
tono = np.array([1.0, .972, .925]) * .97
N = 176
for n, (h, o) in OJOS.items():
    v, u = np.mgrid[:N, :N]; a = (u + .5) / N * 2 - 1; b = (v + .5) / N * 2 - 1
    mx, my = o[0] + a * o[2], o[1] + b * o[3]
    ix, iy = mx.astype(int), my.astype(int); fx, fy = (mx - ix)[..., None], (my - iy)[..., None]
    c = (px[iy, ix] * (1-fx) + px[iy, ix+1] * fx) * (1-fy) + (px[iy+1, ix] * (1-fx) + px[iy+1, ix+1] * fx) * fy
    r = np.hypot(a, b); q = np.hypot((mx - h[0]) / h[2], (my - h[1]) / h[3])
    al = np.clip((.95 - r) * 40, 0, 1) * np.clip((q - 1.0) * 14, 0, 1)
    out = np.dstack([np.clip(c * tono, 0, 1), al])
    Image.fromarray((out * 255).astype('u1'), 'RGBA').save(f'img/pasos/dial-{n}.webp', quality=86, method=6)
    # El hueco se llena con un cristal claro para que se lea el ojo.
    q = elipse(*h); k = np.clip((.86 - q) * 9, 0, 1)[..., None]
    luz = np.array([.985, .97, .94]) * (1 - .22 * np.clip(q, 0, 1) ** 3 - .10 * np.clip((h[1] - yy) / h[3], 0, 1))[..., None]
    px = px * (1 - k) + luz / tono * k

rgba = np.dstack([np.clip(px * tono, 0, 1) * 255, np.asarray(m)]).astype('u1')
im = Image.fromarray(rgba, 'RGBA').crop((X0, Y0, X1, Y1))
tubo = im.crop((0, 6, im.width, 14)).resize((im.width, TUBO + 10))
lienzo = Image.new('RGBA', (im.width, im.height + TUBO))
lienzo.paste(im, (0, TUBO)); lienzo.paste(tubo, (0, 0))
lienzo = lienzo.resize((round(lienzo.width * S), round(lienzo.height * S)), Image.LANCZOS)
lienzo.save('img/pasos/foroptero.webp', quality=84, method=6, exact=False)
print(lienzo.size)
W, H = X1 - X0, Y1 - Y0 + TUBO
for n, (h, o) in OJOS.items():
    print(n, [f'{v:.2f}%' for v in ((o[0]-X0)/W*100, (o[1]-Y0+TUBO)/H*100, 2*o[3]/W*100)], 'escala', round(o[2]/o[3], 3),
          'ojo', [f'{v:.2f}%' for v in ((h[0]-X0)/W*100, (h[1]-Y0+TUBO)/H*100, 2*h[2]/W*100, 2*h[3]/W*100)])
