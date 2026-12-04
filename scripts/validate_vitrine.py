#!/usr/bin/env python3
"""Validate the user-facing static Vitrine Ciência rescue surface."""
from __future__ import annotations

import csv
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
SITE_URL = "https://ian-loc.github.io/vitrineciencia/"
REPO_URL = "https://github.com/Ian-loc/vitrineciencia"
PUBLIC_PAGES = ("index.html", "investigacoes/index.html", "investigacoes/ilhas-de-calor/index.html", "investigacoes/ilhas-de-calor/fenomeno/index.html", "investigacoes/ilhas-de-calor/dados-orbitais/index.html", "investigacoes/ilhas-de-calor/caso-lavras/index.html", "products.html", "sources.html", "analytics.html", "analytics-products.html", "about.html")
INTERACTIVE_PAGES = {"products.html", "sources.html", "analytics.html", "analytics-products.html"}
ACCESS_ROLES = {"A", "B", "C", "D", "E"}
CANONICAL_URLS = {
    "index.html": SITE_URL,
    "investigacoes/index.html": SITE_URL + "investigacoes/",
    "investigacoes/ilhas-de-calor/index.html": SITE_URL + "investigacoes/ilhas-de-calor/",
    "investigacoes/ilhas-de-calor/fenomeno/index.html": SITE_URL + "investigacoes/ilhas-de-calor/fenomeno/",
    "investigacoes/ilhas-de-calor/dados-orbitais/index.html": SITE_URL + "investigacoes/ilhas-de-calor/dados-orbitais/",
    "investigacoes/ilhas-de-calor/caso-lavras/index.html": SITE_URL + "investigacoes/ilhas-de-calor/caso-lavras/",
    "products.html": SITE_URL + "products.html",
    "sources.html": SITE_URL + "sources.html",
    "analytics.html": SITE_URL + "analytics.html",
    "analytics-products.html": SITE_URL + "analytics-products.html",
    "about.html": SITE_URL + "about.html",
}
REQUIRED_IDS = {
    "index.html": {"conteudo", "home-theme", "home-products", "home-sources", "home-access", "home-product-areas", "home-all-sources"},
    "investigacoes/index.html": {"investigacoes-main", "investigacao-ilhas-calor"},
    "investigacoes/ilhas-de-calor/index.html": {"ilhas-calor-main", "produtos-confirmados", "limites-interpretacao"},
    "investigacoes/ilhas-de-calor/fenomeno/index.html": {"fenomeno-main", "conceitos-chave", "balanco-energia", "referencias-fenomeno"},
    "investigacoes/ilhas-de-calor/dados-orbitais/index.html": {"dados-orbitais-main", "produtos-orbitais", "qualidade-no-data", "referencias-dados"},
    "investigacoes/ilhas-de-calor/caso-lavras/index.html": {"caso-lavras-main", "ficha-execucao", "limites-caso", "afirmacoes-suportadas"},
    "products.html": {
        "produtos", "product-search", "product-q", "product-filters", "product-theme", "product-coverage",
        "product-year-start", "product-year-end", "product-temporal", "product-support", "product-spatial",
        "product-access", "product-format", "product-free", "product-license", "product-area", "product-source",
        "product-kind", "product-auth", "product-status", "product-origin", "product-brazil", "product-sort",
        "product-clear", "product-list", "product-count", "product-results-more", "product-show-more",
        "product-shown-count", "product-scope", "product-advanced-filters", "interpreted-query", "compare-bar", "compare-dialog"
    },
    "sources.html": {
        "conteudo", "catalogo", "hero-search", "q", "source-theme-shortcut", "source-theme-status", "filters",
        "scope", "area", "brazil", "download", "programmatic", "coverage", "information", "access-role", "format",
        "evidence", "sort", "clear", "list", "count", "results-more", "show-more", "shown-count",
        "dados-aplicados", "priority-applied-status", "priority-applied-list"
    },
    "analytics.html": {"analise", "summary", "chart-areas", "chart-download", "chart-programmatic", "chart-brazil", "chart-evidence", "chart-formats", "chart-visualizations"},
    "analytics-products.html": {"analise-produtos", "product-summary", "product-chart-areas", "product-chart-kinds", "product-chart-brazil", "product-chart-temporal", "product-chart-support", "product-chart-formats", "product-chart-access"},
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
        "data/data_resources.csv": 64,
        "data/data_products.csv": 25,
        "data/product_distributions.csv": 43,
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
    expected = {"DR0136": "E", "DR0137": "A", "DR0138": "D", "DR0139": "D", "DR0140": "B", "DR0141": "D", "DR0142": "D", "DR0143": "B", "DR0144": "E", "DR0145": "B", "DR0146": "D", "DR0147": "B", "DR0148": "B"}
    actual = {item.get("resource_id"): item.get("access_role") for item in records}
    if len(records) != 13 or actual != expected:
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
    expected_products = {"AdaptaBrasil":("DR0003","DP000869"),"MapBiomas":("DR0010","DP000870"),"IEDE":("DR0144","DP000871"),"BDMG":("DR0145","DP000872"),"SICAR":("DR0146","DP000873"),"SIGEF":("DR0147","DP000874"),"IBGE":("DR0148","DP000875")}
    for token,(resource_id,product_id) in expected_products.items():
        item = next((entry for entry in items if token in str(entry.get("platform") or "")),None)
        if not item or item.get("resource_id") != resource_id or item.get("product_id") != product_id:
            fail(f"applied_priority_gate.json: promoção canônica ausente ou divergente para {token}")
    for item in items:
        if item.get("access_role") not in ACCESS_ROLES:
            fail(f"applied_priority_gate.json: papel de acesso inválido em {item.get('gate')}")
        for key in ("data_object", "territory", "provenance", "distribution", "verification_note"):
            if not str(item.get(key) or "").strip(): fail(f"applied_priority_gate.json: {key} ausente em {item.get('gate')}")
        for key in ("access_url", "documentation_url"):
            if not str(item.get(key) or "").startswith("https://"):
                fail(f"applied_priority_gate.json: {key} deve usar HTTPS em {item.get('gate')}")


def validate_regional_brazil_coverage() -> None:
    with (ROOT / "data/data_resources.csv").open(encoding="utf-8-sig", newline="") as handle:
        resources = {row["resource_id"]: row for row in csv.DictReader(handle)}
    with (ROOT / "data/data_products.csv").open(encoding="utf-8-sig", newline="") as handle:
        products = {row["product_id"]: row for row in csv.DictReader(handle)}
    for resource_id in ("DR0144", "DR0145"):
        row = resources.get(resource_id)
        if not row or row.get("covers_brazil") != "sim" or "Minas Gerais" not in row.get("geographic_coverage", ""):
            fail(f"{resource_id}: cobertura estadual em Minas Gerais deve ser marcada covers_brazil=sim")
    for product_id in ("DP000871", "DP000872"):
        row = products.get(product_id)
        if not row or row.get("covers_brazil") != "sim" or "Minas Gerais" not in row.get("geographic_coverage", ""):
            fail(f"{product_id}: cobertura estadual em Minas Gerais deve ser marcada covers_brazil=sim")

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
    if "assets/visual-refinement.css" not in content or "assets/ux-v2.css" not in content or "assets/ux-simple.css" not in content:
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
        if '"@type":"DataCatalog"' not in content or '"@context":"https://schema.org"' not in content: fail("index.html: metadados DataCatalog ausentes")
        if "https://orcid.org/0000-0003-1164-9318" not in content: fail("index.html: ORCID ausente")
        if not any(form.get("action") == "sources.html" for form in parser.forms): fail("index.html: descoberta principal deve abrir o catálogo público")
        if 'id="home-theme"' not in content or 'name="q"' not in content: fail("index.html: seletor temático controlado ausente")
        if not any(item.get("type") == "search" and item.get("id") == "home-q" and "hidden" not in item for item in parser.inputs): fail("index.html: campo de busca livre ausente")
        if "home-all-sources" not in content: fail("index.html: contador de acesso ao catálogo completo ausente")
    elif filename == "sources.html":
        for asset in ("assets/static-catalog-51.js", "assets/source-discovery-v2.js", "assets/applied-priority.js"):
            if asset not in content: fail(f"sources.html: controlador ausente: {asset}")
        if "source-theme-shortcut" not in content: fail("sources.html: filtro temático controlado ausente")
        if not any(item.get("type") == "search" and item.get("id") == "q" and "hidden" not in item for item in parser.inputs): fail("sources.html: campo de busca livre ausente")
    elif filename == "products.html":
        if not any(item.get("type") == "search" and item.get("id") == "product-q" and "hidden" not in item for item in parser.inputs): fail("products.html: campo de busca livre ausente")
        if "assets/products.js" not in content: fail("products.html: controlador canônico ausente")
        if 'id="product-scope"' not in content: fail("products.html: escopo e origens do subconjunto detalhado devem estar explícitos")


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
    for token in ("information", "access-role", "data/access_routes.json", "discovery-facts", "Como acessar", "Responsável: "):
        if token not in discovery: fail(f"source-discovery-v2.js: contrato de descoberta ausente: {token}")
    for token in ("applied_priority_gate.json", "priority-applied-list", "VitrinePublicAccess"):
        if token not in priority: fail(f"applied-priority.js: contrato aplicado ausente: {token}")


def validate_required_assets() -> None:
    required = (
        "assets/style.css", "assets/accessibility.css", "assets/brazil-scope.css", "assets/products.css", "assets/investigations.css",
        "assets/visual-refinement.css", "assets/ux-v2.css", "assets/ux-simple.css", "assets/product-card-refinement.css", "assets/record-page.css", "assets/print.css",
        "assets/discovery-guardrails.css", "assets/app.js", "assets/ptbr.js", "assets/products.js", "assets/home.js",
        "assets/navigation.js", "assets/analytics.js", "assets/analytics-products.js", "assets/export-selective.js",
        "assets/source-comparison.js", "assets/discovery-guardrails.js", "assets/static-catalog-51.js",
        "assets/source-discovery-v2.js", "assets/applied-priority.js",
        "data/data_resources.csv", "data/data_resources.json", "data/data_products.csv", "data/data_products.json",
        "investigacoes/index.html", "investigacoes/ilhas-de-calor/index.html", "investigacoes/ilhas-de-calor/fenomeno/index.html", "investigacoes/ilhas-de-calor/dados-orbitais/index.html", "investigacoes/ilhas-de-calor/caso-lavras/index.html",
        "data/product_distributions.csv", "data/brazil_scope_priorities.json", "data/static_core_51_access_audit.json",
        "data/applied_priority_gate.json", "data/access_routes.json", "data/product_distribution_roles.json", "data/offering_versions.json", "data/provenance_statements.json", "schema/public-record-v1.json", "schema/public-record-v2.json", "schema/access-routes-v1.json", "schema/offering-versions-v1.json", "schema/provenance-v1.json", "schema/product-distribution-roles-v2.json", "scripts/build_record_pages.py", "scripts/validate_record_pages.py", "scripts/build_public_records_v2.py", "scripts/build_record_pages_v2.py", "scripts/validate_access_routes.py", "scripts/validate_version_provenance.py", "scripts/validate_public_records_v2.py",
    )
    missing = [name for name in required if not (ROOT / name).exists() or (ROOT / name).stat().st_size == 0]
    if missing: fail("artefatos obrigatórios ausentes: " + ", ".join(missing))


validate_counts()
validate_post_core_access_audit()
validate_core_access_audit()
validate_applied_priority()
validate_regional_brazil_coverage()
for page in PUBLIC_PAGES: validate_page(page)
validate_identity()
validate_functional_contracts()
validate_required_assets()
print("OK: Vitrine validada — 64 registros candidatos (51 do núcleo preservados + 13 pós-core), 25 produtos, 43 distribuições; A–E 51/51 no núcleo e gate P1–P6")