#!/usr/bin/env python3
"""Build the isolated static artifact published as the Vitrine Ciência."""
from __future__ import annotations

import re
import json
import shutil
import hashlib
import os
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

from build_record_pages import build as build_record_pages
from build_public_records_v2 import build as build_public_records_v2
from build_record_pages_v2 import build as build_record_pages_v2

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "_site"

REQUIRED_FILES = (
    "assets/atlas/abrigo-animais.svg",
    "assets/atlas/balanco-energia.svg",
    "assets/atlas/camadas.webp",
    "assets/atlas/composicao-configuracao.svg",
    "assets/atlas/floresta.webp",
    "assets/atlas/paisagem.webp",
    "assets/atlas/refugios-fauna.svg",
    "assets/atlas/rua.webp",
    "assets/atlas/ruas-sombra.svg",
    "assets/atlas/sombra.webp",
    "assets/atlas-catalog.css",
    "assets/atlas-shell.css",
    "assets/marca/vitrine-atlas-icon.png",
    "assets/marca/vitrine-atlas.webp",
    "index.html", "policrise-planetaria/index.html", "investigacoes/index.html", "solucoes/index.html", "investigacoes/ilhas-de-calor/index.html", "investigacoes/ilhas-de-calor/fenomeno/index.html", "investigacoes/ilhas-de-calor/impactos/index.html", "investigacoes/ilhas-de-calor/dados-orbitais/index.html", "investigacoes/ilhas-de-calor/caso-lavras/index.html", "products.html", "products-list.html", "sources.html", "analytics.html", "analytics-products.html", "about.html",
    "LICENSE", "LICENSE-DATA.md", "robots.txt", "sitemap.xml",
    "assets/institutional-support.css", "assets/investigations.css", "assets/thermal-editorial.css", "assets/investigation-story.css",
    "assets/lavras-visuais.css",
    "assets/marca/rede-da-paisagem.svg",
    "assets/investigacoes/prancha-termorregulacao-lavras.webp", "assets/investigacoes/sombra-agua-pavimento.webp", "assets/investigacoes/calor-paisagem-urbana.webp", "assets/investigacoes/lavras-energia-na-paisagem.webp",
    "assets/investigacoes/lavras-landsat-lst.webp", "assets/investigacoes/lavras-mapbiomas-c11.webp",
    "assets/investigacoes/sombra-agua-pavimento-preview.webp", "assets/investigacoes/calor-paisagem-urbana-preview.webp",
    "assets/investigacoes/lavras-landsat-atlas-preview.webp", "assets/investigacoes/lavras-mapbiomas-atlas-preview.webp",
    "assets/investigacoes/lavras-landsat-referencia.webp", "assets/investigacoes/lavras-mapbiomas-referencia.webp",
    "assets/investigacoes/lavras-landsat-atlas.webp", "assets/investigacoes/lavras-mapbiomas-atlas.webp", "assets/investigacoes/lavras-disponibilidade-atlas.svg", "assets/investigacoes/lavras-piloto-sazonal.svg",
    "assets/institutions/ufla.png", "assets/institutions/ppg-ecologia-aplicada-ufla.png", "assets/institutions/fapemig.png", "assets/institutions/lemag.jpg",
    "assets/ecosystem.css", "assets/ecosystem.js", "assets/style.css", "assets/accessibility.css", "assets/brazil-scope.css", "assets/products.css",
    "assets/visual-refinement.css", "assets/export-selective.css", "assets/ux-v2.css", "assets/ux-v3.css", "assets/ux-simple.css",
    "assets/product-card-refinement.css", "assets/discovery-guardrails.css", "assets/record-page.css", "assets/print.css",
    "assets/public-access.js", "assets/app.js", "assets/ptbr.js", "assets/products.js", "assets/product-filter-ux.js", "assets/compat-redirect.js", "assets/product-ui-fixes.js",
    "assets/product-label-fix.js", "assets/product-distribution-roles.js", "assets/navigation.js",
    "assets/analytics.js", "assets/export-selective.js", "assets/source-comparison.js",
    "assets/discovery-guardrails.js", "assets/static-catalog-51.js", "assets/source-discovery-v2.js",
    "assets/semantic-roles.js", "assets/applied-priority.js", "assets/public-interface-guardrails.js",
    "data/data_resources.json", "data/data_products.json", "data/brazil_scope_priorities.json",
    "data/static_core_51_access_audit.json", "data/static_core_51_progress.json", "data/post_core_access_audit.json",
    "data/applied_priority_gate.json", "data/product_distribution_roles.json", "data/access_routes.json",
    "data/offering_versions.json", "data/provenance_statements.json",
)

OPTIONAL_FILES = ("404.html", "CNAME", "favicon.ico", "favicon.svg")
FORBIDDEN_PUBLIC_PATHS = (
    "data/data_resources.csv", "data/data_products.csv", "data/product_distributions.csv",
    "data/product_distributions.json", "data/build-meta.json", "data/quarantine",
    "assets/product-ux-v2.js", "assets/product-ux-compat.js",
    "assets/quality-summary.js", "assets/build-meta.js", "assets/product-index.js", "assets/product-index.css", "assets/analytics-products.js",
    "migration", "scripts", ".github", "schema", "docs", "config", "release", "archive", "candidates",
)

HTML_REF_RE = re.compile(r"(?:src|href)=[\"']([^\"']+)[\"']", re.IGNORECASE)
FETCH_REF_RE = re.compile(r"(?:fetch|VitrineFetchJSON)\(\s*[\"']([^\"']+)[\"']")


def copy_file(relative_path: str, *, required: bool) -> None:
    source = ROOT / relative_path
    if not source.exists():
        if required:
            raise SystemExit(f"ERRO: arquivo público obrigatório ausente: {relative_path}")
        return
    destination = OUTPUT / relative_path
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, destination)


def local_target(ref: str, *, base_dir: Path) -> Path | None:
    value = ref.strip()
    if not value or value.startswith(("#", "mailto:", "tel:", "data:")):
        return None
    parsed = urlsplit(value)
    if parsed.scheme or parsed.netloc:
        return None
    path = parsed.path
    if not path:
        return None
    if path.startswith("/"):
        target = OUTPUT / path.lstrip("/")
    else:
        target = base_dir / path
    if path.endswith("/"):
        target = target / "index.html"
    target = target.resolve()
    output_root = OUTPUT.resolve()
    if target != output_root and output_root not in target.parents:
        raise SystemExit(f"ERRO: referência local escapa do artefato: {ref}")
    return target


def validate_runtime_closure() -> None:
    missing: set[str] = set()

    for page in OUTPUT.rglob("*.html"):
        content = page.read_text(encoding="utf-8")
        for ref in HTML_REF_RE.findall(content):
            target = local_target(ref, base_dir=page.parent)
            if target is not None and not target.exists():
                missing.add(f"{page.relative_to(OUTPUT)} -> {ref}")

    for script in (OUTPUT / "assets").glob("*.js"):
        content = script.read_text(encoding="utf-8")
        for ref in FETCH_REF_RE.findall(content):
            target = local_target(ref, base_dir=OUTPUT)
            if target is not None and not target.exists():
                missing.add(f"{script.relative_to(OUTPUT)} fetch -> {ref}")

    if missing:
        raise SystemExit("ERRO: artefato público com dependências locais ausentes: " + "; ".join(sorted(missing)))


def stamp_home_counts() -> None:
    resources = json.loads((OUTPUT / "data/data_resources.json").read_text())
    products = json.loads((OUTPUT / "data/data_products.json").read_text())
    routes = json.loads((OUTPUT / "data/access_routes.json").read_text())["routes"]
    ids = {item["resource_id"] for item in resources}
    accessible = {
        route["record_id"] for route in routes
        if route.get("target_type") == "resource"
        and route.get("status") == "active"
        and (route.get("url") or "").lower().startswith("https://")
        and {"direct_data", "data_page"}.intersection(route["roles"])
        and route["record_id"] in ids
    }
    values = {"home-sources": len(resources), "home-all-sources": len(resources),
              "home-products": len(products), "home-access": len(accessible)}
    page = OUTPUT / "index.html"
    text = page.read_text(encoding="utf-8")
    for key, value in values.items():
        text, count = re.subn(rf'(id="{key}">)[^<]*', rf'\g<1>{value}', text)
        if count != 1:
            raise SystemExit(f"ERRO: contador ausente ou duplicado: {key}")
    page.write_text(text, encoding="utf-8")


class TagAttributes(HTMLParser):
    """Read attributes without assuming the markup uses one quote or attribute order."""
    def __init__(self, tag: str):
        super().__init__()
        self.attrs: dict[str, str | None] = {}
        self.feed(tag)

    def handle_starttag(self, tag, attrs):
        self.attrs = dict(attrs)


INSTITUTIONAL_MARKS = (
    ("ufla.png", "Universidade Federal de Lavras", 229, 103),
    ("ppg-ecologia-aplicada-ufla.png", "Programa de Pós-Graduação em Ecologia Aplicada da UFLA", 121, 118),
    ("lemag.jpg", "Laboratório de Ecologia de Ecossistemas e Mudanças Ambientais Globais (LEMAG)", 150, 150),
    ("fapemig.png", "FAPEMIG", 140, 117),
)


def add_institutional_signature() -> None:
    """Render a single, shared institutional signature on every public footer."""
    count = 0
    for page in sorted(OUTPUT.rglob("*.html")):
        text = page.read_text(encoding="utf-8")
        if "</footer>" not in text:
            continue
        if text.count("</footer>") != 1 or 'class="institutional-logos"' in text:
            raise SystemExit(f"ERRO: assinatura institucional duplicada em {page}")
        prefix = os.path.relpath(OUTPUT / "assets", page.parent)
        images = "".join(
            f'<img src="{prefix}/institutions/{name}" alt="{alt}" width="{w}" height="{h}" loading="lazy" decoding="async">'
            for name, alt, w, h in INSTITUTIONAL_MARKS
        )
        signature = ('<div class="institutional-support" aria-label="Instituições vinculadas ao projeto">'
                     '<p class="institutional-support-label">Instituições vinculadas ao projeto</p>'
                     f'<div class="institutional-logos">{images}</div></div>')
        text = text.replace("</footer>", signature + "</footer>", 1)
        if "assets/institutional-support.css" not in text:
            style = re.search(r'<link\b[^>]*rel=["\']stylesheet["\'][^>]*>', text, re.I)
            if not style:
                raise SystemExit(f"ERRO: página sem CSS para assinatura: {page}")
            text = text[:style.end()] + f'<link rel="stylesheet" href="{prefix}/institutional-support.css">' + text[style.end():]
        page.write_text(text, encoding="utf-8")
        count += 1
    print(f"OK: assinatura institucional compartilhada em {count} páginas")


def optimize_public_load() -> None:
    """Collapse render-blocking CSS requests without changing cascade, media, or source files."""
    assets = OUTPUT / "assets"
    emitted: set[str] = set()
    for page in sorted(OUTPUT.rglob("*.html")):
        text = page.read_text(encoding="utf-8")
        # Stable content-based JS cache keys across pages; never serve old JS against a new HTML build.
        def version_script(match):
            tag = match.group()
            attrs = TagAttributes(tag).attrs
            src = attrs.get("src")
            if not src:
                return tag
            target = local_target(src, base_dir=page.parent)
            if not target or target.parent != assets or not target.is_file() or target.suffix != ".js":
                return tag
            version = hashlib.sha256(target.read_bytes()).hexdigest()[:16]
            value = src.split("?", 1)[0] + "?v=" + version
            return re.sub(r'(src=["\'])([^"\']+)(["\'])', lambda m: m[1]+value+m[3], tag, count=1)
        head_end = text.lower().find("</head>")
        if head_end < 0:
            continue
        head = text[:head_end]
        styles = []
        for match in re.finditer(r"<link\b[^>]*>", head, re.I):
            attr = TagAttributes(match.group()).attrs
            if attr.get("rel") != "stylesheet":
                continue
            target = local_target(attr["href"], base_dir=page.parent)
            if target is None or target.parent != assets or not target.is_file():
                raise SystemExit(f"ERRO: CSS fora dos ativos locais de {page}: {attr['href']}")
            if set(attr) - {"rel", "href", "media", "type"}:
                raise SystemExit(f"ERRO: atributos de CSS não contemplados em {page}: {attr}")
            styles.append((match, target, attr.get("media") or "all"))
        if not styles:
            continue
        first, last = styles[0][0], styles[-1][0]
        between = head[first.start():last.end()]
        if re.search(r"<style\b", between, re.I) or any(
            TagAttributes(tag.group()).attrs.get("type") != "application/ld+json"
            for tag in re.finditer(r"<script\b[^>]*>", between, re.I)
        ):
            # The policrise page has two stylesheets surrounding its authored inline CSS.
            # Preserve their relative order rather than changing its cascade.
            if page.relative_to(OUTPUT).as_posix() != "policrise-planetaria/index.html":
                raise SystemExit(f"ERRO: CSS intercalado com código executável no cabeçalho de {page}")
            page.write_text(re.sub(r"<script\b[^>]*>", version_script, text, flags=re.I), encoding="utf-8")
            continue
        parts = []
        nav = "assets/navigation.js" in text
        for _, file, media in styles:
            if nav and file.name == "ecosystem.css" and not any(f.name == "ux-v3.css" for _, f, _ in styles):
                parts.append(("ux-v3.css", (assets / "ux-v3.css").read_text(), "all"))
            parts.append((file.name, file.read_text(encoding="utf-8"), media))
        if nav and not any(name == "ux-v3.css" for name, _, _ in parts):
            parts.append(("ux-v3.css", (assets / "ux-v3.css").read_text(), "all"))
        chunks = []
        for name, css, media in parts:
            if re.search(r"@(?:import|charset)\b", css, re.I):
                raise SystemExit(f"ERRO: CSS {name} requer processamento especial")
            chunks.append(f"/* {name}; media={media} */\n" +
                          (css if media == "all" else f"@media {media} {{\n{css}\n}}"))
        content = "\n".join(chunks) + "\n"
        filename = "atlas-style-" + hashlib.sha256(content.encode()).hexdigest()[:16] + ".css"
        if filename not in emitted:
            (assets / filename).write_text(content, encoding="utf-8")
            emitted.add(filename)
        href = os.path.relpath(assets / filename, page.parent)
        # Reverse replacements preserve offsets and all non-stylesheet tags.
        for i, (match, _, _) in reversed(list(enumerate(styles))):
            link = f'<link rel="stylesheet" href="{href}" data-atlas-style-bundle>' if i == 0 else ""
            text = text[:match.start()] + link + text[match.end():]
        text = re.sub(r"<script\b[^>]*>", version_script, text, flags=re.I)
        page.write_text(text, encoding="utf-8")
    print(f"OK: {len(emitted)} bundles CSS por composição; JavaScript com versão de conteúdo")

def main() -> None:
    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    OUTPUT.mkdir(parents=True)
    for relative_path in REQUIRED_FILES:
        copy_file(relative_path, required=True)
    for relative_path in OPTIONAL_FILES:
        copy_file(relative_path, required=False)
    (OUTPUT / ".nojekyll").write_text("", encoding="utf-8")
    stamp_home_counts()
    build_record_pages(OUTPUT)
    build_public_records_v2(OUTPUT)
    build_record_pages_v2(OUTPUT)
    add_institutional_signature()
    optimize_public_load()

    leaked = [name for name in FORBIDDEN_PUBLIC_PATHS if (OUTPUT / name).exists()]
    if leaked:
        raise SystemExit("ERRO: artefato da Vitrine contém material fora da fronteira: " + ", ".join(leaked))

    validate_runtime_closure()
    files = sum(1 for path in OUTPUT.rglob("*") if path.is_file())
    print(f"OK: artefato público da Vitrine criado em {OUTPUT} com {files} arquivos; dependências locais fechadas")


if __name__ == "__main__":
    main()
