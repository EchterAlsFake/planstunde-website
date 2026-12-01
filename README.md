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

The planned address is `planstunde.echteralsfake.me`. The [hosting overview](docs/hosting.md) explains how the site fits the existing infrastructure and what needs verification before launch. The current build is a design preview. Its legal texts are marked as drafts and its pages request exclusion from search indexing.

The website, logo and screenshots are covered by the [GNU Affero General Public License, version 3 or later](LICENSE). The landing-page layout and legal navigation draw on the Porn Fetch site. The icon and demo screenshots come from the Planstunde app.
