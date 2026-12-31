"""One category per subject and year, from its card list in categories/."""

from urllib.parse import quote

from memi_engine import CategoryProvider, images, register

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


class SubjectProvider(CategoryProvider):
    """A subject's cards: ``module.CARDS`` maps each answer to its theme, tag
    and Wikipedia article; ``module.FILES`` picks a Commons picture where the
    article's own won't do. The themes are the category's filter.

    Optional: ``module.WIKI_LANG`` (default ``"pt"``), the Wikipedia the
    articles are in (Inglês and Francês read theirs), and ``module.QUESTION``,
    what the card asks (default "o que é?"; authors ask "quem é?").
    """

    override_name = True
    tag_style = "plain"
    map_zoom = None

    def __init__(self, key: str, module):
        self.key = key
        self.module = module
        # Drawn cards (formulas, figures) are dark ink on nothing: a white card.
        self.light_bg = hasattr(module, "drawn_image")
        self.lang = getattr(module, "WIKI_LANG", "pt")
        self.question = getattr(module, "QUESTION", None)
        self.items = list(module.CARDS)
        by_theme: dict[str, list[str]] = {}
        for item, (theme, _tag, _article) in module.CARDS.items():
            by_theme.setdefault(module.THEMES[theme], []).append(item)
        self.filters = {"tema": by_theme}
        super().__init__()

    def _article(self, item: str) -> str:
        return self.module.CARDS[item][2]

    def _article_url(self, item: str) -> str:
        slug = quote(self._article(item).replace(" ", "_"))
        return f"https://{self.lang}.wikipedia.org/wiki/{slug}"

    def get_image(self, item):
        article = self._article(item)
        drawn = getattr(self.module, "drawn_image", lambda _: None)(item)
        if drawn:
            return {"name": item, "image": drawn, "url": self._article_url(item)}
        filename = getattr(self.module, "FILES", {}).get(item)
        if not filename:
            found = images.find_wikipedia_image(article, self.lang)
        else:
            found = images.get_commons_file_image(filename)
            if found:
                # "Saber mais" and the details panel: the article, not the file.
                found = {**found, "url": self._article_url(item)}
        if found and item in getattr(self.module, "LIGHT", ()):
            # A transparent picture with black in it (a QR code, the Olympic
            # rings): a white card, or the black vanishes into the dark one.
            found = {**found, "light_bg": True}
        return found

    def get_details(self, item):
        if self.lang == "pt":
            return super().get_details(item)
        # Inglês, Francês: the article in that language itself. The engine
        # would hand over its Portuguese edition (the game's language), and
        # reading it in English or French is the point.
        article = images.get_wikipedia_article(self._article(item), self.lang)
        if not article or not article["intro"]:
            return None
        return {"text": article["intro"]}

    def get_tag(self, item):
        return self.module.CARDS[item][1]


register(SubjectProvider("7ano:historia-7", historia7))
register(SubjectProvider("7ano:ciencias-naturais-7", ciencias7))
register(SubjectProvider("7ano:matematica-7", matematica7))
register(SubjectProvider("7ano:geografia-7", geografia7))
register(SubjectProvider("7ano:fisico-quimica-7", fisicoquimica7))
register(SubjectProvider("7ano:educacao-visual-7", visual7))
register(SubjectProvider("7ano:portugues-7", portugues7))
register(SubjectProvider("7ano:ingles-7", ingles7))
register(SubjectProvider("7ano:frances-7", frances7))
register(SubjectProvider("7ano:educacao-fisica-7", fisica7))
register(SubjectProvider("7ano:tic-7", tic7))
register(SubjectProvider("7ano:cidadania-7", cidadania7))
