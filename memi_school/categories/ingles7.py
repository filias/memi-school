"""Inglês, 7.º ano: the intercultural topics, in English.

The answers are English and so are the details (English Wikipedia): naming
things in English is the exercise. Tags are in Portuguese, as a hint.
answer -> (theme, tag, English Wikipedia article).
"""

WIKI_LANG = "en"
QUESTION = "what is it?"

THEMES = {
    "uk": "the United Kingdom",
    "usa": "the United States",
    "festivities": "festivities",
    "housing": "types of housing",
    "school": "school and leisure",
}

CARDS = {
    # The United Kingdom (and Great Britain)
    "Union Jack": ("uk", "bandeira do Reino Unido", "Union Jack"),
    "England": ("uk", "bandeira, nação do Reino Unido", "Flag of England"),
    "Scotland": ("uk", "bandeira, nação do Reino Unido", "Flag of Scotland"),
    "Wales": ("uk", "bandeira, nação do Reino Unido", "Flag of Wales"),
    "Northern Ireland": ("uk", "nação do Reino Unido", "Northern Ireland"),
    "Big Ben": ("uk", "Londres", "Big Ben"),
    "Tower Bridge": ("uk", "Londres", "Tower Bridge"),
    "Buckingham Palace": ("uk", "Londres", "Buckingham Palace"),
    "Stonehenge": ("uk", "Inglaterra", "Stonehenge"),
    "Edinburgh Castle": ("uk", "Escócia", "Edinburgh Castle"),
    "Double-decker bus": ("uk", "transporte em Londres", "Double-decker bus"),
    "Red telephone box": ("uk", "Reino Unido", "Red telephone box"),
    # The United States
    "Statue of Liberty": ("usa", "Nova Iorque", "Statue of Liberty"),
    "White House": ("usa", "Washington, D.C.", "White House"),
    "Golden Gate Bridge": ("usa", "São Francisco", "Golden Gate Bridge"),
    "Grand Canyon": ("usa", "Arizona", "Grand Canyon"),
    "Mount Rushmore": ("usa", "Dakota do Sul", "Mount Rushmore"),
    "Times Square": ("usa", "Nova Iorque", "Times Square"),
    "Yellow cab": ("usa", "táxi de Nova Iorque", "Taxicabs of New York City"),
    "School bus": ("usa", "transporte escolar", "School bus"),
    # Festivities
    "Halloween": ("festivities", "31 de outubro", "Jack-o'-lantern"),
    "Thanksgiving": ("festivities", "Estados Unidos, novembro", "Thanksgiving (United States)"),
    "Christmas cracker": ("festivities", "Natal britânico", "Christmas cracker"),
    "Easter egg hunt": ("festivities", "Páscoa", "Egg hunt"),
    "Fourth of July fireworks": ("festivities", "Dia da Independência, EUA", "Independence Day (United States)"),
    "St Patrick's Day": ("festivities", "Irlanda, 17 de março", "Saint Patrick's Day"),
    # Types of housing
    "Detached house": ("housing", "moradia isolada", "Detached house"),
    "Cottage": ("housing", "casa de campo", "Cottage"),
    "Block of flats": ("housing", "prédio de apartamentos", "Apartment"),
    "Skyscraper": ("housing", "arranha-céus", "Skyscraper"),
    "Houseboat": ("housing", "casa-barco", "Houseboat"),
    "Log cabin": ("housing", "cabana de madeira", "Log cabin"),
    "Igloo": ("housing", "iglu", "Igloo"),
    # School and leisure
    "Cricket": ("school", "desporto britânico", "Cricket"),
    "Rugby": ("school", "desporto", "Rugby union"),
    "Baseball": ("school", "desporto americano", "Baseball"),
    "American football": ("school", "desporto americano", "American football"),
    "School uniform": ("school", "escola britânica", "School uniform"),
    "Afternoon tea": ("school", "tradição britânica", "Afternoon tea"),
    "Fish and chips": ("school", "comida britânica", "Fish and chips"),
}

FILES: dict[str, str] = {}
