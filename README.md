# va7.dev — Portfolio

Source code for **[www.va7.dev](https://www.va7.dev)** — the personal portfolio, project case studies, and technical articles of Vishal Aidasani.

Built with **Flask** (Jinja templates) and **Tailwind CSS**, with a PWA manifest/service worker and RSS feed.

## Structure

```text
app.py              Flask routes (home, projects, case studies, articles, RSS, redirects)
templates/          Jinja templates, including per-project case studies
static/             Styles, scripts, images, resume PDF, manifest, robots/sitemap
articles/           Article sources
scripts/            Helper scripts (OG images, project icons, image processing, SEO audit)
```

## Run locally

```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1     # Windows PowerShell
pip install -r requirements.txt   # or: uv sync
python app.py                    # http://127.0.0.1:5000
```

## Pages

- `/` — home
- `/projects` — project index
- `/projects/lawprix`, `/projects/stayora`, `/projects/nexus` — case studies
- `/articles` — technical articles and RSS at `/feed.xml`
- `/links` — social links

## Links

- **Live site:** https://www.va7.dev
- **Contact:** vishal@va7.dev
