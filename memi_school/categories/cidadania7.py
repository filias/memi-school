"""Cidadania e Desenvolvimento, 7.º ano: the domains of the Estratégia
Nacional de Educação para a Cidadania that a picture can show.

Same shape as historia7: answer -> (theme, tag, Portuguese Wikipedia article).
"""

THEMES = {
    "direitos": "direitos humanos",
    "igualdade": "igualdade e inclusão",
    "democracia": "instituições e democracia",
    "mundo": "Europa e o mundo",
    "ambiente": "desenvolvimento sustentável",
    "saude": "saúde",
    "seguranca": "segurança e risco",
    "dinheiro": "literacia financeira",
}

CARDS = {
    # Direitos humanos
    "Declaração Universal dos Direitos Humanos": (
        "direitos", "ONU, 1948", "Declaração Universal dos Direitos Humanos"),
    "Nelson Mandela": ("direitos", "lutou contra o apartheid", "Nelson Mandela"),
    "Martin Luther King": ("direitos", "direitos civis, EUA", "Martin Luther King Jr."),
    "Rosa Parks": ("direitos", "não cedeu o lugar no autocarro, 1955", "Rosa Parks"),
    "Mahatma Gandhi": ("direitos", "resistência não violenta", "Mahatma Gandhi"),
    "Malala Yousafzai": ("direitos", "direito à educação, Nobel da Paz", "Malala Yousafzai"),
    "Aristides de Sousa Mendes": (
        "direitos", "salvou refugiados em 1940", "Aristides de Sousa Mendes"),
    "Revolução dos Cravos": (
        "direitos", "25 de Abril de 1974", "Revolução de 25 de Abril de 1974"),
    "Queda do Muro de Berlim": ("direitos", "1989", "Queda do Muro de Berlim"),
    "Cruz Vermelha": (
        "direitos", "ajuda humanitária",
        "Movimento Internacional da Cruz Vermelha e do Crescente Vermelho"),
    # Igualdade e inclusão
    "Carolina Beatriz Ângelo": (
        "igualdade", "primeira mulher a votar em Portugal, 1911", "Carolina Beatriz Ângelo"),
    "Maria de Lourdes Pintasilgo": (
        "igualdade", "primeira-ministra, 1979", "Maria de Lourdes Pintasilgo"),
    "Sufragistas": ("igualdade", "o voto das mulheres", "Sufragismo"),
    "Emmeline Pankhurst": ("igualdade", "sufragista inglesa", "Emmeline Pankhurst"),
    "Braille": ("igualdade", "ler com os dedos", "Braille"),
    "Cadeira de rodas": ("igualdade", "acessibilidade", "Cadeira de rodas"),
    "Cão-guia": ("igualdade", "acessibilidade", "Cão-guia"),
    # Instituições e democracia
    "Assembleia da República": ("democracia", "o parlamento", "Palácio de São Bento"),
    "Palácio de Belém": ("democracia", "o Presidente da República", "Palácio de Belém"),
    "Bandeira de Portugal": ("democracia", "símbolo nacional", "Bandeira de Portugal"),
    "Brasão de armas de Portugal": (
        "democracia", "símbolo nacional", "Brasão de armas de Portugal"),
    "Urna de voto": ("democracia", "eleições", "Urna eleitoral"),
    "Paços do Concelho": ("democracia", "o poder local", "Paços do Concelho de Lisboa"),
    # Europa e o mundo
    "Bandeira da Europa": ("mundo", "União Europeia", "Bandeira da Europa"),
    "Parlamento Europeu": ("mundo", "Estrasburgo", "Parlamento Europeu"),
    "Sede das Nações Unidas": ("mundo", "Nova Iorque", "Sede das Nações Unidas"),
    "Bandeira das Nações Unidas": ("mundo", "ONU", "Bandeira das Nações Unidas"),
    "António Guterres": ("mundo", "secretário-geral da ONU", "António Guterres"),
    # Desenvolvimento sustentável
    "Painel solar": ("ambiente", "energia renovável", "Painel solar"),
    "Parque eólico": ("ambiente", "energia renovável", "Parque eólico"),
    "Ecoponto": ("ambiente", "separar o lixo", "Ecoponto"),
    "Símbolo da reciclagem": ("ambiente", "reciclar", "Símbolo da reciclagem"),
    "Compostagem": ("ambiente", "reaproveitar", "Compostagem"),
    "Poluição por plástico": ("ambiente", "oceanos", "Poluição por plástico"),
    "Desflorestação": ("ambiente", "florestas", "Desmatamento"),
    "Greta Thunberg": ("ambiente", "ativista do clima", "Greta Thunberg"),
    "Carro elétrico": ("ambiente", "mobilidade", "Carro elétrico"),
    # Saúde
    "Roda dos alimentos": ("saude", "alimentação saudável", "Roda dos alimentos"),
    "Vacina": ("saude", "prevenção", "Vacina"),
    "Lavar as mãos": ("saude", "higiene", "Lavagem das mãos"),
    "Escova de dentes": ("saude", "higiene oral", "Escova de dentes"),
    # Segurança e risco
    "Passadeira": ("seguranca", "segurança rodoviária", "Faixa de pedestres"),
    "Semáforo": ("seguranca", "segurança rodoviária", "Semáforo"),
    "Cinto de segurança": ("seguranca", "segurança rodoviária", "Cinto de segurança"),
    "Capacete": ("seguranca", "andar de bicicleta", "Capacete"),
    "Rotunda": ("seguranca", "segurança rodoviária", "Rotunda"),
    "Extintor": ("seguranca", "incêndios", "Extintor de incêndio"),
    "Desfibrilhador": ("seguranca", "primeiros socorros", "Desfibrilhador"),
    "Posição lateral de segurança": (
        "seguranca", "primeiros socorros", "Posição lateral de segurança"),
    "Incêndio florestal": ("seguranca", "proteção civil", "Incêndio florestal"),
    "Bombeiros": ("seguranca", "proteção civil", "Bombeiro"),
    # Literacia financeira
    "Mealheiro": ("dinheiro", "poupar", "Porquinho-mealheiro"),
    "Caixa multibanco": ("dinheiro", "levantar dinheiro", "Caixa automático"),
    "Código de barras": ("dinheiro", "consumo", "Código de barras"),
    "Banco de Portugal": ("dinheiro", "banco central", "Banco de Portugal"),
}

# Where the article's picture shows something else or is missing: a Commons
# file instead.
FILES = {
    "Assembleia da República": "Palacio de Sao Bento.jpg",
    "Capacete": "Bicycle Helmet 0085.jpg",
    "Desfibrilhador": "AED machine medisource.jpg",
    "Rotunda": "MLD-Rotunda.JPG",
    "Incêndio florestal": "Burnout ops on Mangum Fire McCall Smokejumpers.jpg",
    "Mealheiro": "Sparschwein Haspa02.jpg",
}

# Transparent pictures: shown on a white card.
LIGHT = {"Símbolo da reciclagem", "Código de barras"}
