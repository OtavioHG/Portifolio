![Portfólio OtavioHG](docs/assets/portfolio-banner.png)

# OtavioHG · Portfólio de engenharia

Portfólio bilíngue com explorador por competência, páginas de projeto, evidências técnicas e um mapa das relações planejadas do ecossistema.

[Read in English](README.md) · [Perfil GitHub](https://github.com/OtavioHG)

## Build e visualização

Execute `PYTHONDONTWRITEBYTECODE=1 python3 tools/build.py` na raiz. O HTML gerado e os ativos são versionados para GitHub Pages. Abra `index.html` diretamente ou use `python3 -m http.server 8000 --bind 127.0.0.1`.

O navegador carrega HTML, CSS e JavaScript locais. A navegação e a troca de idioma usam links estáticos. JavaScript habilita filtros, busca e preferência de tema. O português começa na raiz, e o inglês em `en/`.

## Arquitetura

```mermaid
flowchart LR
    C["Conteúdo bilíngue revisado"]
    B["Gerador estático em Python"]
    G["HTML e ativos no GitHub Pages"]
    U["Navegador: busca, filtro e tema"]
    C --> B --> G --> U
```

## Validação e escopo

O relatório de validação registra as verificações executadas. As funcionalidades, as limitações e o estágio de cada projeto são apresentados nas páginas de detalhes. NEXUS CORE e REA aparecem como trabalho futuro.

O site está preparado para GitHub Pages. Verifique o branch e o diretório de publicação antes de alterar o deploy.
