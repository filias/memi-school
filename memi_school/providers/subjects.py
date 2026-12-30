"""One category per subject and year, from its card list in categories/."""

from urllib.parse import quote

from memi_engine import CategoryProvider, images, register

from memi_school.categories import historia7

WHO_OR_WHAT = "o que é?"


class SubjectProvider(CategoryProvider):
    """A subject's cards: ``module.CARDS`` maps each answer to its theme, tag
    and Portuguese Wikipedia article; ``module.FILES`` picks a Commons picture
    where the article's own won't do. The themes are the category's filter."""

    override_name = True
    tag_style = "plain"
    map_zoom = None

    def __init__(self, key: str, module):
        self.key = key
        self.module = module
        self.items = list(module.CARDS)
        by_theme: dict[str, list[str]] = {}
        for item, (theme, _tag, _article) in module.CARDS.items():
            by_theme.setdefault(module.THEMES[theme], []).append(item)
        self.filters = {"tema": by_theme}
        super().__init__()

    def _article(self, item: str) -> str:
        return self.module.CARDS[item][2]

    def get_image(self, item):
        article = self._article(item)
        filename = getattr(self.module, "FILES", {}).get(item)
        if not filename:
            return images.find_wikipedia_image(article, "pt")
        found = images.get_commons_file_image(filename)
        if found:
            # "Saber mais" and the details panel: the article, not the file.
            slug = quote(article.replace(" ", "_"))
            found["url"] = f"https://pt.wikipedia.org/wiki/{slug}"
        return found

    def get_tag(self, item):
        return self.module.CARDS[item][1]


register(SubjectProvider("7ano:historia-7", historia7))
