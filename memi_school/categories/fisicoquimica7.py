"""Físico-Química, 7.º ano: Espaço, Materiais e Energia.

Same shape as historia7: answer -> (theme, tag, Portuguese Wikipedia article).
"""

THEMES = {
    "universo": "o Universo",
    "sistema-solar": "sistema solar, Terra e Lua",
    "laboratorio": "material de laboratório",
    "misturas": "misturas e transformações",
    "energia": "fontes de energia",
}

CARDS = {
    # O Universo
    "Via Láctea": ("universo", "a nossa galáxia", "Via Láctea"),
    "Galáxia de Andrómeda": ("universo", "galáxia espiral", "Galáxia de Andrômeda"),
    "Nebulosa": ("universo", "berçário de estrelas", "Nebulosa"),
    "Enxame de estrelas": ("universo", "Plêiades", "Plêiades"),
    "Ursa Maior": ("universo", "constelação", "Ursa Maior"),
    "Cometa": ("universo", "corpo celeste", "Cometa"),
    "Telescópio Espacial Hubble": ("universo", "observar o Universo", "Telescópio espacial Hubble"),
    "Estação Espacial Internacional": ("universo", "em órbita da Terra", "Estação Espacial Internacional"),
    "Galileu Galilei": ("universo", "1564–1642", "Galileu Galilei"),
    # Sistema solar, Terra e Lua
    "Sol": ("sistema-solar", "estrela", "Sol"),
    "Mercúrio": ("sistema-solar", "planeta rochoso", "Mercúrio (planeta)"),
    "Vénus": ("sistema-solar", "planeta rochoso", "Vênus (planeta)"),
    "Terra": ("sistema-solar", "planeta rochoso", "Terra"),
    "Marte": ("sistema-solar", "planeta rochoso", "Marte (planeta)"),
    "Júpiter": ("sistema-solar", "planeta gasoso", "Júpiter (planeta)"),
    "Saturno": ("sistema-solar", "planeta gasoso", "Saturno (planeta)"),
    "Úrano": ("sistema-solar", "planeta gasoso", "Urano (planeta)"),
    "Neptuno": ("sistema-solar", "planeta gasoso", "Netuno (planeta)"),
    "Lua": ("sistema-solar", "satélite natural", "Lua"),
    "Eclipse solar": ("sistema-solar", "sistema Sol-Terra-Lua", "Eclipse solar"),
    "Eclipse lunar": ("sistema-solar", "sistema Sol-Terra-Lua", "Eclipse lunar"),
    "Asteroide": ("sistema-solar", "corpo celeste", "Asteroide"),
    # Material de laboratório
    "Gobelé": ("laboratorio", "material de vidro", "Béquer"),
    "Erlenmeyer": ("laboratorio", "material de vidro", "Erlenmeyer"),
    "Proveta": ("laboratorio", "medir volumes", "Proveta"),
    "Balão volumétrico": ("laboratorio", "medir volumes", "Balão volumétrico"),
    "Tubo de ensaio": ("laboratorio", "material de vidro", "Tubo de ensaio"),
    "Bico de Bunsen": ("laboratorio", "aquecimento", "Bico de Bunsen"),
    "Almofariz": ("laboratorio", "triturar", "Almofariz"),
    "Ampola de decantação": ("laboratorio", "separar líquidos", "Funil de separação"),
    "Termómetro": ("laboratorio", "medir temperaturas", "Termômetro"),
    # Misturas e transformações
    "Filtração": ("misturas", "separar sólido de líquido", "Filtração"),
    "Destilação": ("misturas", "separar por ebulição", "Destilação"),
    "Cromatografia": ("misturas", "separar corantes", "Cromatografia"),
    "Cristalização": ("misturas", "salinas", "Salina"),
    "Separação magnética": ("misturas", "separar com um íman", "Separação magnética"),
    "Ebulição": ("misturas", "mudança de estado", "Ebulição"),
    "Fusão": ("misturas", "mudança de estado", "Fusão (física)"),
    "Combustão": ("misturas", "transformação química", "Combustão"),
    "Ferrugem": ("misturas", "transformação química", "Ferrugem"),
    # Fontes de energia
    "Painel solar fotovoltaico": ("energia", "renovável", "Painel solar fotovoltaico"),
    "Aerogerador": ("energia", "renovável", "Aerogerador"),
    "Barragem hidroelétrica": ("energia", "renovável", "Usina hidrelétrica"),
    "Energia geotérmica": ("energia", "renovável", "Energia geotérmica"),
    "Central termoelétrica": ("energia", "não renovável", "Central termelétrica"),
    "Petróleo": ("energia", "não renovável", "Petróleo"),
    "Central nuclear": ("energia", "não renovável", "Usina nuclear"),
}

# Where the article's picture names the answer, shows something else, or is
# missing: a Commons file instead.
FILES = {
    "Erlenmeyer": "250 mL Erlenmeyer flask.jpg",
    "Estação Espacial Internacional": "The station pictured from the SpaceX Crew Dragon 5.jpg",
    "Eclipse lunar": "Lunar eclipse 04-15-2014 by R Jay GaBany.jpg",
    "Cromatografia": "Chromatography tank.png",
    "Proveta": "Different types of graduated cylinder- 10ml, 25ml, 50ml and 100 ml graduated cylinder.jpg",
    "Energia geotérmica": "Krafla geothermal power station wiki.jpg",
    "Aerogerador": "Windmills D1-D4 (Thornton Bank).jpg",
    "Barragem hidroelétrica": "ThreeGorgesDam-China2009.jpg",
}
