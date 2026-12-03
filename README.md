# Planstunde website

German and English landing pages for Planstunde, an independent app for students whose schools use All4Schools. The app supports timetables and absences. The site shows real app screenshots with fictional school data in the selected language.

## Local preview

With [uv](https://docs.astral.sh/uv/) installed, run these commands from the repository root.

~~~sh
uv run --locked python build.py
uv run --locked python -m http.server 8765 --bind 127.0.0.1 --directory dist
~~~

Open [the German preview](http://127.0.0.1:8765/) or [the English preview](http://127.0.0.1:8765/en/). The language switcher also works on the imprint, privacy policy and terms pages.

Edit the copy in the two language files under [content](content/) and rebuild. The output in `dist/` is plain HTML, CSS and images. Run the checks with `uv run --locked python -m unittest discover -s tests`.

## Hosting and legal review

The public address is [planstunde.echteralsfake.me](https://planstunde.echteralsfake.me/). The [hosting overview](docs/hosting.md) describes the static site and the app endpoints that share its hostname. The build produces a sitemap, robots.txt, and German and English pages with canonical and alternate-language links.

The website, Planstunde logo and app screenshots are covered by the [GNU Affero General Public License, version 3 or later](LICENSE). The landing-page layout and legal navigation draw on the Porn Fetch site. The icon and demo screenshots come from the Planstunde app.

The GitHub Invertocat marks belong to GitHub, Inc. The header uses the official black and white assets to link to the public app repository. [GitHub logo assets and usage guidelines](https://brand.github.com/foundations/logo)
