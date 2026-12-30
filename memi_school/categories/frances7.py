"""Francês, 7.º ano (LE II, first year): name it in French.

Like ingles7: the answers and the details (French Wikipedia) are in French,
the tags in Portuguese as a hint. Vocabulary answers carry their article
(le, la, les), which is part of learning the word.
answer -> (theme, tag, French Wikipedia article).
"""

WIKI_LANG = "fr"
QUESTION = "qu'est-ce que c'est ?"

THEMES = {
    "france": "la France",
    "francophonie": "la francophonie",
    "manger": "manger et boire",
    "ecole": "l'école et la maison",
    "fetes": "fêtes et loisirs",
}

CARDS = {
    # La France
    "La tour Eiffel": ("france", "Paris", "Tour Eiffel"),
    "L'Arc de triomphe": ("france", "Paris", "Arc de triomphe de l'Étoile"),
    "Notre-Dame de Paris": ("france", "Paris", "Cathédrale Notre-Dame de Paris"),
    "Le Louvre": ("france", "Paris, museu", "Musée du Louvre"),
    "Le Sacré-Cœur": ("france", "Paris, Montmartre", "Basilique du Sacré-Cœur de Montmartre"),
    "Le Mont-Saint-Michel": ("france", "Normandia", "Mont-Saint-Michel"),
    "Le château de Versailles": ("france", "perto de Paris", "Château de Versailles"),
    "Le pont du Gard": ("france", "aqueduto romano, sul de França", "Pont du Gard"),
    "Le drapeau français": ("france", "bleu, blanc, rouge", "Drapeau de la France"),
    "Marianne": ("france", "símbolo da República", "Marianne"),
    "Le TGV": ("france", "comboio de alta velocidade", "TGV"),
    "Le métro de Paris": ("france", "transporte", "Métro de Paris"),
    "La Seine": ("france", "rio de Paris", "Seine"),
    "Le mont Blanc": ("france", "Alpes, 4805 m", "Mont Blanc"),
    # La francophonie
    "Québec": ("francophonie", "Canadá", "Québec (ville)"),
    "Bruxelles": ("francophonie", "Bélgica", "Bruxelles"),
    "Genève": ("francophonie", "Suíça", "Genève"),
    # Manger et boire
    "La baguette": ("manger", "pão", "Baguette (pain)"),
    "Le croissant": ("manger", "pequeno-almoço", "Croissant (viennoiserie)"),
    "Le pain au chocolat": ("manger", "pequeno-almoço", "Pain au chocolat"),
    "La crêpe": ("manger", "doce ou salgada", "Crêpe"),
    "Le macaron": ("manger", "doce", "Macaron"),
    "Le camembert": ("manger", "queijo da Normandia", "Camembert (fromage)"),
    "La quiche lorraine": ("manger", "tarte salgada", "Quiche lorraine"),
    "La ratatouille": ("manger", "legumes da Provença", "Ratatouille"),
    "Le croque-monsieur": ("manger", "tosta", "Croque-monsieur"),
    "La pomme": ("manger", "fruta", "Pomme"),
    "La fraise": ("manger", "fruta", "Fraise"),
    "Le chocolat chaud": ("manger", "bebida", "Chocolat chaud"),
    "La boulangerie": ("manger", "loja", "Boulangerie"),
    # L'école et la maison
    "Le cartable": ("ecole", "material escolar", "Cartable"),
    "La trousse": ("ecole", "material escolar", "Trousse à crayons"),
    "Le crayon": ("ecole", "material escolar", "Crayon"),
    "Les ciseaux": ("ecole", "material escolar", "Ciseaux"),
    "Le tableau noir": ("ecole", "sala de aula", "Tableau noir"),
    "Le lit": ("ecole", "mobília", "Lit (mobilier)"),
    "La chaise": ("ecole", "mobília", "Chaise"),
    "Le frigo": ("ecole", "cozinha", "Réfrigérateur"),
    "La fenêtre": ("ecole", "casa", "Fenêtre"),
    # Fêtes et loisirs
    "Le 14 Juillet": ("fetes", "festa nacional", "Fête nationale française"),
    "La galette des rois": ("fetes", "Dia de Reis", "Galette des rois"),
    "Le maillot jaune": ("fetes", "Tour de France", "Maillot jaune"),
    "La pétanque": ("fetes", "jogo", "Pétanque"),
    "Astérix": ("fetes", "banda desenhada", "Astérix"),
    "Le vélo": ("fetes", "desporto e transporte", "Bicyclette"),
}

# Where the article's picture names the answer, shows something else, or is
# missing: a Commons file instead.
FILES = {
    "Bruxelles": "Grand Place Bruselas 2.jpg",
    "La baguette": "Baguettes, Paris, France - panoramio.jpg",
    "Le lit": "2008-04-12 Freilichtmuseum Detmold (11).jpg",
    "Le maillot jaune": "Gele Trui Cancellara 2015 - voorkant.jpg",
}
