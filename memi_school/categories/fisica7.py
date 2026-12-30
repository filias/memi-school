"""Educação Física, 7.º ano: the subareas the syllabus names, and the Olympics.

Same shape as historia7: answer -> (theme, tag, Portuguese Wikipedia article).
"""

THEMES = {
    "coletivos": "jogos desportivos coletivos",
    "ginastica": "ginástica",
    "atletismo": "atletismo",
    "outras": "raquetes, combate, natação e outras",
    "olimpicos": "jogos olímpicos",
}

CARDS = {
    # Jogos desportivos coletivos
    "Futebol": ("coletivos", "jogo coletivo", "Futebol"),
    "Basquetebol": ("coletivos", "jogo coletivo", "Basquetebol"),
    "Voleibol": ("coletivos", "jogo coletivo", "Voleibol"),
    "Andebol": ("coletivos", "jogo coletivo", "Andebol"),
    "Râguebi": ("coletivos", "jogo coletivo", "Rugby"),
    "Hóquei em patins": ("coletivos", "jogo coletivo", "Hóquei em patins"),
    "Corfebol": ("coletivos", "jogo coletivo misto", "Corfebol"),
    # Ginástica
    "Trave olímpica": ("ginastica", "aparelho", "Trave olímpica"),
    "Barras assimétricas": ("ginastica", "aparelho", "Barras assimétricas"),
    "Barras paralelas": ("ginastica", "aparelho", "Barras paralelas"),
    "Cavalo com arções": ("ginastica", "aparelho", "Cavalo com alças"),
    "Argolas": ("ginastica", "aparelho", "Argolas (ginástica)"),
    "Mesa de saltos": ("ginastica", "aparelho", "Salto sobre a mesa"),
    "Minitrampolim": ("ginastica", "aparelho", "Trampolim (ginástica)"),
    "Ginástica rítmica": ("ginastica", "com fita, arco, bola…", "Ginástica rítmica"),
    "Pino": ("ginastica", "destreza de solo", "Parada de mão"),
    # Atletismo
    "Salto em altura": ("atletismo", "salto", "Salto em altura"),
    "Salto em comprimento": ("atletismo", "salto", "Salto em distância"),
    "Salto com vara": ("atletismo", "salto", "Salto com vara"),
    "Triplo salto": ("atletismo", "salto", "Salto triplo"),
    "Lançamento do peso": ("atletismo", "lançamento", "Arremesso de peso"),
    "Lançamento do dardo": ("atletismo", "lançamento", "Lançamento de dardo"),
    "Lançamento do disco": ("atletismo", "lançamento", "Lançamento de disco"),
    "Corrida de barreiras": ("atletismo", "corrida", "Corrida com barreiras"),
    "Marcha atlética": ("atletismo", "marcha", "Marcha atlética"),
    "Maratona": ("atletismo", "corrida, 42,195 km", "Maratona"),
    # Raquetes, combate, natação e outras
    "Badminton": ("outras", "jogo de raquetes", "Badminton"),
    "Ténis": ("outras", "jogo de raquetes", "Tênis"),
    "Ténis de mesa": ("outras", "jogo de raquetes", "Tênis de mesa"),
    "Judo": ("outras", "desporto de combate", "Judô"),
    "Luta": ("outras", "desporto de combate", "Luta olímpica"),
    "Natação": ("outras", "desporto aquático", "Natação"),
    "Orientação": ("outras", "mapa e bússola", "Orientação (desporto)"),
    "Escalada": ("outras", "atividade de exploração da natureza", "Escalada"),
    "Patinagem": ("outras", "patins", "Patinação"),
    "Canoagem": ("outras", "desporto náutico", "Canoagem"),
    # Jogos olímpicos
    "Anéis olímpicos": ("olimpicos", "símbolo", "Símbolos olímpicos"),
    "Tocha olímpica": ("olimpicos", "chama olímpica", "Tocha olímpica"),
    "Olímpia": ("olimpicos", "Grécia, onde tudo começou", "Olímpia"),
    "Pierre de Coubertin": ("olimpicos", "fundador dos Jogos modernos", "Pierre de Coubertin"),
    "Jogos Paralímpicos": ("olimpicos", "desporto adaptado", "Jogos Paralímpicos"),
    "Boccia": ("olimpicos", "modalidade paralímpica", "Bocha paralímpica"),
    "Rosa Mota": ("olimpicos", "ouro na maratona, Seul 1988", "Rosa Mota"),
    "Carlos Lopes": ("olimpicos", "ouro na maratona, Los Angeles 1984", "Carlos Lopes (atleta)"),
}

# Where the article's picture names the answer, shows something else, or is
# missing: a Commons file instead.
FILES = {
    "Badminton": "Olympics 2012 Mixed Doubles Final.jpg",
    "Luta": "Sole of a Wrestler (8111420340).jpg",
    "Patinagem": "Patineur à Douala 17.jpg",
    "Anéis olímpicos": "Olympic rings without rims.svg",
    "Boccia": "Paralympics Beijing 2008 286.JPG",
}

# Transparent pictures: shown on a white card.
LIGHT = {"Anéis olímpicos", "Jogos Paralímpicos"}
