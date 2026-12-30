"""Matemática, 7.º ano: Números, Álgebra, Dados e Geometria.

answer -> (theme, tag, Portuguese Wikipedia article for the details). Cards
in FORMULAS show their formula and cards in DRAWN a figure, both drawn by
scripts/draw_matematica.py into static/img/matematica/; the rest (the
solids) take their article's picture.
"""

import re
import unicodedata

THEMES = {
    "numeros": "números",
    "algebra": "álgebra",
    "dados": "dados e probabilidades",
    "geometria": "geometria",
}

# What each formula is for (the answer) and its mathtext.
FORMULAS = {
    "Produto de potências com a mesma base": r"a^m \times a^n = a^{m+n}",
    "Quociente de potências com a mesma base": r"a^m \div a^n = a^{m-n}",
    "Potência de uma potência": r"(a^m)^n = a^{m \times n}",
    "Notação científica": r"a \times 10^n,\quad 1 \leq a < 10",
    "Percentagem": r"p\% = \frac{p}{100}",
    "Proporcionalidade direta": r"y = kx",
    "Propriedade distributiva": r"a(b + c) = ab + ac",
    "Média": r"\bar{x} = \frac{x_1 + x_2 + \cdots + x_n}{n}",
    "Regra de Laplace": r"P(A) = \frac{\mathrm{casos\ favoráveis}}{\mathrm{casos\ possíveis}}",
    "Soma dos ângulos internos de um polígono": r"S = (n - 2) \times 180°",
    "Soma dos ângulos externos de um polígono convexo": r"S = 360°",
    "Área do trapézio": r"A = \frac{B + b}{2} \times h",
    "Área do losango": r"A = \frac{D \times d}{2}",
    "Área do paralelogramo": r"A = b \times h",
    "Razão de semelhança": r"r = \frac{\overline{A'B'}}{\overline{AB}}",
    "Relação de Euler": r"F + V = A + 2",
}

# Figures drawn by scripts/draw_matematica.py (no labels: the answer is the name).
DRAWN = [
    "Reta numérica",
    "Quadrado",
    "Retângulo",
    "Losango",
    "Paralelogramo",
    "Trapézio isósceles",
    "Trapézio retângulo",
    "Papagaio",
    "Pentágono regular",
    "Hexágono regular",
    "Octógono regular",
    "Triângulos semelhantes",
    "Gráfico de barras",
    "Gráfico circular",
    "Histograma",
    "Diagrama de caule-e-folhas",
    "Gráfico de linhas",
]

CARDS = {
    # Números
    "Reta numérica": ("numeros", "números inteiros", "Reta numérica"),
    "Produto de potências com a mesma base": ("numeros", "potências", "Potenciação"),
    "Quociente de potências com a mesma base": ("numeros", "potências", "Potenciação"),
    "Potência de uma potência": ("numeros", "potências", "Potenciação"),
    "Notação científica": ("numeros", "números muito grandes ou pequenos", "Notação científica"),
    "Percentagem": ("numeros", "percentagem", "Percentagem"),
    # Álgebra
    "Proporcionalidade direta": ("algebra", "função", "Proporcionalidade (matemática)"),
    "Propriedade distributiva": ("algebra", "expressões algébricas", "Distributividade"),
    # Dados e probabilidades
    "Média": ("dados", "medida de localização", "Média"),
    "Regra de Laplace": ("dados", "probabilidade", "Probabilidade"),
    "Gráfico de barras": ("dados", "dados qualitativos", "Gráfico de barras"),
    "Gráfico circular": ("dados", "dados qualitativos", "Gráfico de setores"),
    "Histograma": ("dados", "dados contínuos", "Histograma"),
    "Diagrama de caule-e-folhas": ("dados", "dados quantitativos", "Diagrama de caule e folhas"),
    "Gráfico de linhas": ("dados", "evolução no tempo", "Gráfico de linhas"),
    # Geometria
    "Soma dos ângulos internos de um polígono": ("geometria", "polígonos", "Polígono"),
    "Soma dos ângulos externos de um polígono convexo": ("geometria", "polígonos", "Polígono"),
    "Pentágono regular": ("geometria", "polígono regular", "Pentágono"),
    "Hexágono regular": ("geometria", "polígono regular", "Hexágono"),
    "Octógono regular": ("geometria", "polígono regular", "Octógono"),
    "Quadrado": ("geometria", "quadrilátero", "Quadrado"),
    "Retângulo": ("geometria", "quadrilátero", "Retângulo"),
    "Losango": ("geometria", "quadrilátero", "Losango"),
    "Paralelogramo": ("geometria", "quadrilátero", "Paralelogramo"),
    "Trapézio isósceles": ("geometria", "quadrilátero", "Trapézio (geometria)"),
    "Trapézio retângulo": ("geometria", "quadrilátero", "Trapézio (geometria)"),
    "Papagaio": ("geometria", "quadrilátero", "Deltoide"),
    "Área do trapézio": ("geometria", "área", "Trapézio (geometria)"),
    "Área do losango": ("geometria", "área", "Losango"),
    "Área do paralelogramo": ("geometria", "área", "Paralelogramo"),
    "Triângulos semelhantes": ("geometria", "semelhança", "Semelhança (geometria)"),
    "Razão de semelhança": ("geometria", "semelhança", "Semelhança (geometria)"),
    "Relação de Euler": ("geometria", "poliedros", "Característica de Euler"),
    "Tetraedro": ("geometria", "poliedro regular", "Tetraedro"),
    "Cubo": ("geometria", "poliedro regular", "Cubo"),
    "Octaedro": ("geometria", "poliedro regular", "Octaedro"),
    "Dodecaedro": ("geometria", "poliedro regular", "Dodecaedro"),
    "Icosaedro": ("geometria", "poliedro regular", "Icosaedro"),
}

# Portuguese Wikipedia's octahedron and dodecahedron articles have no lead
# picture: these match the other three solids'.
FILES = {
    "Octaedro": "Octahedron.jpg",
    "Dodecaedro": "Dodecahedron.jpg",
}


def slug(name: str) -> str:
    """The drawn card's file name: ``Área do losango`` -> ``area-do-losango``."""
    plain = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", plain.lower()).strip("-")


def drawn_image(item: str) -> str | None:
    """The static path of a card drawn locally, or None."""
    if item in FORMULAS or item in DRAWN:
        return f"/static/img/matematica/{slug(item)}.svg"
    return None
