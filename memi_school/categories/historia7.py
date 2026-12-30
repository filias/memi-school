"""História, 7.º ano: the four themes of the DGE's Aprendizagens Essenciais.

Each card is something to see that stands for a subtopic: an object, a
building, a work, a person. ``CARDS`` maps the answer to its theme, its tag
(when and where) and the Portuguese Wikipedia article its picture and
details come from. ``FILES`` names a Commons picture where the article's own
would give the answer away or doesn't show the thing.
"""

THEMES = {
    "recoletoras": "das recoletoras às primeiras civilizações",
    "mediterraneo": "a herança do Mediterrâneo antigo",
    "cristandade": "Cristandade e islão",
    "portugal": "Portugal, séculos XII a XIV",
}

# answer: (theme, tag, Portuguese Wikipedia article)
CARDS = {
    # Das sociedades recoletoras às primeiras civilizações
    "Biface": ("recoletoras", "Paleolítico", "Biface"),
    "Gruta de Lascaux": ("recoletoras", "Paleolítico, França", "Gruta de Lascaux"),
    "Gravuras do Vale do Côa": (
        "recoletoras", "Paleolítico, Portugal", "Arte rupestre do Vale do Côa"
    ),
    "Cromeleque dos Almendres": (
        "recoletoras", "Neolítico, Évora", "Cromeleque dos Almendres"
    ),
    "Anta": ("recoletoras", "Neolítico", "Dólmen"),
    "Menir": ("recoletoras", "Neolítico", "Menir"),
    "Zigurate de Ur": ("recoletoras", "Mesopotâmia", "Zigurate de Ur"),
    "Código de Hamurabi": ("recoletoras", "Mesopotâmia, c. 1750 a.C.", "Código de Hamurabi"),
    "Escrita cuneiforme": ("recoletoras", "Mesopotâmia", "Escrita cuneiforme"),
    "Pirâmides de Gizé": ("recoletoras", "Egito, c. 2500 a.C.", "Pirâmides de Gizé"),
    "Grande Esfinge de Gizé": ("recoletoras", "Egito", "Grande Esfinge de Gizé"),
    "Pedra de Roseta": ("recoletoras", "Egito, 196 a.C.", "Pedra de Roseta"),
    "Máscara de Tutancámon": (
        "recoletoras", "Egito, c. 1323 a.C.", "Máscara mortuária de Tutancâmon"
    ),
    "Papiro": ("recoletoras", "Egito", "Papiro"),
    # A herança do Mediterrâneo antigo
    "Pártenon": ("mediterraneo", "Atenas, séc. V a.C.", "Partenon"),
    "Acrópole de Atenas": ("mediterraneo", "Atenas", "Acrópole de Atenas"),
    "Teatro de Epidauro": ("mediterraneo", "Grécia, séc. IV a.C.", "Teatro de Epidauro"),
    "Discóbolo": ("mediterraneo", "Míron, séc. V a.C.", "Discóbolo"),
    "Péricles": ("mediterraneo", "Atenas, c. 495–429 a.C.", "Péricles"),
    "Ordem dórica": ("mediterraneo", "arquitetura grega", "Ordem dórica"),
    "Ordem jónica": ("mediterraneo", "arquitetura grega", "Ordem jônica"),
    "Ordem coríntia": ("mediterraneo", "arquitetura grega", "Ordem coríntia"),
    "Ânfora": ("mediterraneo", "Grécia e Roma", "Ânfora"),
    "Coliseu": ("mediterraneo", "Roma, séc. I", "Coliseu"),
    "Panteão de Roma": ("mediterraneo", "Roma, séc. II", "Panteão (Roma)"),
    "Fórum Romano": ("mediterraneo", "Roma", "Fórum Romano"),
    "Aqueduto de Segóvia": ("mediterraneo", "Hispânia romana", "Aqueduto de Segóvia"),
    "Templo romano de Évora": ("mediterraneo", "Lusitânia romana", "Templo romano de Évora"),
    "Ruínas de Conímbriga": ("mediterraneo", "Lusitânia romana", "Conímbriga"),
    "Augusto de Prima Porta": ("mediterraneo", "Roma, séc. I", "Augusto de Prima Porta"),
    "Mosaico romano": ("mediterraneo", "arte romana", "Mosaico romano"),
    # A formação da Cristandade Ocidental e a expansão islâmica
    "Catacumbas de Roma": ("cristandade", "primeiros cristãos", "Catacumbas de Roma"),
    "Cristograma": ("cristandade", "símbolo cristão", "Cristograma"),
    "Basílica de Santa Sofia": (
        "cristandade", "Constantinopla, séc. VI", "Basílica de Santa Sofia"
    ),
    "Carlos Magno": ("cristandade", "imperador, 742–814", "Carlos Magno"),
    "Iluminura": ("cristandade", "mosteiros medievais", "Iluminura"),
    "Mosteiro de Cluny": ("cristandade", "França, séc. X", "Abadia de Cluny"),
    "Caaba": ("cristandade", "Meca", "Caaba"),
    "Mesquita de Córdova": ("cristandade", "al-Andalus, séc. VIII–X", "Mesquita-Catedral de Córdova"),
    "Alhambra": ("cristandade", "Granada, séc. XIII–XIV", "Alhambra"),
    "Astrolábio": ("cristandade", "ciência muçulmana", "Astrolábio"),
    "Castelo medieval": ("cristandade", "feudalismo", "Castelo"),
    # Portugal no contexto europeu dos séculos XII a XIV
    "D. Afonso Henriques": ("portugal", "1.º rei de Portugal", "Afonso I de Portugal"),
    "Castelo de Guimarães": ("portugal", "séc. X–XII", "Castelo de Guimarães"),
    "Sé de Lisboa": ("portugal", "românico, séc. XII", "Sé de Lisboa"),
    "Sé Velha de Coimbra": ("portugal", "românico, séc. XII", "Sé Velha de Coimbra"),
    "Mosteiro de Alcobaça": ("portugal", "gótico, séc. XII–XIII", "Mosteiro de Alcobaça"),
    "D. Dinis": ("portugal", "rei, 1261–1325", "Dinis I de Portugal"),
    "Pelourinho": ("portugal", "poder concelhio", "Pelourinho"),
    "Foral": ("portugal", "carta de um concelho", "Foral"),
    "Cancioneiro da Ajuda": ("portugal", "poesia trovadoresca", "Cancioneiro da Ajuda"),
    "Peste Negra": ("portugal", "1348", "Peste negra"),
    "D. João I": ("portugal", "rei, 1357–1433", "João I de Portugal"),
    "Nuno Álvares Pereira": ("portugal", "condestável, 1360–1431", "Nuno Álvares Pereira"),
    "Batalha de Aljubarrota": ("portugal", "1385", "Batalha de Aljubarrota"),
    "Mosteiro da Batalha": ("portugal", "gótico, 1386", "Mosteiro da Batalha"),
}

FILES = {
    # The article's is an extract drawn as an SVG, black on nothing.
    "Escrita cuneiforme": "Xerxes Cuneiform Van.JPG",
    # The chi-rho, as Constantine's soldiers bore it.
    "Cristograma": "Simple Labarum2.svg",
    # A Portuguese one, not the article's engraving of a punishment.
    "Pelourinho": "Pelourinho de Lisboa.jpg",
    # The article's engraving has his name printed under it.
    "Nuno Álvares Pereira": "Condestavel-1554.jpg",
}

