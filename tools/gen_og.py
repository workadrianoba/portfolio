"""Gera as imagens de preview (Open Graph) das duas versoes do portfolio.

    python tools/gen_og.py

Sobrescreve og-image.png e og-image-en.png na raiz do repo. Depois de rodar,
commitar as imagens e pedir releitura no Post Inspector do LinkedIn, que faz
cache do preview por URL.
"""

import glob
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
INK = (11, 18, 32)
ACCENT = (44, 123, 229)
ACCENT2 = (23, 162, 184)
WHITE = (255, 255, 255)
MUTED = (140, 160, 189)
GRID_LINE = (21, 38, 66)
GRID_BOX = (16, 45, 58)
RULE = (37, 50, 74)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT_DIR = r"C:\Windows\Fonts"

VARIANTS = {
    "og-image.png": {
        "eyebrow": "consultoria em banco de dados e infraestrutura",
        "title": "Adriano Bertolo Azevedo",
        "subtitle": "Consultoria em TI & Banco de Dados",
        "stack": "Oracle  ·  PostgreSQL  ·  Power BI  ·  AWS  ·  Linux  ·  Automação com IA",
        "line1": "Administração e tuning de banco de dados  |  Infraestrutura e cloud",
        "line2": "Atendimento remoto em todo o Brasil  ·  Indaiatuba, SP",
    },
    "og-image-en.png": {
        "eyebrow": "database and infrastructure consulting",
        "title": "Adriano Bertolo Azevedo",
        "subtitle": "IT & Database Consulting",
        "stack": "Oracle  ·  PostgreSQL  ·  Power BI  ·  AWS  ·  Linux  ·  AI automation",
        "line1": "Database administration and tuning  |  Infrastructure and cloud",
        "line2": "Remote work with clients across Brazil  ·  Indaiatuba, SP",
    },
}


def load_font(candidates, size):
    for name in candidates:
        for path in glob.glob(os.path.join(FONT_DIR, name)):
            try:
                return ImageFont.truetype(path, size)
            except OSError:
                continue
    return ImageFont.load_default()


def draw_backdrop(d):
    """Mesmo motivo de nos/arestas do diagrama do hero, em tom baixo."""
    lines = [(120, 90, 360, 90), (360, 90, 360, 230), (360, 230, 620, 230),
             (620, 230, 620, 80), (620, 80, 880, 80), (620, 230, 880, 230),
             (880, 230, 880, 370), (360, 230, 360, 380)]
    for x1, y1, x2, y2 in lines:
        d.line([(x1 + 40, y1 + 60), (x2 + 40, y2 + 60)], fill=GRID_LINE, width=2)

    boxes = [(90, 72), (330, 212), (590, 62), (590, 212),
             (850, 62), (850, 212), (330, 362), (850, 352)]
    for x, y in boxes:
        d.rounded_rectangle([x + 40, y + 60, x + 100, y + 96], radius=5, fill=GRID_BOX)


def render(filename, text):
    img = Image.new("RGB", (W, H), INK)
    d = ImageDraw.Draw(img)
    draw_backdrop(d)

    f_title = load_font(("segoeuib.ttf", "arialbd.ttf", "calibrib.ttf"), 62)
    f_sub = load_font(("segoeui.ttf", "arial.ttf", "calibri.ttf"), 30)
    f_mono = load_font(("consola.ttf", "cour.ttf"), 24)

    d.rectangle([0, 0, 10, H], fill=ACCENT)

    d.ellipse([80, 92, 96, 108], fill=ACCENT2)
    d.text((108, 88), text["eyebrow"], font=f_mono, fill=ACCENT2)

    d.text((80, 175), text["title"], font=f_title, fill=WHITE)
    d.text((80, 262), text["subtitle"], font=f_title, fill=ACCENT)
    d.text((80, 375), text["stack"], font=f_sub, fill=MUTED)

    d.line([(80, 460), (1120, 460)], fill=RULE, width=2)
    d.text((80, 490), text["line1"], font=f_sub, fill=WHITE)
    d.text((80, 535), text["line2"], font=f_sub, fill=MUTED)

    out = os.path.join(ROOT, filename)
    img.save(out, "PNG", optimize=True)
    return out


def main():
    if os.name != "nt":
        print("Aviso: as fontes sao lidas de C:\\Windows\\Fonts; "
              "fora do Windows cai no fallback bitmap do Pillow.", file=sys.stderr)

    for filename, text in VARIANTS.items():
        out = render(filename, text)
        print("%s  %d bytes" % (out, os.path.getsize(out)))


if __name__ == "__main__":
    main()
