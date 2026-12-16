![OtavioHG portfolio](docs/assets/portfolio-banner.png)

# OtavioHG · Engineering portfolio

Bilingual engineering portfolio with a skills explorer, detailed project pages, technical evidence and a view of planned ecosystem relationships.

[Leia em português](README.pt-BR.md) · [GitHub profile](https://github.com/OtavioHG)

## Build and preview

Run `PYTHONDONTWRITEBYTECODE=1 python3 tools/build.py` from the repository root. The generated HTML and assets are committed for GitHub Pages. Open `index.html` directly, or serve the tree with `python3 -m http.server 8000 --bind 127.0.0.1`.

The browser loads HTML, CSS and JavaScript from the repository. Navigation and language switching are static links. JavaScript adds filtering, search and local theme preference. Portuguese starts at the root and English starts at `en/`.

## Architecture

```mermaid
flowchart LR
    C["Reviewed bilingual content"]
    B["Python static generator"]
    G["GitHub Pages HTML and assets"]
    U["Browser: search, filters and theme"]
    C --> B --> G --> U
```

## Validation and scope

Use the portfolio validation report for observed checks. Runtime features and project statuses are linked to their respective repositories. NEXUS CORE and REA are presented as future work.

The website assets and code are staged for GitHub Pages. Confirm the Pages branch and source directory in repository settings before changing deployment.
