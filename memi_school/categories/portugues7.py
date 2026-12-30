"""Português, 7.º ano: the authors behind the poems, narratives and plays read.

The syllabus asks for poems by eight authors, two narratives and a play from
writers in Portuguese: these are the faces. answer -> (theme, tag, Portuguese
Wikipedia article).
"""

QUESTION = "quem é?"

THEMES = {
    "classicos": "clássicos, até ao séc. XVIII",
    "xix": "século XIX",
    "xx": "século XX",
    "juvenil": "literatura para jovens",
    "mundo": "a língua portuguesa no mundo",
}

CARDS = {
    # Clássicos
    "Luís de Camões": ("classicos", "poeta, Os Lusíadas", "Luís de Camões"),
    "Gil Vicente": ("classicos", "dramaturgo, Auto da Barca do Inferno", "Gil Vicente"),
    "Padre António Vieira": ("classicos", "Sermão de Santo António aos Peixes", "António Vieira"),
    "Bocage": ("classicos", "poeta, 1765–1805", "Manuel Maria Barbosa du Bocage"),
    # Século XIX
    "Almeida Garrett": ("xix", "Frei Luís de Sousa", "Almeida Garrett"),
    "Alexandre Herculano": ("xix", "romancista e historiador", "Alexandre Herculano"),
    "Camilo Castelo Branco": ("xix", "Amor de Perdição", "Camilo Castelo Branco"),
    "Eça de Queirós": ("xix", "Os Maias", "Eça de Queirós"),
    "Antero de Quental": ("xix", "poeta, Sonetos", "Antero de Quental"),
    "Cesário Verde": ("xix", "poeta, O Sentimento dum Ocidental", "Cesário Verde"),
    "Júlio Dinis": ("xix", "As Pupilas do Senhor Reitor", "Júlio Dinis"),
    # Século XX
    "Fernando Pessoa": ("xx", "poeta, Mensagem", "Fernando Pessoa"),
    "Florbela Espanca": ("xx", "poetisa, 1894–1930", "Florbela Espanca"),
    "Mário de Sá-Carneiro": ("xx", "poeta, Orpheu", "Mário de Sá-Carneiro"),
    "Aquilino Ribeiro": ("xx", "romancista, 1885–1963", "Aquilino Ribeiro"),
    "Miguel Torga": ("xx", "Bichos", "Miguel Torga"),
    "Sophia de Mello Breyner Andresen": ("xx", "poetisa, A Menina do Mar", "Sophia de Mello Breyner Andresen"),
    "Eugénio de Andrade": ("xx", "poeta, 1923–2005", "Eugénio de Andrade"),
    "José Saramago": ("xx", "Nobel da Literatura, 1998", "José Saramago"),
    # Literatura para jovens
    "Alice Vieira": ("juvenil", "Rosa, Minha Irmã Rosa", "Alice Vieira"),
    "Luísa Ducla Soares": ("juvenil", "escritora para jovens", "Luísa Ducla Soares"),
    "Ana Maria Magalhães": ("juvenil", "Uma Aventura… (com Isabel Alçada)", "Ana Maria Magalhães"),
    # A língua portuguesa no mundo
    "Machado de Assis": ("mundo", "Brasil, Dom Casmurro", "Machado de Assis"),
    "Cecília Meireles": ("mundo", "Brasil, poetisa", "Cecília Meireles"),
    "Carlos Drummond de Andrade": ("mundo", "Brasil, poeta", "Carlos Drummond de Andrade"),
    "Jorge Amado": ("mundo", "Brasil, romancista", "Jorge Amado"),
    "Mia Couto": ("mundo", "Moçambique, romancista", "Mia Couto"),
    "José Eduardo Agualusa": ("mundo", "Angola, romancista", "José Eduardo Agualusa"),
    "Pepetela": ("mundo", "Angola, romancista", "Pepetela"),
}

# Where the article's picture names the answer, shows something else, or is
# missing: a Commons file instead.
FILES = {
    "Luís de Camões": "EstatuaCamoesLisboa.JPG",
    "Gil Vicente": "Imagem158 Gil Vicente, escrevendo. Sepia.jpg",
}
