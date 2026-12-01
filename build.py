"""Render the bilingual Planstunde preview into dist/."""

from pathlib import Path
import shutil
import tomllib

from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape

ROOT = Path(__file__).resolve().parent
ROUTES = {
    "home": {"de": "/", "en": "/en/"},
    "imprint": {"de": "/impressum/", "en": "/en/imprint/"},
    "privacy": {"de": "/datenschutz/", "en": "/en/privacy/"},
    "terms": {"de": "/nutzungsbedingungen/", "en": "/en/terms/"},
}


def read_content(name: str) -> dict:
    return tomllib.loads((ROOT / "content" / f"{name}.toml").read_text(encoding="utf-8"))


def build(output: Path) -> None:
    env = Environment(
        loader=FileSystemLoader(ROOT / "templates"),
        autoescape=select_autoescape(("html",)),
        undefined=StrictUndefined,
        trim_blocks=True,
        lstrip_blocks=True,
    )
    provider = read_content("provider")
    pages = {}
    for locale, alternate in (("de", "en"), ("en", "de")):
        content = read_content(locale)
        for key in ROUTES:
            path = ROUTES[key][locale]
            template = env.get_template("home.html" if key == "home" else "legal.html")
            pages[path] = template.render(
                lang=locale,
                alternate=alternate,
                locale_routes={language: ROUTES[key][language] for language in (locale, alternate)},
                routes={name: translations[locale] for name, translations in ROUTES.items()},
                content=content,
                page=content[key],
                key=key,
                provider=provider,
            )

    if output.exists():
        shutil.rmtree(output)
    shutil.copytree(ROOT / "assets", output / "assets")
    for path, html in pages.items():
        page = output / path.lstrip("/") / "index.html"
        page.parent.mkdir(parents=True, exist_ok=True)
        page.write_text(html, encoding="utf-8")


if __name__ == "__main__":
    build(ROOT / "dist")
    print("Built the Planstunde preview in dist/")
