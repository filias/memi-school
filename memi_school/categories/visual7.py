"""Educação Visual, 7.º ano: património e linguagens artísticas, história da arte.

Same shape as historia7: answer -> (theme, tag, Portuguese Wikipedia article).
Works are from before copyright, so their articles carry the picture.
"""

THEMES = {
    "tecnicas": "técnicas e linguagens artísticas",
    "comunicacao": "comunicação visual",
    "historia": "história da arte",
    "portugal": "arte portuguesa",
}

CARDS = {
    # Técnicas e linguagens artísticas
    "Aguarela": ("tecnicas", "pintura", "Aquarela"),
    "Pintura a óleo": ("tecnicas", "pintura", "Pintura a óleo"),
    "Fresco": ("tecnicas", "pintura mural", "Afresco"),
    "Gravura": ("tecnicas", "impressão", "Gravura"),
    "Colagem": ("tecnicas", "papel colado", "Colagem"),
    "Escultura": ("tecnicas", "volume", "Escultura"),
    "Land art": ("tecnicas", "arte na paisagem", "Land art"),
    "Banda desenhada": ("tecnicas", "narrativa em imagens", "Banda desenhada"),
    "Grafíti": ("tecnicas", "arte urbana", "Grafite (arte)"),
    "Cartaz": ("tecnicas", "comunicação de massas", "Cartaz"),
    "Caligrafia": ("tecnicas", "desenho da letra", "Caligrafia"),
    "Vitral": ("tecnicas", "vidro e luz", "Vitral"),
    # Comunicação visual
    "Círculo cromático": ("comunicacao", "cor", "Círculo cromático"),
    "Cores primárias": ("comunicacao", "cor", "Cor primária"),
    "Perspetiva": ("comunicacao", "espaço", "Perspectiva (gráfica)"),
    "Simetria": ("comunicacao", "estrutura", "Simetria"),
    "Padrão": ("comunicacao", "ritmo", "Padrão"),
    "Ilusão de ótica": ("comunicacao", "perceção", "Ilusão de óptica"),
    "Pictograma": ("comunicacao", "sinal", "Pictograma"),
    # História da arte
    "Mona Lisa": ("historia", "Leonardo da Vinci, Renascimento", "Mona Lisa"),
    "O Nascimento de Vénus": ("historia", "Botticelli, Renascimento", "O Nascimento de Vênus"),
    "A Escola de Atenas": ("historia", "Rafael, Renascimento", "Escola de Atenas"),
    "David de Michelangelo": ("historia", "escultura, Renascimento", "David (Michelangelo)"),
    "As Meninas": ("historia", "Velázquez, Barroco", "As Meninas"),
    "A Rapariga com Brinco de Pérola": ("historia", "Vermeer, Barroco", "Moça com Brinco de Pérola"),
    "Impressão, Nascer do Sol": ("historia", "Monet, Impressionismo", "Impressão, nascer do sol"),
    "A Noite Estrelada": ("historia", "Van Gogh, Pós-impressionismo", "A Noite Estrelada"),
    "O Grito": ("historia", "Munch, Expressionismo", "O Grito"),
    "O Beijo": ("historia", "Klimt, Arte Nova", "O Beijo (Klimt)"),
    "A Grande Onda de Kanagawa": ("historia", "Hokusai, gravura japonesa", "A Grande Onda de Kanagawa"),
    "O Pensador": ("historia", "Rodin, escultura", "O Pensador"),
    # Arte portuguesa
    "Painéis de São Vicente": ("portugal", "Nuno Gonçalves, séc. XV", "Painéis de São Vicente de Fora"),
    "Azulejo": ("portugal", "arte decorativa", "Azulejo"),
    "Janela do Capítulo de Tomar": ("portugal", "manuelino", "Janela do Capítulo"),
    "Calçada portuguesa": ("portugal", "arte de pavimentar", "Calçada portuguesa"),
    "O Fado": ("portugal", "José Malhoa, 1910", "O Fado"),
    "Amadeo de Souza-Cardoso": ("portugal", "pintor modernista, 1887–1918", "Amadeo de Souza-Cardoso"),
    "Columbano Bordalo Pinheiro": ("portugal", "pintor, 1857–1929", "Columbano Bordalo Pinheiro"),
    "Rafael Bordalo Pinheiro": ("portugal", "caricaturista e ceramista", "Rafael Bordalo Pinheiro"),
}

# Where the article's picture names the answer, shows something else, or is
# missing: a Commons file instead.
FILES = {
    "Fresco": "Creación de Adán (Miguel Ángel).jpg",
    "As Meninas": "Las Meninas, by Diego Velázquez, from Prado in Google Earth.jpg",
    "O Beijo": "The Kiss - Gustav Klimt - Google Cultural Institute.jpg",
    "Cores primárias": "SubtractiveColor.svg",
    "Land art": "Spiral-jetty-from-rozel-point.png",
    "Janela do Capítulo de Tomar": "Casa do Capítulo, Convento de Cristo 81.jpg",
}

# Transparent pictures: shown on a white card.
LIGHT = {"Cores primárias"}
