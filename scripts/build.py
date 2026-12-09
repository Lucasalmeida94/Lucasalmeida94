"""Gera os SVGs de cards, stack e títulos de seção em assets/.

Uso: python scripts/build.py
Edite as listas CARDS, STACK e TITLES abaixo e rode de novo.
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"

SANS = "'Segoe UI', Inter, system-ui, -apple-system, 'Helvetica Neue', Arial, sans-serif"
MONO = "ui-monospace, 'SF Mono', 'Cascadia Code', Consolas, Menlo, 'Liberation Mono', monospace"

# (arquivo, cor, título, linha 1, linha 2, path do ícone em grade 24x24)
CARDS = [
    ("card-web", "#22d3ee", "Aplicações web",
     "Next.js, React e TypeScript,", "do design ao deploy em produção.",
     "M3 6a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z M3 9h18 M10 13l-2 2 2 2 M14 13l2 2-2 2"),
    ("card-mobile", "#a78bfa", "Apps mobile",
     "Flutter e Capacitor para Android, com", "câmera, OCR e leitura de códigos.",
     "M8 2h8a2 2 0 0 1 2 2v16a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2z M11 18h2"),
    ("card-games", "#f472b6", "Jogos",
     "Cartas, tabuleiro e investigação, com", "IA em minimax e multiplayer.",
     "M7 8h10a5 5 0 0 1 5 5a4 4 0 0 1-7.5 2h-5A4 4 0 0 1 2 13a5 5 0 0 1 5-5z M7 11v4 M5 13h4 M16 12h.01 M18 14h.01"),
    ("card-automation", "#34d399", "Automação e dados",
     "Python para OCR, visão computacional", "e algoritmos de otimização.",
     "M8 6h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2z M10 10h4v4h-4z "
     "M9 2v4 M15 2v4 M9 18v4 M15 18v4 M2 9h4 M2 15h4 M18 9h4 M18 15h4"),
]

# (rótulo, [(nome, cor)])
STACK = [
    ("Linguagens", [("TypeScript", "#3178c6"), ("JavaScript", "#f7df1e"), ("Python", "#4b8bbe"),
                    ("Dart", "#40c4ff"), ("C#", "#9b4f96")]),
    ("Web e mobile", [("React", "#61dafb"), ("Next.js", "#ffffff"), ("Flutter", "#54c5f8"),
                      ("Capacitor", "#53b9ff"), ("Android", "#3ddc84")]),
    ("Back e cloud", [("Node.js", "#8cc84b"), ("Firebase", "#ffca28"), ("Vercel", "#ffffff"),
                      ("Supabase", "#3ecf8e")]),
    ("Também uso", [(".NET / WPF", "#8b5cf6"), ("OCR", "#f472b6"),
                    ("Visão computacional", "#22d3ee"), ("Git", "#f05032")]),
]

# (arquivo, número, título)
TITLES = [
    ("title-about", "01", "Sobre mim"),
    ("title-build", "02", "O que eu construo"),
    ("title-stack", "03", "Stack"),
    ("title-activity", "04", "Atividade"),
]


def card(idx, name, color, title, l1, l2, icon):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 412 176" width="412" height="176" role="img" aria-label="{escape(title)}: {escape(l1)} {escape(l2)}">
  <title>{escape(title)}</title>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0d1424"/>
      <stop offset="1" stop-color="#0a0e17"/>
    </linearGradient>
    <linearGradient id="shine" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="412" y2="0">
      <stop offset="0" stop-color="{color}" stop-opacity="0"/>
      <stop offset="0.5" stop-color="{color}"/>
      <stop offset="1" stop-color="{color}" stop-opacity="0"/>
      <animateTransform attributeName="gradientTransform" type="translate" values="-412 0;412 0" dur="4.5s" begin="{idx * 0.6}s" repeatCount="indefinite"/>
    </linearGradient>
    <radialGradient id="halo" cx="1" cy="0" r="0.9">
      <stop offset="0" stop-color="{color}" stop-opacity="0.16"/>
      <stop offset="1" stop-color="{color}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="c"><rect width="412" height="176" rx="14"/></clipPath>
  </defs>
  <style>
    .sans {{ font-family: {SANS}; }}
    .mono {{ font-family: {MONO}; }}
    .draw {{ stroke-dasharray: 100; stroke-dashoffset: 100; animation: draw 2.2s ease-out {0.3 + idx * 0.25}s forwards; }}
    @keyframes draw {{ to {{ stroke-dashoffset: 0; }} }}
    .halo {{ animation: breathe 5s ease-in-out infinite; }}
    @keyframes breathe {{ 0%, 100% {{ opacity: 0.6; }} 50% {{ opacity: 1; }} }}
  </style>
  <g clip-path="url(#c)">
    <rect width="412" height="176" fill="url(#bg)"/>
    <rect class="halo" width="412" height="176" fill="url(#halo)"/>
    <rect width="412" height="2" fill="url(#shine)"/>
  </g>
  <rect x="0.75" y="0.75" width="410.5" height="174.5" rx="13.5" fill="none" stroke="#223049" stroke-width="1.5"/>
  <rect x="24" y="24" width="48" height="48" rx="12" fill="{color}" fill-opacity="0.1" stroke="{color}" stroke-opacity="0.35"/>
  <g transform="translate(30 30) scale(1.5)">
    <path class="draw" pathLength="100" d="{icon}" fill="none" stroke="{color}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <text x="388" y="46" text-anchor="end" class="mono" font-size="13" fill="#3b4a66">0{idx + 1}</text>
  <text x="24" y="106" class="sans" font-size="19" font-weight="700" fill="#e6edf3">{escape(title)}</text>
  <text x="24" y="131" class="sans" font-size="13.5" fill="#8b98a9">{escape(l1)}</text>
  <text x="24" y="151" class="sans" font-size="13.5" fill="#8b98a9">{escape(l2)}</text>
</svg>
'''


def stack():
    row_h, top, chip_h, x0 = 56, 30, 34, 178
    height = top * 2 + row_h * len(STACK) - (row_h - chip_h)
    parts = []
    n = 0
    for r, (label, chips) in enumerate(STACK):
        y = top + r * row_h
        parts.append(
            f'  <text x="32" y="{y + 22}" class="mono" font-size="12" letter-spacing="1.5" '
            f'fill="#5d6b80">{escape(label.upper())}</text>')
        x = x0
        for name, color in chips:
            w = round(40 + len(name) * 8.4)
            parts.append(
                f'  <g class="chip" style="animation-delay:{0.15 + n * 0.07:.2f}s">'
                f'<rect x="{x}" y="{y}" width="{w}" height="{chip_h}" rx="9" fill="#111a2b" stroke="#223049"/>'
                f'<circle cx="{x + 16}" cy="{y + chip_h / 2}" r="4" fill="{color}"/>'
                f'<text x="{x + 28}" y="{y + 22}" class="mono" font-size="13.5" fill="#d7e0ec">{escape(name)}</text>'
                f'</g>')
            x += w + 10
            n += 1
        if r < len(STACK) - 1:
            parts.append(f'  <path d="M32 {y + chip_h + 11}h776" stroke="#141d2e"/>')
    body = "\n".join(parts)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 {height}" width="840" height="{height}" role="img" aria-label="Stack: {escape(', '.join(n for _, c in STACK for n, _ in c))}">
  <title>Stack</title>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0d1424"/>
      <stop offset="1" stop-color="#0a0e17"/>
    </linearGradient>
  </defs>
  <style>
    .mono {{ font-family: {MONO}; }}
    .chip {{ opacity: 0; animation: pop 0.5s ease-out forwards; }}
    @keyframes pop {{ from {{ opacity: 0; transform: translateY(6px); }} to {{ opacity: 1; transform: translateY(0); }} }}
  </style>
  <rect x="0.75" y="0.75" width="838.5" height="{height - 1.5}" rx="14" fill="url(#bg)" stroke="#223049" stroke-width="1.5"/>
{body}
</svg>
'''


def title(num, text):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 44" width="840" height="44" role="img" aria-label="{escape(text)}">
  <title>{escape(text)}</title>
  <defs>
    <linearGradient id="l" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="840" y2="0" spreadMethod="reflect">
      <stop offset="0" stop-color="#22d3ee"/>
      <stop offset="0.5" stop-color="#a78bfa"/>
      <stop offset="1" stop-color="#f472b6"/>
      <animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="1680 0" dur="10s" repeatCount="indefinite"/>
    </linearGradient>
    <linearGradient id="f" x1="0" x2="1">
      <stop offset="0" stop-color="#fff"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>
    <mask id="m"><rect width="840" height="44" fill="url(#f)"/></mask>
  </defs>
  <text x="2" y="29" font-family="{MONO}" font-size="13" fill="#8b5cf6">{num}</text>
  <text x="30" y="30" font-family="{SANS}" font-size="20" font-weight="700" fill="url(#l)">{escape(text)}</text>
  <rect x="0" y="41" width="840" height="2" rx="1" fill="url(#l)" mask="url(#m)"/>
</svg>
'''


def main():
    OUT.mkdir(exist_ok=True)
    for i, (name, *rest) in enumerate(CARDS):
        (OUT / f"{name}.svg").write_text(card(i, name, *rest), encoding="utf-8", newline="\n")
    (OUT / "stack.svg").write_text(stack(), encoding="utf-8", newline="\n")
    for name, num, text in TITLES:
        (OUT / f"{name}.svg").write_text(title(num, text), encoding="utf-8", newline="\n")
    print("ok:", ", ".join(sorted(p.name for p in OUT.glob("*.svg"))))


if __name__ == "__main__":
    main()
