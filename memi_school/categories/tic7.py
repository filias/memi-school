"""TIC, 7.º ano: the computer and its parts, networks, safety, creating.

Same shape as historia7: answer -> (theme, tag, Portuguese Wikipedia article).
"""

THEMES = {
    "computador": "o computador",
    "redes": "redes e internet",
    "seguranca": "segurança digital",
    "criar": "criar e programar",
}

CARDS = {
    # O computador
    "Processador": ("computador", "CPU", "Unidade central de processamento"),
    "Placa-mãe": ("computador", "hardware", "Placa-mãe"),
    "Memória RAM": ("computador", "hardware", "Memória de acesso aleatório"),
    "Disco rígido": ("computador", "armazenamento", "Disco rígido"),
    "SSD": ("computador", "armazenamento", "Unidade de estado sólido"),
    "Pen USB": ("computador", "armazenamento", "Pen drive"),
    "Teclado": ("computador", "periférico de entrada", "Teclado (informática)"),
    "Rato": ("computador", "periférico de entrada", "Mouse"),
    "Monitor": ("computador", "periférico de saída", "Monitor de vídeo"),
    "Impressora": ("computador", "periférico de saída", "Impressora"),
    "Webcam": ("computador", "periférico de entrada", "Webcam"),
    "Ficha USB": ("computador", "ligação", "Universal Serial Bus"),
    "Computador portátil": ("computador", "computador", "Computador portátil"),
    "Tablet": ("computador", "dispositivo móvel", "Tablet"),
    "ENIAC": ("computador", "um dos primeiros computadores, 1945", "ENIAC"),
    # Redes e internet
    "Router": ("redes", "rede", "Roteador"),
    "Cabo de rede": ("redes", "rede com fios", "Cabo de par trançado"),
    "Fibra ótica": ("redes", "rede", "Fibra óptica"),
    "Centro de dados": ("redes", "servidores", "Centro de processamento de dados"),
    "Cabo submarino": ("redes", "internet entre continentes", "Cabo submarino"),
    "Tim Berners-Lee": ("redes", "inventou a World Wide Web", "Tim Berners-Lee"),
    # Segurança digital
    "Código QR": ("seguranca", "ligação escondida num código", "Código QR"),
    "Impressão digital": ("seguranca", "autenticação", "Impressão digital"),
    "Licença Creative Commons": ("seguranca", "direitos de autor", "Creative Commons"),
    # Criar e programar
    "Scratch": ("criar", "programação por blocos", "Scratch"),
    "Micro:bit": ("criar", "placa programável", "Micro Bit"),
    "Arduino": ("criar", "placa programável", "Arduino"),
    "Robô": ("criar", "robótica", "Robô"),
    "Impressora 3D": ("criar", "modelação 3D", "Impressão 3D"),
    "Drone": ("criar", "captar imagem", "Veículo aéreo não tripulado"),
    "Ada Lovelace": ("criar", "primeira programadora, 1815–1852", "Ada Lovelace"),
    "Alan Turing": ("criar", "pai da computação, 1912–1954", "Alan Turing"),
}

# Where the article's picture names the answer, shows something else, or is
# missing: a Commons file instead.
FILES = {
    "Disco rígido": "ST3320620AS.jpg",
    "Cabo de rede": "Ethernet connector.webp",
    "Código QR": "QR code for mobile English Wikipedia.svg",
    "Licença Creative Commons": "Cc.logo.circle.svg",
}

# Transparent pictures: shown on a white card.
LIGHT = {"Código QR", "Licença Creative Commons"}
