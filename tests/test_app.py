"""memi escola: every card has a picture source, and the pages load."""

import os
import pathlib

os.environ.setdefault("MEMI_WARM_UP", "0")

import pytest
from memi_engine import registry

from memi_school.app import app
from memi_school.categories import (
    ciencias7,
    cidadania7,
    fisica7,
    fisicoquimica7,
    frances7,
    geografia7,
    historia7,
    ingles7,
    matematica7,
    portugues7,
    tic7,
    visual7,
)

SUBJECTS = [
    historia7, ciencias7, matematica7, geografia7, fisicoquimica7, visual7,
    portugues7, ingles7, frances7, fisica7, tic7, cidadania7,
]
STATIC = pathlib.Path(__file__).resolve().parent.parent / "static"


@pytest.mark.parametrize("module", SUBJECTS, ids=lambda m: m.__name__)
def test_every_card_has_a_known_theme(module):
    for item, (theme, tag, article) in module.CARDS.items():
        assert theme in module.THEMES, item
        assert tag and article, item
    for item in getattr(module, "FILES", {}):
        assert item in module.CARDS, item


def test_drawn_cards_are_drawn():
    for item in [*matematica7.FORMULAS, *matematica7.DRAWN]:
        assert item in matematica7.CARDS, item
        path = STATIC / matematica7.drawn_image(item).removeprefix("/static/")
        assert path.exists(), f"{item}: run scripts/draw_matematica.py"


def test_categories_and_pages():
    keys = set(registry.get_all())
    assert {"7ano:historia-7", "7ano:ciencias-naturais-7", "7ano:matematica-7"} <= keys
    client = app.test_client()
    assert client.get("/").status_code == 200
    for slug in (
        "historia-7",
        "ciencias-naturais-7",
        "matematica-7",
        "geografia-7",
        "fisico-quimica-7",
        "educacao-visual-7",
        "portugues-7",
        "ingles-7",
        "frances-7",
        "educacao-fisica-7",
        "tic-7",
    ):
        assert client.get(f"/{slug}").status_code == 200, slug


def test_a_drawn_card_needs_no_network():
    card = registry.get("7ano:matematica-7").get_image("Relação de Euler")
    assert card["image"] == "/static/img/matematica/relacao-de-euler.svg"
    assert card["url"].startswith("https://pt.wikipedia.org/wiki/")


def test_a_transparent_card_asks_for_a_light_card(monkeypatch):
    from memi_engine import images

    monkeypatch.setattr(
        images, "get_commons_file_image", lambda f: {"image": "http://x/qr.svg"}
    )
    card = registry.get("7ano:tic-7").get_image("Código QR")
    assert card["light_bg"] is True
    assert card["url"] == "https://pt.wikipedia.org/wiki/C%C3%B3digo_QR"
