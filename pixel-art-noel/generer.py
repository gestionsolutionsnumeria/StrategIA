from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, black, white

COLORS = {
    'R': ('#D62828', 'Rouge'),
    'M': ('#8B1E2D', 'Bordeaux'),
    'G': ('#2A9D3F', 'Vert'),
    'Y': ('#F7C531', 'Jaune'),
    'O': ('#F28C28', 'Orange'),
    'N': ('#7A4B23', 'Brun'),
    'K': ('#222222', 'Noir'),
    'B': ('#BFD7EA', 'Bleu pâle'),
    'P': ('#F4A6C0', 'Rose'),
    'W': ('#FFFFFF', 'Blanc (glaçage)'),
}


def cane():
    rows = [
        ".....XXXXX.....",
        "....XXXXXXX....",
        "...XXXXXXXXX...",
        "..XXXX...XXXX..",
        "..XXX.....XXX..",
        "..XXX.....XXX..",
    ] + ["..........XXX.."] * 12
    out = []
    for r, row in enumerate(rows):
        out.append(''.join(('R' if ((r + c) // 2) % 2 == 0 else 'G') if ch == 'X' else '.'
                           for c, ch in enumerate(row)))
    return out


DESIGNS = [
    ("Le sapin de Noël", [
        ".......Y.......",
        "......YYY......",
        ".......Y.......",
        ".......G.......",
        "......GGG......",
        ".....GGRGG.....",
        "....GGGGGGG....",
        ".....GGGGG.....",
        "....GGYGGGG....",
        "...GGGGGGRGG...",
        "..GGGGGGGGGGG..",
        "....GGGGGGG....",
        "...GGRGGGGGG...",
        "..GGGGGGGYGGG..",
        ".GGGGGGGGGGGGG.",
        "GGGRGGGGGGGRGGG",
        "......NNN......",
        "......NNN......",
    ]),
    ("Le bonhomme en pain d'épices", [
        "......NNNNN......",
        ".....NNNNNNN.....",
        "....NNNNNNNNN....",
        "....NNKNNNKNN....",
        "....NPNNNNNPN....",
        "....NNWNNNWNN....",
        ".....NNWWWNN.....",
        "......NNNNN......",
        ".......NNN.......",
        "..NNNNNNNNNNNNN..",
        ".NNNNNNNNNNNNNNN.",
        "NNWNWNNNRNNNWNWNN",
        "NNNWNNNNNNNNNWNNN",
        ".NNN.NNNGNNN.NNN.",
        ".....NNNNNNN.....",
        ".....NNNRNNN.....",
        "....NNNNNNNNN....",
        "...NNNNN.NNNNN...",
        "..NNNNN...NNNNN..",
        "..NWNWN...NWNWN..",
        "..NNWNN...NNWNN..",
        "...NNN.....NNN...",
    ]),
    ("Le bonhomme de neige", [
        ".....KKKKK.....",
        ".....KKKKK.....",
        "....KKKKKKK....",
        ".....BBBBB.....",
        "....BBKBKBB....",
        "....BBBBBBB....",
        "....BBBOOBB....",
        ".....BKKKB.....",
        "....RRRRRRR....",
        ".....BBBBB.R...",
        "N..BBBBKBBBBR.N",
        ".N.BBBBBBBBB.N.",
        "..NBBBBKBBBBN..",
        "...BBBBBBBBB...",
        "..BBBBBKBBBBB..",
        "..BBBBBBBBBBB..",
        "..BBBBBBBBBBB..",
        "...BBBBBBBBB...",
    ]),
    ("Le cadeau", [
        "....YY...YY....",
        "...Y..Y.Y..Y...",
        "...Y...Y...Y...",
        "....YYYYYYY....",
        "RRRRRRRYRRRRRRR",
        "RRRRRRRYRRRRRRR",
        ".MMMMMMYMMMMMM.",
        ".MMMMMMYMMMMMM.",
        ".MMMMMMYMMMMMM.",
        ".YYYYYYYYYYYYY.",
        ".MMMMMMYMMMMMM.",
        ".MMMMMMYMMMMMM.",
        ".MMMMMMYMMMMMM.",
        ".MMMMMMYMMMMMM.",
        ".MMMMMMYMMMMMM.",
    ]),
    ("Le sucre d'orge", cane()),
    ("L'étoile", [
        ".......Y.......",
        ".......Y.......",
        "......YYY......",
        "......YYY......",
        ".....YYYYY.....",
        "YYYYYYYYYYYYYYY",
        ".YYYYYYOYYYYYY.",
        "..YYYYOOOYYYY..",
        "...YYYYOYYYY...",
        "....YYYYYYY....",
        "....YYYYYYY....",
        "...YYYYYYYYY...",
        "...YYYY.YYYY...",
        "..YYY.....YYY..",
        "..YY.......YY..",
    ]),
    ("La boule de Noël", [
        ".......K.......",
        "......K.K......",
        "......YYY......",
        ".....YYYYY.....",
        "....RRRRRRR....",
        "..RRRRRRRRRRR..",
        ".RRPPRRRRRRRRR.",
        ".RPPRRRRRRRRRR.",
        "GGGGGGGGGGGGGGG",
        "RRRYRRRYRRRYRRR",
        "GGGGGGGGGGGGGGG",
        ".RRRRRRRRRRRRR.",
        ".RRRRRRRRRRRRR.",
        "..RRRRRRRRRRR..",
        "....RRRRRRR....",
    ]),
    ("Le bas de Noël", [
        "...BBBBBBB.....",
        "...BBBBBBB.....",
        "....RRRRR......",
        "....RRRRR......",
        "....GGGGG......",
        "....RRRRR......",
        "....RRRRR......",
        "....GGGGG......",
        "....RRRRR......",
        "....RRRRRR.....",
        "....RRRRRRR....",
        "...RRRRRRRRRR..",
        "..RRRRRRRRRGGG.",
        "..RRRRRRRRRGGG.",
        "...RRRRRRRRGG..",
    ]),
]

LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
PW, PH = letter
MARGIN = 0.6 * 72


def draw_page(c, title, subtitle, grid, filled, used):
    rows, cols = len(grid), len(grid[0])
    c.setFont("Helvetica-Bold", 26)
    c.drawCentredString(PW / 2, PH - MARGIN - 10, title)
    c.setFont("Helvetica", 13)
    c.drawCentredString(PW / 2, PH - MARGIN - 32, subtitle)

    top = PH - MARGIN - 60
    bottom = MARGIN + 70
    label = 22  # room for labels on every side
    cell = min((PW - 2 * MARGIN - 2 * label) / cols, (top - bottom - 2 * label) / rows)
    gw, gh = cell * cols, cell * rows
    x0 = (PW - gw) / 2
    y0 = top - label - gh  # bottom-left of grid

    for r in range(rows):
        for col in range(cols):
            ch = grid[r][col]
            x = x0 + col * cell
            y = y0 + (rows - 1 - r) * cell
            if filled and ch != '.':
                c.setFillColor(HexColor(COLORS[ch][0]))
                c.rect(x, y, cell, cell, stroke=0, fill=1)
    # grid lines
    c.setStrokeColor(HexColor('#555555'))
    c.setLineWidth(0.8)
    for i in range(cols + 1):
        c.line(x0 + i * cell, y0, x0 + i * cell, y0 + gh)
    for j in range(rows + 1):
        c.line(x0, y0 + j * cell, x0 + gw, y0 + j * cell)
    c.setLineWidth(2)
    c.setStrokeColor(black)
    c.rect(x0, y0, gw, gh, stroke=1, fill=0)

    # labels outside: letters top & bottom, numbers left & right
    fs = max(9, min(16, cell * 0.5))
    c.setFillColor(black)
    c.setFont("Helvetica-Bold", fs)
    for col in range(cols):
        cx = x0 + col * cell + cell / 2
        c.drawCentredString(cx, y0 + gh + 7, LETTERS[col])
        c.drawCentredString(cx, y0 - 7 - fs * 0.75, LETTERS[col])
    for r in range(rows):
        cy = y0 + (rows - 1 - r) * cell + cell / 2 - fs * 0.35
        c.drawRightString(x0 - 6, cy, str(r + 1))
        c.drawString(x0 + gw + 6, cy, str(r + 1))

    if filled:
        # legend
        sw = 18
        items = [(k, COLORS[k]) for k in COLORS if k in used]
        c.setFont("Helvetica", 12)
        widths = [sw + 6 + c.stringWidth(n, "Helvetica", 12) + 22 for _, (_, n) in items]
        x = (PW - sum(widths)) / 2
        y = MARGIN + 22
        for (k, (hexc, name)), w in zip(items, widths):
            c.setFillColor(HexColor(hexc))
            c.setStrokeColor(black)
            c.setLineWidth(1)
            c.rect(x, y, sw, sw, stroke=1, fill=1)
            c.setFillColor(black)
            c.drawString(x + sw + 6, y + 5, name)
            x += w
        c.setFont("Helvetica-Oblique", 10)
        c.drawCentredString(PW / 2, MARGIN + 2,
                            "Colorie chaque carreau en entier, de la même couleur que le modèle.")
    else:
        c.setFont("Helvetica", 12)
        c.drawCentredString(PW / 2, MARGIN + 10,
                            "Nom : ______________________________")
    c.showPage()


def main(path):
    c = canvas.Canvas(path, pagesize=letter)
    c.setTitle("Pixel art de Noël - modèles et grilles")
    for i, (title, grid) in enumerate(DESIGNS[:2], 1):
        assert all(len(r) == len(grid[0]) for r in grid), title
        used = set(''.join(grid)) - {'.'}
        draw_page(c, f"{i}. {title}", "Modèle", grid, True, used)
        draw_page(c, f"{i}. {title}", "Grille à colorier", grid, False, used)
    c.save()


if __name__ == "__main__":
    import sys
    main(sys.argv[1])
