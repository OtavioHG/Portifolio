#!/usr/bin/env python3
"""Build the GitHub Pages tree from reviewed bilingual content using the standard library."""

from html import escape as h
from pathlib import Path
import posixpath
from xml.etree.ElementTree import Element, SubElement, tostring

from content import GH, JOURNEY, LABS, ORIGIN, PROJECTS, SKILLS

ROOT = Path(__file__).resolve().parents[1]
PRIMARY = ("alphascope", "engrenagem-studio", "wdte", "trilinks", "network-studies", "portfolio")
FUTURE = ("nexus-core", "rea")

UI = {
    "skip": ("Pular para conteúdo", "Skip to content"),
    "nav": ("Navegação principal", "Main navigation"),
    "home": ("Início", "Home"),
    "projects": ("Projetos", "Projects"),
    "labs": ("Laboratórios", "Study labs"),
    "ecosystem": ("Ecossistema", "Ecosystem"),
    "contact": ("Contato", "Contact"),
    "theme": ("Tema claro", "Light theme"),
    "theme_system": ("Tema do sistema", "System theme"),
    "role": ("Engenharia de software · IA aplicada", "Software engineering · Applied AI"),
    "hero_a": ("Engenharia de software", "Software engineering"),
    "hero_b": ("e inteligência aplicada.", "and applied intelligence."),
    "hero_desc": ("Desenvolvo sistemas que conectam software, dados e IA. Explore a arquitetura, as evidências e o estado real de cada projeto.",
                  "I build systems that connect software, data and AI. Explore the architecture, evidence and current status of each project."),
    "explore": ("Explorar projetos", "Explore projects"),
    "explorer": ("Explorador de projetos", "Project explorer"),
    "explorer_desc": ("Filtre por competência para ver onde cada técnica aparece na prática.", "Filter by skill to see where each technique shows up in practice."),
    "filter": ("Competência", "Skill"),
    "all": ("Todas as competências", "All skills"),
    "search": ("Buscar projeto", "Search projects"),
    "reset": ("Limpar filtros", "Clear filters"),
    "no_results": ("Nenhum projeto corresponde aos filtros.", "No projects match the filters."),
    "result": ("projetos encontrados", "projects found"),
    "one_result": ("projeto encontrado", "project found"),
    "details": ("Ver projeto", "View project"),
    "about": ("Sobre", "About"),
    "about_desc": ("Meu trabalho de estudo e desenvolvimento vai de modelagem de dados e aplicações web a sistemas de IA com contexto persistente. Organizo o portfólio para facilitar a revisão do código, das decisões técnicas e dos limites de cada projeto.",
                   "My engineering work spans data modelling and web applications through AI systems with persistent context. The portfolio makes code, design decisions and project limitations easy to review."),
    "journey": ("Jornada de aprendizado", "Learning journey"),
    "ecosystem_desc": ("Os projetos atuais funcionam de forma independente. O mapa mostra onde uma infraestrutura compartilhada poderia entrar no futuro.",
                       "The current projects operate independently. The map shows where shared infrastructure might fit in the future."),
    "current": ("Existente · execução independente", "Existing · standalone execution"),
    "experimental": ("Experimental · sem integração verificada", "Experimental · no verified integration"),
    "planned": ("Planejado · ligação opcional", "Planned · optional connection"),
    "lab_desc": ("Três coleções independentes, preparadas para revisão privada. Os links apontam para exemplos públicos nas origens.",
                 "Three independent collections prepared for private review. Links point to public examples in the source repositories."),
    "contact_title": ("Converse comigo no GitHub", "Find me on GitHub"),
    "contact_desc": ("Acompanhe os projetos públicos e o trabalho em andamento no perfil OtavioHG.", "Follow the public projects and work in progress on the OtavioHG profile."),
    "back": ("Voltar aos projetos", "Back to projects"),
    "problem": ("Problema e abordagem", "Problem and approach"),
    "architecture": ("Arquitetura", "Architecture"),
    "concept": ("Fluxo planejado", "Planned flow"),
    "skills": ("Competências demonstradas", "Demonstrated skills"),
    "research": ("Áreas de pesquisa", "Research areas"),
    "technologies": ("Tecnologias verificadas", "Verified technologies"),
    "evidence": ("Evidências e limitações", "Evidence and limitations"),
    "footer": ("Portfólio de engenharia de software", "Software engineering portfolio"),
}


def choice(pair, lang):
    return pair[lang]


def t(key, lang):
    return choice(UI[key],lang)


def local_path(lang, slug=None):
    prefix = "en/" if lang else ""
    return f"{prefix}projects/{slug}/index.html" if slug else f"{prefix}index.html"


def relative(current, target):
    return posixpath.relpath(target, posixpath.dirname(current) or ".")


def external(url, label):
    return f'<a class="external" href="{h(url, quote=True)}">{h(label)} <span aria-hidden="true">↗</span></a>'


def header(lang, here, slug):
    home = relative(here, local_path(lang))
    other = relative(here, local_path(1-lang,slug))
    other_name = "PT" if lang else "EN"
    other_lang = "pt-BR" if lang else "en"
    nav = "".join(f'<a href="{home}#{key}">{h(t(key,lang))}</a>' for key in ("projects","ecosystem","labs","contact"))
    return f"""<a class="skip" href="#main">{h(t("skip",lang))}</a>
<header class="top"><div class="shell top-inner">
<a class="logo" href="{home}"><span class="logo-mark" aria-hidden="true">O</span><span>OtavioHG</span></a>
<nav aria-label="{h(t("nav",lang))}">{nav}</nav>
<div class="top-actions">
<a class="locale" href="{other}" hreflang="{other_lang}" lang="{other_lang}" aria-label="{'PT · Português brasileiro' if lang else 'EN · English'}">{other_name}</a>
<button type="button" id="theme" aria-pressed="false" data-system="{h(t('theme_system',lang))}" hidden><span aria-hidden="true">◐</span><span class="sr-only">{h(t('theme',lang))}</span></button>
</div></div></header>"""


def page(lang, slug, title, desc, body):
    here = local_path(lang,slug)
    css = relative(here,"css/style.css")
    js = relative(here,"js/main.js")
    canonical = ORIGIN+here.removesuffix("index.html")
    alternates = {l: ORIGIN+local_path(i,slug).removesuffix("index.html") for i,l in enumerate(("pt-BR","en"))}
    html_lang = "en" if lang else "pt-BR"
    full_title = "OtavioHG · "+title
    return f"""<!doctype html>
<html lang="{html_lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{h(desc,quote=True)}">
<meta name="theme-color" content="#0a1325" media="(prefers-color-scheme: dark)">
<meta name="theme-color" content="#eff4fb" media="(prefers-color-scheme: light)">
<meta property="og:type" content="website">
<meta property="og:title" content="{h(full_title,quote=True)}">
<meta property="og:description" content="{h(desc,quote=True)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{ORIGIN}docs/assets/portfolio-banner.png">
<title>{h(full_title)}</title>
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="pt-BR" href="{alternates['pt-BR']}">
<link rel="alternate" hreflang="en" href="{alternates['en']}">
<link rel="alternate" hreflang="x-default" href="{alternates['pt-BR']}">
<link rel="stylesheet" href="{css}">
<script src="{js}" defer></script>
</head>
<body>
{header(lang,here,slug)}
{body}
<footer class="shell footer"><p><strong>OtavioHG</strong> · {h(t('footer',lang))}</p>{external(GH,'GitHub')}</footer>
</body>
</html>
"""


def mark(kind):
    return f'<div class="mark mark-{kind}" aria-hidden="true"><span></span><span></span><span></span></div>'


def card(lang, slug):
    project = PROJECTS[slug]
    name = project.get("name_en",project["name"]) if lang else project["name"]
    href = relative(local_path(lang),local_path(lang,slug))
    skills = [h(choice(SKILLS[key],lang)) for key in project["skills"][:3]]
    tech = "".join(f"<li>{skill}</li>" for skill in skills)
    all_skill_names = " ".join(choice(SKILLS[key],lang) for key in project["skills"])
    search = f"{name} {choice(project['pitch'],lang)} {choice(project['description'],lang)} {all_skill_names} {' '.join(project['stack'])} {choice(project['status'],lang)}"
    keys = " ".join(project["skills"])
    return f"""<article class="card" data-skills="{keys}" data-search="{h(search,quote=True)}">
{mark(project['mark'])}
<div class="card-body">
<p class="status">{h(choice(project['status'],lang))}</p><h3>{h(name)}</h3>
<p>{h(choice(project['pitch'],lang))}</p>
<ul class="chips">{tech}</ul>
<a class="card-link" href="{href}" aria-label="{h(t('details',lang)+' · '+name)}">{h(t('details',lang))} <span aria-hidden="true">↗</span></a>
</div></article>"""


def ecosystem(lang):
    here = local_path(lang)
    project_routes = {slug:relative(here,local_path(lang,slug)) for slug in PROJECTS}
    proposed = "".join(f'<li><a href="{project_routes[slug]}">{h(PROJECTS[slug]["name"])}</a><span>{h(choice(PROJECTS[slug]["status"],lang))}</span></li>' for slug in ("engrenagem-studio","wdte","rea"))
    return f"""<section class="section ecosystem shell" id="ecosystem" aria-labelledby="ecosystem-title">
<div class="section-head"><h2 id="ecosystem-title">{h(t('ecosystem',lang))}</h2><p>{h(t('ecosystem_desc',lang))}</p></div>
<div class="topology">
<ul class="legend"><li><span></span>{h(t('current',lang))}</li><li><span class="dotted"></span>{h(t('experimental',lang))}</li><li><span class="dashed"></span>{h(t('planned',lang))}</li></ul>
<div class="topology-body">
<div class="core-node"><a href="{project_routes['nexus-core']}">NEXUS CORE</a><span>{h(choice(PROJECTS['nexus-core']['status'],lang))}</span></div>
<div class="planned-link"><span class="sr-only">{h(t('planned',lang))}</span><span aria-hidden="true">→</span></div>
<ul class="consumer-nodes">{proposed}</ul>
</div></div></section>"""


def home(lang):
    options = f'<option value="all">{h(t("all",lang))}</option>' + "".join(f'<option value="{key}">{h(choice(labels,lang))}</option>' for key, labels in SKILLS.items())
    project_cards = "".join(card(lang, slug) for slug in (*PRIMARY,*FUTURE))
    lab_cards = []
    for title,focus,desc,links in LABS:
        more = "".join(external(url, en if lang else pt) for pt,en,url in links)
        lab_cards.append(f'<article class="lab"><p class="lab-focus">{h(choice(focus,lang))}</p><h3>{h(title)}</h3><p>{h(choice(desc,lang))}</p><div class="lab-links">{more}</div></article>')
    journey = "".join(f'<li><h3>{h(choice(label,lang))}</h3><p>{h(choice(desc,lang))}</p></li>' for label,desc in JOURNEY)
    body = f"""<main id="main" tabindex="-1">
<section class="hero shell" aria-labelledby="title">
<div class="hero-content">
<p class="eyebrow">OtavioHG</p>
<h1 id="title">{h(t('hero_a',lang))}<br><em>{h(t('hero_b',lang))}</em></h1>
<p class="hero-copy">{h(t('hero_desc',lang))}</p>
<div class="hero-actions"><a class="button solid" href="#projects">{h(t('explore',lang))} <span aria-hidden="true">↓</span></a>{external(GH,'GitHub')}</div>
</div>
<div class="hero-visual" aria-hidden="true">
<div class="visual-frame"><div class="orbit orbit-one"></div><div class="orbit orbit-two"></div><div class="orbit orbit-three"></div><i class="axis horizontal"></i><i class="axis vertical"></i><i class="beam beam-one"></i><i class="beam beam-two"></i><i class="beam beam-three"></i><span class="point point-a"></span><span class="point point-b"></span><span class="point point-c"></span><span class="point point-origin"></span></div>
</div></section>
<section class="section shell" id="projects" aria-labelledby="projects-title">
<div class="section-head"><h2 id="projects-title">{h(t('explorer',lang))}</h2><p>{h(t('explorer_desc',lang))}</p></div>
<form class="filter-bar" id="filters" hidden>
<div><label for="skill">{h(t('filter',lang))}</label><select id="skill" name="skill">{options}</select></div>
<div><label for="query">{h(t('search',lang))}</label><input id="query" name="query" type="search" autocomplete="off"></div>
<button class="button minimal" type="reset">{h(t('reset',lang))}</button>
</form>
<p id="results" class="result-count" role="status" data-one="{h(t('one_result',lang))}" data-many="{h(t('result',lang))}"></p>
<p id="empty" hidden>{h(t('no_results',lang))}</p>
<div class="project-grid">{project_cards}</div>
</section>
{ecosystem(lang)}
<section class="section shell" id="labs" aria-labelledby="labs-title">
<div class="section-head"><h2 id="labs-title">{h(t('labs',lang))}</h2><p>{h(t('lab_desc',lang))}</p></div>
<div class="lab-grid">{''.join(lab_cards)}</div></section>
<section class="section about shell" id="about" aria-labelledby="about-title">
<div><h2 id="about-title">{h(t('about',lang))}</h2><p>{h(t('about_desc',lang))}</p></div>
<div><h2>{h(t('journey',lang))}</h2><ol class="journey">{journey}</ol></div></section>
<section class="shell contact" id="contact" aria-labelledby="contact-title">
<div><h2 id="contact-title">{h(t('contact_title',lang))}</h2><p>{h(t('contact_desc',lang))}</p></div>{external(GH,'GitHub')}</section>
</main>"""
    return page(lang,None,t("role",lang),t("hero_desc",lang),body)


def detail(lang, slug):
    item = PROJECTS[slug]
    name = item.get("name_en",item["name"]) if lang else item["name"]
    index = relative(local_path(lang,slug),local_path(lang))
    skills = "".join(f"<li>{h(choice(SKILLS[k],lang))}</li>" for k in item["skills"])
    stack = "".join(f"<li>{h(technology)}</li>" for technology in item["stack"])
    flow = "".join(f"<li>{h(node)}</li>" for node in choice(item["flow"],lang)) if item["flow"] else ""
    proof = "".join(f"<li>{external(url,en if lang else pt)}</li>" for pt,en,url in item["proof"])
    technologies = f'<section><h2>{h(t("technologies",lang))}</h2><ul class="chips">{stack}</ul></section>' if stack else ""
    architecture = f'<section class="detail-box"><h2>{h(t("concept" if slug=="nexus-core" else "architecture",lang))}</h2><ol class="flow">{flow}</ol></section>' if flow else ""
    body = f"""<main id="main" class="shell detail" tabindex="-1">
<a class="back" href="{index}#projects"><span aria-hidden="true">←</span> {h(t('back',lang))}</a>
<section class="detail-hero" aria-labelledby="title">
<div><p class="status">{h(choice(item['status'],lang))}</p><h1 id="title">{h(name)}</h1><p>{h(choice(item['pitch'],lang))}</p></div>{mark(item['mark'])}
</section>
<div class="detail-layout"><div class="detail-main">
<section><h2>{h(t('problem',lang))}</h2><p>{h(choice(item['description'],lang))}</p></section>
{architecture}
<section><h2>{h(t('evidence',lang))}</h2><p>{h(choice(item['scope'],lang))}</p><ul class="proof">{proof}</ul></section>
</div><aside class="detail-aside"><section><h2>{h(t('research' if slug in FUTURE else 'skills',lang))}</h2><ul class="chips">{skills}</ul></section>{technologies}</aside>
</div></main>"""
    return page(lang,slug,name,choice(item["description"],lang),body)


def write(path, content):
    absolute = ROOT/path
    absolute.parent.mkdir(exist_ok=True, parents=True)
    absolute.write_text(content, encoding="utf-8", newline="\n")


def build():
    sitemap = Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for i in (0,1):
        for slug in (None,*PROJECTS):
            path = local_path(i,slug)
            write(path,home(i) if not slug else detail(i,slug))
            item = SubElement(sitemap,"url")
            SubElement(item,"loc").text = ORIGIN+path.removesuffix("index.html")
    write("sitemap.xml",'<?xml version="1.0" encoding="UTF-8"?>\n'+tostring(sitemap,encoding="unicode")+"\n")


if __name__ == "__main__":
    build()
