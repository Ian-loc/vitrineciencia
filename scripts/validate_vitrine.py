#!/usr/bin/env python3
"""Validate the user-facing static Vitrine Ciência rescue surface."""
from __future__ import annotations

import csv
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
SITE_URL = "https://ian-loc.github.io/vitrineciencia/"
REPO_URL = "https://github.com/Ian-loc/vitrineciencia"
PUBLIC_PAGES = ("index.html", "investigacoes/index.html", "solucoes/index.html", "investigacoes/ilhas-de-calor/index.html", "investigacoes/ilhas-de-calor/fenomeno/index.html", "investigacoes/ilhas-de-calor/impactos/index.html", "investigacoes/ilhas-de-calor/dados-orbitais/index.html", "investigacoes/ilhas-de-calor/caso-lavras/index.html", "products.html", "products-list.html", "sources.html", "analytics.html", "analytics-products.html", "about.html")
INTERACTIVE_PAGES = {"products.html", "sources.html", "analytics.html", "solucoes/index.html"}
ACCESS_ROLES = {"A", "B", "C", "D", "E"}
CANONICAL_URLS = {
    "index.html": SITE_URL,
    "investigacoes/index.html": SITE_URL + "investigacoes/",
    "solucoes/index.html": SITE_URL + "solucoes/",
    "investigacoes/ilhas-de-calor/index.html": SITE_URL + "investigacoes/ilhas-de-calor/",
    "investigacoes/ilhas-de-calor/fenomeno/index.html": SITE_URL + "investigacoes/ilhas-de-calor/fenomeno/",
    "investigacoes/ilhas-de-calor/impactos/index.html": SITE_URL + "investigacoes/ilhas-de-calor/impactos/",
    "investigacoes/ilhas-de-calor/dados-orbitais/index.html": SITE_URL + "investigacoes/ilhas-de-calor/dados-orbitais/",
    "investigacoes/ilhas-de-calor/caso-lavras/index.html": SITE_URL + "investigacoes/ilhas-de-calor/caso-lavras/",
    "products.html": SITE_URL + "products.html",
    "products-list.html": SITE_URL + "products.html",
    "sources.html": SITE_URL + "sources.html",
    "analytics.html": SITE_URL + "analytics.html",
    "analytics-products.html": SITE_URL + "analytics.html",
    "about.html": SITE_URL + "about.html",
}
REQUIRED_IDS = {
    "index.html": {"conteudo", "home-q", "home-products", "home-sources", "home-access", "home-all-sources"},
    "investigacoes/index.html": {"investigacoes-main", "investigacao-ilhas-calor"},
    "solucoes/index.html": {"solucoes-main", "solucoes-filtros", "solucoes-casos", "solucoes-referencias"},
    "investigacoes/ilhas-de-calor/index.html": {"ilhas-calor-main", "contexto-lavras", "limites-interpretacao"},
    "investigacoes/ilhas-de-calor/fenomeno/index.html": {"fenomeno-main", "conceitos-chave", "balanco-energia", "referencias-fenomeno"},
    "investigacoes/ilhas-de-calor/impactos/index.html": {"impactos-main", "impactos-pessoas", "impactos-fauna", "impactos-decisoes"},
    "investigacoes/ilhas-de-calor/dados-orbitais/index.html": {"dados-orbitais-main", "produtos-orbitais", "qualidade-no-data", "referencias-dados"},
    "investigacoes/ilhas-de-calor/caso-lavras/index.html": {"caso-lavras-main", "ficha-execucao", "limites-caso", "afirmacoes-suportadas"},
    "products.html": {
        "produtos", "product-search", "product-q", "product-filters", "product-theme", "product-coverage",
        "product-year-start", "product-year-end", "product-temporal", "product-support", "product-spatial",
        "product-access", "product-format", "product-free", "product-license", "product-area", "product-source",
        "product-kind", "product-auth", "product-status", "product-origin", "product-brazil", "product-sort",
        "product-view-toggle", "product-clear", "product-list", "product-count", "product-results-more", "product-show-more",
        "product-shown-count", "product-scope", "product-advanced-filters", "interpreted-query", "compare-bar", "compare-dialog"
    },
    "products-list.html": {"compat-redirect"},
    "sources.html": {
        "conteudo", "catalogo", "hero-search", "q", "source-theme-shortcut", "source-theme-status", "filters",
        "scope", "area", "brazil", "download", "programmatic", "coverage", "information", "access-role", "format",
        "evidence", "sort", "clear", "list", "count", "results-more", "show-more", "shown-count",
        "dados-aplicados", "priority-applied-status", "priority-applied-list"
    },
    "analytics.html": {
        "analise", "fontes", "produtos", "source-denominator", "product-denominator", "summary",
        "chart-areas", "chart-programmatic", "chart-brazil", "chart-evidence", "chart-formats", "chart-visualizations",
        "product-summary", "product-chart-areas", "product-chart-kinds", "product-chart-brazil",
        "product-chart-temporal", "product-chart-support", "product-chart-formats", "product-chart-access"
    },
    "analytics-products.html": {"compat-redirect"},
    "about.html": {"sobre", "o-que-e", "como-usar", "verificacao", "limites", "citacao"},
}
FORBIDDEN_PAGE_TOKENS = (
    "Simbiotrama", "Simbioscópio", "Simbioscopio", "explorer.html", "abordagens.html",
    "Ian-loc/ScienceDataSourcesCatalog", "github.io/ScienceDataSourcesCatalog",
)
FORBIDDEN_PUBLIC_COPY = (
    "Transparência de qualidade", "Cobertura e estado dos metadados", "no piloto", "Escopo de enumeração",
    "Identificador interno", "Avaliação e governança", "data-build-meta", "Build:", "P0 —", "P1 —", "P2 —", "P3 —",
    "A arquitetura científica interna", "arquitetura científica interna", "arquitetura interna",
    "Decisão arquitetural", "Direção experimental", "snapshot candidato", "Snapshot candidato",
    "produto principal preservado", "MVP", "teto de inferência",
    "sem interpretar a estrutura da Vitrine", "snapshot científico estável", "interface viva",
)


class Parser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: list[str] = []
        self.tags: list[str] = []
        self.local_refs: list[str] = []
        self.external_assets: list[str] = []
        self.canonical_urls: list[str] = []
        self.og_urls: list[str] = []
        self.inputs: list[dict[str, str | None]] = []
        self.forms: list[dict[str, str | None]] = []
        self.lang = ""
        self.viewport = False
        self.skip = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        self.tags.append(tag)
        rel_tokens = (values.get("rel") or "").split()
        if tag == "html": self.lang = values.get("lang") or ""
        if tag == "meta" and values.get("name") == "viewport": self.viewport = True
        if tag == "meta" and values.get("property") == "og:url" and values.get("content"): self.og_urls.append(values["content"] or "")
        if tag == "link" and "canonical" in rel_tokens and values.get("href"): self.canonical_urls.append(values["href"] or "")
        if tag == "a" and "skip" in (values.get("class") or "").split() and (values.get("href") or "").startswith("#"): self.skip = True
        if tag == "input": self.inputs.append(values)
        if tag == "form": self.forms.append(values)
        if values.get("id"): self.ids.append(values["id"] or "")
        ref = values.get("src") if tag == "script" else values.get("href") if tag in {"a", "link"} else None
        if not ref or ref.startswith(("#", "mailto:", "tel:")): return
        parsed = urlparse(ref)
        if parsed.scheme or parsed.netloc:
            if tag == "script" or (tag == "link" and "stylesheet" in rel_tokens): self.external_assets.append(ref)
            return
        if parsed.path and not parsed.path.endswith("/"): self.local_refs.append(parsed.path)


def fail(message: str) -> None:
    raise SystemExit(f"ERRO: {message}")


def csv_rows(relative_path: str) -> int:
    path = ROOT / relative_path
    if not path.exists(): fail(f"CSV ausente: {relative_path}")
    with path.open(encoding="utf-8", newline="") as handle:
        return sum(1 for _ in csv.DictReader(handle))


def load_json(relative_path: str):
    path = ROOT / relative_path
    if not path.exists(): fail(f"JSON ausente: {relative_path}")
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        fail(f"{relative_path}: JSON inválido: {exc}")


def validate_counts() -> None:
    live = {
        "data/data_resources.csv": 59,
        "data/data_products.csv": 18,
        "data/product_distributions.csv": 33,
    }
    for filename, expected in live.items():
        found = csv_rows(filename)
        if found != expected: fail(f"{filename}: esperado {expected}, encontrado {found}")

    quarantine = ROOT / "data/quarantine/v1.0.0-expanded"
    if not quarantine.exists(): fail("quarentena v1.0.0-expanded ausente")
    frozen = {
        "data_resources.csv": 135,
        "data_products.csv": 843,
        "product_distributions.csv": 876,
    }
    for filename, expected in frozen.items():
        found = csv_rows(f"data/quarantine/v1.0.0-expanded/{filename}")
        if found != expected: fail(f"quarentena/{filename}: esperado {expected}, encontrado {found}")


def validate_post_core_access_audit() -> None:
    payload = load_json("data/post_core_access_audit.json")
    records = payload.get("records") or []
    expected = {"DR0136": "E", "DR0137": "A", "DR0138": "D", "DR0139": "D", "DR0140": "B", "DR0141": "D", "DR0142": "D", "DR0143": "B"}
    actual = {item.get("resource_id"): item.get("access_role") for item in records}
    if len(records) != 8 or actual != expected:
        fail("post_core_access_audit.json: identificadores e funções A/E/D divergentes")
    if any(not item.get("reason") or not item.get("source_last_verified") for item in records):
        fail("post_core_access_audit.json: ausência de justificativa/data")


def validate_core_access_audit() -> None:
    payload = load_json("data/static_core_51_access_audit.json")
    records = payload.get("records") or []
    expected_ids = {f"DR{i:04d}" for i in range(1, 52)}
    found_ids = {str(item.get("resource_id") or "") for item in records}
    if len(records) != 51 or found_ids != expected_ids:
        fail("static_core_51_access_audit.json: deve conter exatamente DR0001–DR0051 uma vez cada")
    if any(item.get("access_role") not in ACCESS_ROLES for item in records):
        fail("static_core_51_access_audit.json: papel A–E inválido")
    if any(not item.get("source_last_verified") or not item.get("reason") for item in records):
        fail("static_core_51_access_audit.json: last_verified e justificativa são obrigatórios em 51/51")
    actual = {role: sum(item.get("access_role") == role for item in records) for role in sorted(ACCESS_ROLES)}
    declared = payload.get("counts") or {}
    if any(int(declared.get(role, -1)) != actual[role] for role in ACCESS_ROLES):
        fail("static_core_51_access_audit.json: contagens A–E não conferem")


def validate_applied_priority() -> None:
    payload = load_json("data/applied_priority_gate.json")
    items = payload.get("items") or []
    gates = [str(item.get("gate") or "") for item in items]
    if set(gates) != {"P1", "P2", "P3", "P4", "P5", "P6"} or gates.count("P5") < 2:
        fail("applied_priority_gate.json: P1–P6 devem estar cobertos e P5 deve separar CAR e SIGEF")
    required_platform_tokens = ("AdaptaBrasil", "MapBiomas", "IEDE", "BDMG", "SICAR", "SIGEF", "IBGE")
    joined = " ".join(str(item.get("platform") or "") for item in items)
    if any(token not in joined for token in required_platform_tokens):
        fail("applied_priority_gate.json: plataforma obrigatória ausente")
    for item in items:
        if item.get("access_role") not in ACCESS_ROLES:
            fail(f"applied_priority_gate.json: papel de acesso inválido em {item.get('gate')}")
        for key in ("data_object", "territory", "provenance", "distribution", "verification_note"):
            if not str(item.get(key) or "").strip(): fail(f"applied_priority_gate.json: {key} ausente em {item.get('gate')}")
        for key in ("access_url", "documentation_url"):
            if not str(item.get(key) or "").startswith("https://"):
                fail(f"applied_priority_gate.json: {key} deve usar HTTPS em {item.get('gate')}")


def validate_page(filename: str) -> None:
    path = ROOT / filename
    if not path.exists(): fail(f"página ausente: {filename}")
    content = path.read_text(encoding="utf-8")
    parser = Parser(); parser.feed(content)
    if parser.lang != "pt-BR": fail(f"{filename}: lang deve ser pt-BR")
    if not parser.viewport or not parser.skip: fail(f"{filename}: viewport/skip-link ausente")
    if parser.tags.count("main") != 1 or parser.tags.count("h1") != 1: fail(f"{filename}: deve ter exatamente um main e um h1")
    if filename in INTERACTIVE_PAGES and "noscript" not in parser.tags: fail(f"{filename}: fallback noscript ausente")
    if parser.external_assets: fail(f"{filename}: dependência externa não permitida: {', '.join(parser.external_assets)}")
    duplicates = sorted({item for item in parser.ids if parser.ids.count(item) > 1})
    if duplicates: fail(f"{filename}: IDs duplicados: {', '.join(duplicates)}")
    missing = sorted(REQUIRED_IDS[filename].difference(parser.ids))
    if missing: fail(f"{filename}: IDs obrigatórios ausentes: {', '.join(missing)}")
    if "assets/visual-refinement.css" not in content or "assets/ux-v2.css" not in content or "assets/ux-simple.css" not in content or "assets/ecosystem.css" not in content:
        fail(f"{filename}: camadas visuais públicas obrigatórias ausentes")
    expected_url = CANONICAL_URLS[filename]
    if parser.canonical_urls != [expected_url]: fail(f"{filename}: canonical deve ser único e igual a {expected_url}")
    if parser.og_urls != [expected_url]: fail(f"{filename}: og:url deve ser único e igual ao canonical")
    if '<meta name="twitter:card" content="summary">' not in content: fail(f"{filename}: twitter:card ausente")
    for token in FORBIDDEN_PAGE_TOKENS:
        if token in content: fail(f"{filename}: referência fora da fronteira pública: {token}")
    for token in FORBIDDEN_PUBLIC_COPY:
        if token in content: fail(f"{filename}: linguagem interna exposta: {token}")
    for ref in parser.local_refs:
        target = (path.parent / ref).resolve()
        if ROOT not in target.parents and target != ROOT: fail(f"{filename}: referência fora do repositório: {ref}")
        if not target.exists(): fail(f"{filename}: referência local ausente: {ref}")

    if filename == "index.html":
        if '"@type":"WebSite"' not in content or '"@context":"https://schema.org"' not in content: fail("index.html: metadados WebSite ausentes")
        if "https://orcid.org/0000-0003-1164-9318" not in content: fail("index.html: ORCID ausente")
        if not any(form.get("action") == "sources.html" for form in parser.forms): fail("index.html: busca secundária deve abrir o catálogo científico")
        if not any(item.get("type") == "search" and item.get("id") == "home-q" and "hidden" not in item for item in parser.inputs): fail("index.html: busca do catálogo ausente")
        if "home-all-sources" not in content: fail("index.html: contador de fontes do catálogo ausente")
        if content.count("vc-habitat-card--") != 3: fail("index.html: os três habitats devem aparecer uma vez cada")
        if "home-free" in content or "download gratuito de dados" in content.lower(): fail("index.html: métrica de download não deve aparecer na landing page")
    elif filename == "sources.html":
        for asset in ("assets/static-catalog-51.js", "assets/source-discovery-v2.js", "assets/applied-priority.js"):
            if asset not in content: fail(f"sources.html: controlador ausente: {asset}")
        if "source-theme-shortcut" not in content: fail("sources.html: filtro temático controlado ausente")
        if not any(item.get("type") == "search" and item.get("id") == "q" and "hidden" not in item for item in parser.inputs): fail("sources.html: campo de busca livre ausente")
    elif filename == "products.html":
        if not any(item.get("type") == "search" and item.get("id") == "product-q" and "hidden" not in item for item in parser.inputs): fail("products.html: campo de busca livre ausente")
        if "assets/products.js" not in content: fail("products.html: controlador canônico ausente")
        if 'id="product-scope"' not in content: fail("products.html: escopo e origens do subconjunto detalhado devem estar explícitos")
        if 'data-product-view="compact"' not in content or 'data-product-view="detailed"' not in content: fail("products.html: alternância entre visualização detalhada e compacta ausente")
    elif filename == "products-list.html":
        if '<meta name="robots" content="noindex,follow">' not in content: fail("products-list.html: página de compatibilidade deve ser noindex")
        if 'data-redirect-target="products.html"' not in content or 'data-redirect-view="compact"' not in content or "products.html?view=compact" not in content: fail("products-list.html: compatibilidade com o modo compacto ausente")
    elif filename == "analytics.html":
        analytics = (ROOT / "assets/analytics.js").read_text(encoding="utf-8")
        if "data/data_resources.json" not in analytics or "data/data_products.json" not in analytics: fail("analytics.html: as duas populações do acervo devem ser carregadas")
        if "Base de contagem: registros de fonte (DR)." not in content or "Base de contagem: produtos (DP) e distribuições (DD)." not in content: fail("analytics.html: denominadores distintos ausentes")
    elif filename == "analytics-products.html":
        if '<meta name="robots" content="noindex,follow">' not in content: fail("analytics-products.html: página de compatibilidade deve ser noindex")
        if 'data-redirect-target="analytics.html"' not in content or 'data-redirect-hash="produtos"' not in content or "analytics.html#produtos" not in content: fail("analytics-products.html: compatibilidade com a seção de produtos ausente")


def validate_identity() -> None:
    for filename in (*PUBLIC_PAGES, "README.md", "CITATION.cff"):
        content = (ROOT / filename).read_text(encoding="utf-8")
        if "Vitrine Ciência" not in content: fail(f"{filename}: identidade Vitrine Ciência ausente")
    for filename in ("README.md", "about.html", "CITATION.cff"):
        content = (ROOT / filename).read_text(encoding="utf-8")
        if SITE_URL not in content: fail(f"{filename}: URL canônica da Vitrine ausente")
        if REPO_URL not in content: fail(f"{filename}: URL canônica do repositório ausente")


def validate_functional_contracts() -> None:
    app = (ROOT / "assets/app.js").read_text(encoding="utf-8")
    products = (ROOT / "assets/products.js").read_text(encoding="utf-8")
    guardrails = (ROOT / "assets/discovery-guardrails.js").read_text(encoding="utf-8")
    theme = (ROOT / "assets/static-catalog-51.js").read_text(encoding="utf-8")
    discovery = (ROOT / "assets/source-discovery-v2.js").read_text(encoding="utf-8")
    priority = (ROOT / "assets/applied-priority.js").read_text(encoding="utf-8")
    analytics = (ROOT / "assets/analytics.js").read_text(encoding="utf-8")
    redirect = (ROOT / "assets/compat-redirect.js").read_text(encoding="utf-8")
    if "data-product-view" not in products or "VitrineProductDataLink" not in products or 'view:currentView === "compact" ? "compact" : ""' not in products or "function populateSelect" not in products or "function countBy" not in products or "function sortedEntries" not in products: fail("assets/products.js: modo compacto, acesso direto, estado de URL ou auxiliares de filtros ausentes")
    for token in ("data/data_resources.json", "data/data_products.json", "product-chart-access", "distributionCount"):
        if token not in analytics: fail(f"assets/analytics.js: visão unificada do acervo ausente: {token}")
    if "new Set(all.map(product => product.resource_id).filter(Boolean))" not in analytics: fail("assets/analytics.js: fontes representadas devem ser contadas por identificador canônico")
    for token in ('["Informação temporal registrada", withTemporal]', '["Informação de resolução espacial registrada", withSpatial]'):
        if token not in analytics: fail("assets/analytics.js: indicadores de metadados devem descrever informação registrada, sem inferir disponibilidade efetiva")
    if "window.location.replace" not in redirect: fail("assets/compat-redirect.js: redirecionamento substitutivo do histórico ausente")
    if "const PAGE_SIZE = 12;" not in app or "filtered.slice(0, visibleCount)" not in app: fail("assets/app.js: divulgação progressiva ausente")
    if "recordUrl" not in app or "Ver ficha da fonte" not in app: fail("assets/app.js: navegação principal para páginas individuais de registro ausente")
    for legacy in ("card-details", "detail-groups", "status-grid"):
        if legacy in app: fail(f"assets/app.js: ficha técnica redundante ainda gerada nos cards: {legacy}")
    for token in ("const PAGE_SIZE = 18;", "THEME_GROUPS", "productAccessCategories", "parseQuery"):
        if token not in products: fail(f"assets/products.js: contrato ausente: {token}")
    for token in ("Dados / download", "access-review-note"):
        if token not in guardrails: fail(f"discovery-guardrails.js: semântica de acesso ausente: {token}")
    for token in ("source-theme-shortcut", "URLSearchParams", "sources.html"):
        if token not in theme: fail(f"static-catalog-51.js: contrato temático ausente: {token}")
    for token in ("information", "access-role", "data/access_routes.json", "discovery-facts", "Como acessar", "Vínculo institucional informado"):
        if token not in discovery: fail(f"source-discovery-v2.js: contrato de descoberta ausente: {token}")
    for token in ("applied_priority_gate.json", "priority-applied-list", "VitrinePublicAccess"):
        if token not in priority: fail(f"applied-priority.js: contrato aplicado ausente: {token}")


def validate_visual_illustrations() -> None:
    home = (ROOT / "index.html").read_text(encoding="utf-8")
    policrise = (ROOT / "policrise-planetaria/index.html").read_text(encoding="utf-8")
    impacts = (ROOT / "investigacoes/ilhas-de-calor/impactos/index.html").read_text(encoding="utf-8")
    energy = (ROOT / "investigacoes/ilhas-de-calor/index.html").read_text(encoding="utf-8")
    landscape = (ROOT / "investigacoes/ilhas-de-calor/fenomeno/index.html").read_text(encoding="utf-8")
    if 'src="assets/illustrations/paisagem-conectada.svg"' not in home or 'alt="Ilustração conceitual de uma paisagem' not in home:
        fail("index.html: ilustração de contexto e texto alternativo ausentes")
    if 'src="../assets/illustrations/policrise-network.svg"' not in policrise or 'class="system-legend"' not in policrise:
        fail("policrise-planetaria/index.html: diagrama vetorial e legenda HTML ausentes")
    if re.findall(r'<li><span class="system-dot system-[a-z-]+">([1-7])</span>', policrise) != list("1234567"):
        fail("policrise-planetaria/index.html: legenda deve identificar os sete sistemas do diagrama")
    if impacts.count('class="vc-impact-illustration"') != 3:
        fail("impactos/index.html: as três situações devem ter uma ilustração cada")
    for asset in ("ruas-sombra.svg", "refugios-termicos.svg", "abrigo-trabalho-animal.svg"):
        if f"../../../assets/illustrations/{asset}" not in impacts:
            fail(f"impactos/index.html: ilustração ausente: {asset}")
    if impacts.count("Esquema ilustrativo.") != 3:
        fail("impactos/index.html: as três figuras devem ser identificadas como esquemas ilustrativos")
    for filename, content in (
        ("investigacoes/ilhas-de-calor/index.html", energy),
        ("investigacoes/ilhas-de-calor/fenomeno/index.html", landscape),
    ):
        if 'loading="eager" fetchpriority="high"' not in content:
            fail(f"{filename}: figura científica de abertura deve ter prioridade de carregamento")
    for filename in (
        "paisagem-conectada.svg", "policrise-network.svg", "ruas-sombra.svg",
        "refugios-termicos.svg", "abrigo-trabalho-animal.svg",
    ):
        svg = (ROOT / "assets/illustrations" / filename).read_text(encoding="utf-8")
        if "<title" not in svg or "<desc" not in svg or "viewBox=" not in svg:
            fail(f"assets/illustrations/{filename}: título, descrição ou viewBox ausente")
        root = re.search(r'<svg\b[^>]*\bwidth="(\d+)"\s+height="(\d+)"\s+viewBox="[^"]+"', svg)
        if not root or int(root.group(1)) < 500 or int(root.group(2)) <= 0:
            fail(f"assets/illustrations/{filename}: dimensões intrínsecas explícitas ausentes ou inválidas")
        if filename == "policrise-network.svg" and re.findall(r'id="system-([1-7])"', svg) != list("1234567"):
            fail("policrise-network.svg: identificadores dos nós devem corresponder à legenda numerada")
        if "<script" in svg.lower() or "<foreignObject" in svg:
            fail(f"assets/illustrations/{filename}: conteúdo ativo não permitido")


def validate_policrise_navigation() -> None:
    filename = "policrise-planetaria/index.html"
    content = (ROOT / filename).read_text(encoding="utf-8")
    parser = Parser(); parser.feed(content)
    if parser.lang != "pt-BR" or parser.tags.count("main") != 1 or parser.tags.count("h1") != 1 or not parser.skip:
        fail(f"{filename}: estrutura semântica básica ou skip-link ausente")
    if '<nav class="site-nav" aria-label="Navegação principal">' not in content or 'id="site-nav-links"' not in content:
        fail(f"{filename}: navegação global compartilhada ausente")
    for token in (
        'data-section="investigacoes">Investigações</a>',
        'data-section="catalogo">Dados científicos</a>',
        'data-section="solucoes">Soluções e adaptação</a>',
        'data-section="sobre">Sobre a Vitrine</a>',
        'src="../assets/navigation.js?v=20261207-c2"',
        'class="page-index wrap" aria-label="Nesta página"',
        'href="../investigacoes/">Explorar investigações científicas</a>',
    ):
        if token not in content: fail(f"{filename}: contrato de navegação ausente: {token}")
    if '<header class="topbar">' in content or 'class="navlinks"' in content:
        fail(f"{filename}: cabeçalho ou navegação concorrente ainda presente")
    if ".skip{position:absolute;left:-9999px" not in content or ".skip:focus{" not in content:
        fail(f"{filename}: skip-link deve ficar visualmente oculto até receber foco")
    index = re.search(r'<nav class="page-index(?:\s+wrap)?"[^>]*>(.*?)</nav>', content, re.S)
    if not index: fail(f"{filename}: índice local da página ausente")
    targets = re.findall(r'href="#([^"]+)"', index.group(1))
    expected = {"conceito", "conexoes", "territorios", "governanca", "sbn", "evidencias", "vitrine", "fontes"}
    if set(targets) != expected or len(targets) != len(expected):
        fail(f"{filename}: índice local deve apontar uma vez para as oito seções principais")
    missing = sorted(target for target in targets if f'id="{target}"' not in content)
    if missing: fail(f"{filename}: destinos do índice local ausentes: {', '.join(missing)}")


def validate_required_assets() -> None:
    required = (
        "assets/style.css", "assets/accessibility.css", "assets/brazil-scope.css", "assets/products.css", "assets/investigations.css",
        "assets/visual-refinement.css", "assets/ux-v2.css", "assets/ux-simple.css", "assets/product-card-refinement.css", "assets/record-page.css", "assets/print.css",
        "assets/discovery-guardrails.css", "assets/app.js", "assets/ptbr.js", "assets/products.js", "assets/home.js",
        "assets/navigation.js", "assets/ecosystem.css", "assets/ecosystem.js", "assets/analytics.js",
        "assets/illustrations/paisagem-conectada.svg", "assets/illustrations/policrise-network.svg",
        "assets/illustrations/ruas-sombra.svg", "assets/illustrations/refugios-termicos.svg", "assets/illustrations/abrigo-trabalho-animal.svg", "assets/compat-redirect.js", "assets/export-selective.js",
        "assets/source-comparison.js", "assets/discovery-guardrails.js", "assets/static-catalog-51.js",
        "assets/source-discovery-v2.js", "assets/applied-priority.js",
        "data/data_resources.csv", "data/data_resources.json", "data/data_products.csv", "data/data_products.json",
        "investigacoes/index.html", "solucoes/index.html", "investigacoes/ilhas-de-calor/index.html", "investigacoes/ilhas-de-calor/fenomeno/index.html", "investigacoes/ilhas-de-calor/impactos/index.html", "investigacoes/ilhas-de-calor/dados-orbitais/index.html", "investigacoes/ilhas-de-calor/caso-lavras/index.html",
        "data/product_distributions.csv", "data/brazil_scope_priorities.json", "data/static_core_51_access_audit.json",
        "data/applied_priority_gate.json", "data/access_routes.json", "data/offering_versions.json", "data/provenance_statements.json", "schema/public-record-v1.json", "schema/public-record-v2.json", "schema/access-routes-v1.json", "schema/offering-versions-v1.json", "schema/provenance-v1.json", "scripts/build_record_pages.py", "scripts/validate_record_pages.py", "scripts/build_public_records_v2.py", "scripts/build_record_pages_v2.py", "scripts/validate_access_routes.py", "scripts/validate_version_provenance.py", "scripts/validate_public_records_v2.py",
    )
    missing = [name for name in required if not (ROOT / name).exists() or (ROOT / name).stat().st_size == 0]
    if missing: fail("artefatos obrigatórios ausentes: " + ", ".join(missing))


validate_counts()
validate_post_core_access_audit()
validate_core_access_audit()
validate_applied_priority()
for page in PUBLIC_PAGES: validate_page(page)
validate_identity()
validate_functional_contracts()
validate_required_assets()
validate_visual_illustrations()
validate_policrise_navigation()
sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
for legacy in ("products-list.html", "analytics-products.html"):
    if legacy in sitemap: fail(f"sitemap.xml: URL de compatibilidade noindex não deve ser listada: {legacy}")
print("OK: Vitrine validada — 59 registros públicos (51 do núcleo preservados + 8 pós-core), 18 produtos, 33 distribuições; A–E 51/51 no núcleo e gate P1–P6")