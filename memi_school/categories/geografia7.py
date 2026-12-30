"""Geografia, 7.º ano: A Terra, estudos e representações; Meio Natural.

Same shape as historia7: answer -> (theme, tag, Portuguese Wikipedia article).
"""

THEMES = {
    "representacoes": "representar a Terra",
    "climas": "climas e biomas",
    "relevo": "relevo e rios do mundo",
    "litoral": "litoral",
    "acao": "ação humana no território",
}

CARDS = {
    # A Terra: estudos e representações
    "Globo terrestre": ("representacoes", "representação da Terra", "Globo terrestre"),
    "Planisfério": ("representacoes", "mapa do mundo", "Planisfério"),
    "Projeção de Mercator": ("representacoes", "projeção cartográfica", "Projeção de Mercator"),
    "Projeção de Peters": ("representacoes", "projeção cartográfica", "Projeção de Gall-Peters"),
    "Rosa dos ventos": ("representacoes", "orientação", "Rosa dos ventos"),
    "Bússola": ("representacoes", "orientação", "Bússola"),
    "Coordenadas geográficas": ("representacoes", "latitude e longitude", "Coordenadas geográficas"),
    "Equador": ("representacoes", "paralelo 0°", "Linha do equador"),
    "Meridiano de Greenwich": ("representacoes", "meridiano 0°", "Meridiano de Greenwich"),
    "Mapa topográfico": ("representacoes", "curvas de nível", "Mapa topográfico"),
    "Imagem de satélite": ("representacoes", "deteção remota", "Imagem de satélite"),
    "GPS": ("representacoes", "localização", "Sistema de posicionamento global"),
    # Climas e biomas
    "Floresta equatorial": ("climas", "clima equatorial", "Floresta equatorial"),
    "Savana": ("climas", "clima tropical", "Savana"),
    "Deserto quente": ("climas", "clima desértico", "Deserto"),
    "Montado": ("climas", "clima mediterrâneo, Portugal", "Montado"),
    "Floresta temperada": ("climas", "clima temperado", "Floresta temperada decídua"),
    "Estepe": ("climas", "clima continental", "Estepe"),
    "Taiga": ("climas", "clima frio", "Taiga"),
    "Tundra": ("climas", "clima polar", "Tundra"),
    "Glaciar": ("climas", "clima polar e de montanha", "Glaciar"),
    "Estação meteorológica": ("climas", "estado do tempo", "Estação meteorológica"),
    # Relevo e rios do mundo
    "Himalaias": ("relevo", "Ásia", "Himalaia"),
    "Andes": ("relevo", "América do Sul", "Cordilheira dos Andes"),
    "Alpes": ("relevo", "Europa", "Alpes"),
    "Montanhas Rochosas": ("relevo", "América do Norte", "Montanhas Rochosas"),
    "Monte Evereste": ("relevo", "8849 m", "Monte Everest"),
    "Serra da Estrela": ("relevo", "Portugal, 1993 m", "Serra da Estrela"),
    "Planalto": ("relevo", "forma de relevo", "Planalto"),
    "Planície": ("relevo", "forma de relevo", "Planície"),
    "Vale em U": ("relevo", "vale glaciar", "Vale glaciar"),
    "Rio Amazonas": ("relevo", "América do Sul", "Rio Amazonas"),
    "Rio Nilo": ("relevo", "África", "Rio Nilo"),
    "Rio Mississípi": ("relevo", "América do Norte", "Rio Mississippi"),
    "Rio Danúbio": ("relevo", "Europa", "Rio Danúbio"),
    "Rio Tejo": ("relevo", "Península Ibérica", "Rio Tejo"),
    "Rio Douro": ("relevo", "Península Ibérica", "Rio Douro"),
    # Litoral
    "Praia": ("litoral", "litoral baixo", "Praia"),
    "Ria Formosa": ("litoral", "Algarve", "Ria Formosa"),
    "Tômbolo": ("litoral", "forma do litoral", "Tômbolo"),
    "Cabo da Roca": ("litoral", "ponto mais ocidental da Europa", "Cabo da Roca"),
    "Esporão": ("litoral", "proteção da costa", "Esporão (engenharia)"),
    # Ação humana no território
    "Desflorestação": ("acao", "Amazónia", "Desflorestação"),
    "Mar de Aral": ("acao", "Ásia Central", "Mar de Aral"),
    "Barragem do Alqueva": ("acao", "Guadiana", "Barragem do Alqueva"),
    "Erosão costeira": ("acao", "litoral", "Erosão costeira"),
    "Incêndio florestal": ("acao", "floresta", "Incêndio florestal"),
}

# Where the article's picture names the answer, shows something else, or is
# missing: a Commons file instead.
FILES = {
    "Projeção de Mercator": "Mercator projection Square.JPG",
    "Projeção de Peters": "Gall–Peters projection SW.jpg",
    "Meridiano de Greenwich": "Greenwich observatory laser.jpg",
    "Savana": "Tarangire-Natpark800600.jpg",
    "Tundra": "Greenland scoresby-sydkapp2 hg.jpg",
    "Montado": "Dehesa de encinas en invierno.jpg",
    "Floresta temperada": "Primeval beech forest, Badínsky prales.jpg",
    "Incêndio florestal": "The Rim Fire in the Stanislaus National Forest near in California began on Aug. 17, 2013-0004.jpg",
}
