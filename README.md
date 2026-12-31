# memi escola

A picture quiz for studying the Portuguese school years, at
[escola.memi.games](https://escola.memi.games). Built on
[memi-engine](https://github.com/filias/memi-engine).

Each year is a top category and each subject a category under it
(*7.º ano › História*). The subject's themes, from the DGE's *Aprendizagens
Essenciais* (as in setimo/oitavo), are its filter, so a student can revise just
the theme they're on.

## Subjects

- **7.º ano**: Português, Inglês, Francês, História, Geografia, Ciências Naturais,
  Físico-Química, Matemática, Educação Visual, Educação Física, TIC,
  Cidadania e Desenvolvimento.

Each subject is one module in `memi_school/categories/`:

- `THEMES`: the filter's themes.
- `CARDS`: answer → (theme, tag, Portuguese Wikipedia article). The picture and
  the details come from the article.
- `FILES`: a Commons file to show instead, where the article's picture gives
  the answer away, shows something else or is missing.
- Optional: `WIKI_LANG` (Inglês and Francês read their own Wikipedia), `QUESTION` (authors
  ask "quem é?"), `LIGHT` (transparent pictures shown on a white card).

Matemática's formulas and figures are drawn locally:

    uv run --with matplotlib python scripts/draw_matematica.py

Check every new card's picture by eye before publishing it.

## Running

    uv sync
    MEMI_WARM_UP=0 uv run python -m memi_school.app   # http://localhost:8094
    uv run pytest

## Deployment

On the memi server, once: `WEBHOOK_SECRET=... bash deploy/setup.sh` (service on
port 8094, deploy webhook on 9018, Caddy block for escola.memi.games). After
that every push to main deploys.
