"""Render the authorised descriptive projection, without access to original identities."""
from pathlib import Path
import argparse
import json
import math
from html import escape

COLORS = {"Floresta nativa": "#a8da8d", "Agropecuária": "#f7cb70", "Área urbanizada": "#f5aa92"}
SHAPES = {"Floresta nativa": "circle", "Agropecuária": "square", "Área urbanizada": "diamond"}

def render(data):
    records = data["records"]
    profiles = data["profiles"]
    assert len(records) == data["n_pairs"] == 22
    assert len({r["alias"] for r in records}) == len(records)
    assert {p["perfil"] for p in profiles} == set(COLORS)
    assert len(profiles) == 3
    by_alias = {r["alias"]: r for r in records}
    for p in profiles:
        assert by_alias[p["alias"]]["perfil"] == p["perfil"]
        assert all(0 <= p[k] <= 100 for k in ("cobertura_dominante_pct_2025", "construido_pct_2018"))
    for r in records:
        assert set(r) <= {"alias", "seca_C", "chuvosa_C", "perfil", "controle_contextual"}
        assert all(math.isfinite(r[k]) and 18 <= r[k] <= 42 for k in ("seca_C", "chuvosa_C"))
    x1, x2 = 148, 472
    def y(t):
        return 27 + (42 - t) * 11.4
    def mark(x, yy, color, shape, size=5):
        if shape == "square":
            return f'<rect x="{x-size}" y="{yy-size:.2f}" width="{size*2}" height="{size*2}" fill="{color}"/>'
        if shape == "diamond":
            return f'<path d="M{x} {yy-size:.2f}l{size} {size} {-size} {size} {-size} {-size}z" fill="{color}"/>'
        return f'<circle cx="{x}" cy="{yy:.2f}" r="{size}" fill="{color}"/>'

    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 620 400" width="620" height="400" role="img" aria-labelledby="title desc">',
           '<title id="title">As mesmas áreas, duas janelas sazonais</title>',
           '<desc id="desc">Temperatura da superfície em 22 unidades de 10 hectares. Cada linha conecta duas medianas da mesma unidade; três perfis estão destacados por cor e símbolo. Todos os pares deste piloto têm maior mediana na janela chuvosa.</desc>',
           '<rect width="620" height="400" rx="12" fill="#193029"/>',
           '<g font-family="system-ui, sans-serif" font-size="17" fill="#edf5ec">',
           '<text x="25" y="19" font-size="14">°C</text>']
    for t in range(20,41,5):
        yy = y(t)
        svg += [f'<line x1="70" x2="548" y1="{yy:.2f}" y2="{yy:.2f}" stroke="#6e8b7e" stroke-opacity=".42"/>',
                f'<text x="56" y="{yy+5:.2f}" text-anchor="end">{t}</text>']
    for r in sorted(records, key=lambda r: bool(r.get("perfil"))):
        label = r.get("perfil")
        color = COLORS.get(label, "#b2c4bb")
        opacity = "1" if label else ".43"
        dash = ' stroke-dasharray="7 5"' if r.get("controle_contextual") else ""
        a,b = y(r["seca_C"]),y(r["chuvosa_C"])
        svg.append(f'<g opacity="{opacity}"><line x1="{x1}" y1="{a:.2f}" x2="{x2}" y2="{b:.2f}" stroke="{color}" stroke-width="{3.5 if label else 1.4}"{dash}/>')
        svg.append(mark(x1,a,color,SHAPES.get(label),5 if label else 2.4))
        svg.append(mark(x2,b,color,SHAPES.get(label),5 if label else 2.4))
        svg.append("</g>")
    for x,t,s in [(x1,"Seca","abr–set 2025"),(x2,"Chuvosa","out 2024–mar 2025")]:
        svg += [f'<text x="{x}" y="312" text-anchor="middle" font-size="20" font-weight="700">{t}</text>',
                f'<text x="{x}" y="334" text-anchor="middle" font-size="16">{s}</text>']
    for x, label in [(28,"Floresta nativa"),(218,"Agropecuária"),(411,"Área urbanizada")]:
        svg += [mark(x,366,COLORS[label],SHAPES[label],6),
                f'<text x="{x+13}" y="371" font-size="17" fill="{COLORS[label]}">{escape(label)}</text>']
    svg += ['<text x="310" y="391" text-anchor="middle" font-size="13">Cinza: demais unidades · tracejado: controles contextuais</text>', '</g></svg>']
    return "\n".join(svg)+"\n"

if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("projection",type=Path)
    parser.add_argument("output",type=Path)
    args=parser.parse_args()
    args.output.write_text(render(json.loads(args.projection.read_text())),encoding="utf-8")
