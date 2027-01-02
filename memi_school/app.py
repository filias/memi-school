"""memi escola - os anos de escolaridade em Portugal, em imagens."""

import os

from memi_engine import MemiConfig, create_app

# Import providers to register them
import memi_school.providers  # noqa: F401
from memi_school.descriptions import DESCRIPTIONS

config = MemiConfig(
    html_lang="pt",
    # Details panel beside the card on reveal: the Wikipedia intro, in Portuguese.
    layout="enriched",
    wikipedia_lang="pt",
    title="memi escola",
    subtitle="estuda com imagens",
    description=(
        "Quiz de imagens grátis para estudar o 7.º ano: Português, Inglês, "
        "Francês, "
        "História, Geografia, Ciências Naturais, Físico-Química, Matemática, "
        "Educação Visual, Educação Física, TIC e Cidadania, tema a tema. Sem conta."
    ),
    home_title="memi escola — estuda o 7.º ano com imagens",
    category_title="{category} — quiz de imagens | {title}",
    category_description="{category}: {count} cartas para adivinhar de memória. {description}",
    category_intro="{count} cartas nesta categoria. Olha para cada imagem e tenta dizer o que é antes de revelares a resposta.",
    category_descriptions=DESCRIPTIONS,
    # Chalkboard green.
    favicon_color="#2E7D4F",
    sponsor_url="https://github.com/sponsors/filias",
    sponsor_text="apoiar",
    related_sites=[
        {"name": "memi.games", "url": "https://memi.games"},
        {"name": "memi world", "url": "https://world.memi.games"},
        {"name": "memi portugal", "url": "https://pt.memi.games"},
        {"name": "memi lisboa", "url": "https://lx.memi.games"},
        {"name": "memi slovensko", "url": "https://sk.memi.games"},
        {"name": "memi united states", "url": "https://us.memi.games"},
        {"name": "memi pyrenees", "url": "https://py.memi.games"},
        {"name": "memi kraków", "url": "https://kr.memi.games"},
        {"name": "memi romania", "url": "https://ro.memi.games"},
    ],
    label_related_sites="outros jogos memi",
    about_html="""
        <p>memi escola é um jogo de memória para estudar os anos de
        escolaridade com imagens: cada disciplina é uma categoria e cada
        tema das <em>Aprendizagens Essenciais</em> um filtro, para rever só
        o que estás a dar.</p>

        <h2>Como jogar</h2>
        <p>Escolhe um ano e uma disciplina, olha para a imagem e tenta
        dizer o que é antes de revelar a resposta. Ao revelar, aparece um
        resumo da Wikipédia; <em>saber mais</em> abre o artigo todo. Sem
        contas, sem pontuação, sem limite de tempo.</p>

        <h2>Partilha e desafia os amigos</h2>
        <p>Qualquer carta pode ser enviada a alguém: o botão de partilhar está
        mesmo ao lado da pergunta.</p>
        <ul>
            <li><strong>desafiar um amigo:</strong> envia a carta sem a resposta.
            Quem a recebe vê a imagem e a pergunta e tem de adivinhar antes de a
            revelar &mdash; ideal para uma carta que te deixou a pensar, ou uma
            em que apostas que não vão acertar.</li>
            <li><strong>partilhar a resposta:</strong> depois de revelar, envia a
            carta com a resposta, para passares a alguém o que acabaste de
            aprender.</li>
        </ul>
        <p>O link abre diretamente nessa carta, com a imagem na pré-visualização
        do WhatsApp, do Signal e afins. Sem registo de nenhum dos lados.</p>

        <h2>Porque funciona</h2>
        <p>Tentar lembrar antes de ver a resposta (a <em>recordação
        ativa</em>) fixa melhor do que reler, e as imagens lembram-se
        melhor do que as palavras. Sessões curtas e frequentes funcionam
        melhor do que uma longa na véspera do teste.</p>
    """,
    label_theme="tema",
    label_about="sobre",
    label_report="reportar",
    label_reported="reportado",
    label_clues_on="pistas: sim",
    label_clues_off="pistas: não",
    label_show_letter="mostrar letra",
    label_pick_category="escolhe uma categoria",
    label_loading="a carregar...",
    label_all_done="tudo feito! clica para recomeçar",
    label_click_to_reveal="clica na imagem para revelar a resposta",
    label_click_for_new="clica novamente para outra",
    label_back="voltar a jogar",
    label_more="saber mais",
    label_all="todos",
    label_contents="o que há nesta categoria",
    label_open_map="abrir mapa",
    label_listen="ouvir",
    label_share="partilhar",
    label_clues_tip="mostra as letras da resposta, uma de cada vez",
    label_report_tip="algo errado nesta carta? avisa-nos",
    label_link_copied="ligação copiada",
    label_ask_friend="desafiar um amigo",
    label_share_answer="partilhar a resposta",
    label_card_copied="cartão copiado",
    label_what_is_it="o que é?",
    label_card_count="{count} de {total} cartas",
    label_card_total="{total} cartas",
    label_card_progress="carta {seen} de {count}",
    # Keys carry the year ("7ano:historia-7") so every subject keeps one
    # address, /historia-7, whatever the other years hold; the menu says it
    # plainly.
    category_labels={
        "7ano": "7.º ano",
        "8ano": "8.º ano",
        "historia-7": "história",
        "ciencias-naturais-7": "ciências naturais",
        "matematica-7": "matemática",
        "geografia-7": "geografia",
        "fisico-quimica-7": "físico-química",
        "educacao-visual-7": "educação visual",
        "portugues-7": "português",
        "ingles-7": "inglês",
        "frances-7": "francês",
        "educacao-fisica-7": "educação física",
        "tic-7": "TIC",
        "cidadania-7": "cidadania",
    },
)

instance_static = os.path.join(os.path.dirname(__file__), "..", "static")
app = create_app(config, instance_static=instance_static)

if __name__ == "__main__":
    app.run(debug=True, port=8094)
