"""Ciências Naturais, 7.º ano: Terra em transformação.

The year is geology: the minerals and rocks it names, the landscapes water,
wind and the Earth's inside make, volcanoes and fossils. Same shape as
historia7: answer -> (theme, tag, Portuguese Wikipedia article).
"""

THEMES = {
    "minerais": "minerais",
    "sedimentares": "rochas sedimentares e dinâmica externa",
    "magmaticas": "rochas magmáticas e metamórficas",
    "tectonica": "tectónica de placas e deformações",
    "vulcanismo": "vulcanismo e sismos",
    "fosseis": "fósseis e história da Terra",
}

CARDS = {
    # Minerais (the six the syllabus names, and two common ones)
    "Quartzo": ("minerais", "mineral", "Quartzo"),
    "Feldspato": ("minerais", "mineral", "Feldspato"),
    "Biotite": ("minerais", "mica negra", "Biotita"),
    "Moscovite": ("minerais", "mica branca", "Muscovita"),
    "Calcite": ("minerais", "mineral", "Calcita"),
    "Olivina": ("minerais", "mineral", "Olivina"),
    "Gesso": ("minerais", "mineral", "Gipsita"),
    "Halite": ("minerais", "sal-gema", "Halita"),
    # Rochas sedimentares e dinâmica externa
    "Arenito": ("sedimentares", "rocha detrítica", "Arenito"),
    "Argilito": ("sedimentares", "rocha detrítica", "Argilito"),
    "Conglomerado": ("sedimentares", "rocha detrítica", "Conglomerado (geologia)"),
    "Calcário": ("sedimentares", "rocha quimiogénica", "Calcário"),
    "Carvão": ("sedimentares", "rocha biogénica", "Carvão mineral"),
    "Estalactite": ("sedimentares", "ação da água", "Estalactite"),
    "Gruta": ("sedimentares", "ação da água", "Caverna"),
    "Meandro": ("sedimentares", "curso de água", "Meandro"),
    "Delta": ("sedimentares", "foz de um rio", "Delta (geografia)"),
    "Duna": ("sedimentares", "ação do vento", "Duna"),
    "Arriba": ("sedimentares", "ação do mar", "Falésia"),
    "Estratos": ("sedimentares", "camadas de sedimentos", "Estratigrafia"),
    # Rochas magmáticas e metamórficas
    "Granito": ("magmaticas", "rocha magmática plutónica", "Granito"),
    "Basalto": ("magmaticas", "rocha magmática vulcânica", "Basalto"),
    "Disjunção prismática": ("magmaticas", "basalto em colunas", "Disjunção colunar"),
    "Xisto": ("magmaticas", "rocha metamórfica", "Xisto"),
    "Mármore": ("magmaticas", "rocha metamórfica", "Mármore"),
    "Quartzito": ("magmaticas", "rocha metamórfica", "Quartzito"),
    "Ardósia": ("magmaticas", "rocha metamórfica", "Ardósia"),
    # Tectónica de placas e deformações
    "Pangeia": ("tectonica", "deriva continental", "Pangeia"),
    "Alfred Wegener": ("tectonica", "deriva continental, 1912", "Alfred Wegener"),
    "Placas tectónicas": ("tectonica", "tectónica de placas", "Tectónica de placas"),
    "Dorsal médio-atlântica": ("tectonica", "fundo oceânico", "Dorsal Mesoatlântica"),
    "Dobra": ("tectonica", "deformação dúctil", "Dobra (geologia)"),
    "Falha": ("tectonica", "deformação frágil", "Falha geológica"),
    "Himalaias": ("tectonica", "cadeia montanhosa", "Himalaia"),
    # Vulcanismo e sismos
    "Vulcão": ("vulcanismo", "vulcanismo principal", "Vulcão"),
    "Lava": ("vulcanismo", "vulcanismo principal", "Lava"),
    "Cratera": ("vulcanismo", "edifício vulcânico", "Cratera vulcânica"),
    "Caldeira": ("vulcanismo", "edifício vulcânico", "Caldeira (geologia)"),
    "Vulcão dos Capelinhos": ("vulcanismo", "Faial, 1957–58", "Vulcão dos Capelinhos"),
    "Montanha do Pico": ("vulcanismo", "Açores", "Montanha do Pico"),
    "Géiser": ("vulcanismo", "vulcanismo secundário", "Gêiser"),
    "Fumarola": ("vulcanismo", "vulcanismo secundário", "Fumarola"),
    "Sismógrafo": ("vulcanismo", "sismos", "Sismógrafo"),
    "Sismo de Lisboa de 1755": ("vulcanismo", "1 de novembro de 1755", "Sismo de Lisboa de 1755"),
    # Fósseis e história da Terra
    "Amonite": ("fosseis", "fóssil, Mesozoico", "Ammonoidea"),
    "Trilobite": ("fosseis", "fóssil, Paleozoico", "Trilobita"),
    "Âmbar": ("fosseis", "fossilização", "Âmbar"),
    "Pegadas de dinossauro": (
        "fosseis", "icnofóssil, Serra de Aire",
        "Monumento Natural das Pegadas dos Dinossáurios da Serra de Aire",
    ),
    "Archaeopteryx": ("fosseis", "fóssil, Jurássico", "Archaeopteryx"),
    "Lourinhanossauro": ("fosseis", "dinossauro português", "Lourinhanosaurus"),
    "Mamute-lanoso": ("fosseis", "Cenozoico", "Mamute-lanoso"),
}

# Where the article's own picture gives the answer away (a labelled map),
# shows something else, or is missing.
FILES = {
    "Amonite": "Pleuroceras solare, Little Switzerland, Bavaria, Germany.jpg",
    "Estratos": "Quebrada de Cafayate, Salta (Argentina).jpg",
    "Meandro": "Nowitna river.jpg",
    "Fumarola": "Sol de Mañana 2018.jpg",
    "Sismo de Lisboa de 1755": "1755 Lisbon earthquake.jpg",
    "Pegadas de dinossauro": (
        "JialingpusYuechiensis(Ichnite)-PaleozoologicalMuseumOfChina-May23-08.jpg"
    ),
}
