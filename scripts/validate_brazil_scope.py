#!/usr/bin/env python3
"""Valida a camada curatorial de prioridade territorial do catálogo."""
from __future__ import annotations

import csv
import json
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANONICAL = ROOT / "data" / "data_resources.csv"
REGISTRY = ROOT / "data" / "brazil_scope_priorities.json"
CATALOG_SCHEMA = ROOT / "schema" / "product-catalog-v0.1.json"
MINIMUM_BASELINE_SOURCES = 51
EXPECTED_COLUMNS = 34

EXPECTED_TIER_ORDER = ["P0", "P1", "P2", "P3"]
EXPECTED = {
    "P0": {
        "source_origin": "brasileira",
        "brazil_scope_class": "fonte_brasileira",
        "inclusion_role": "núcleo",
    },
    "P1": {
        "source_origin": "internacional",
        "brazil_scope_class": "cobertura_brasil_sistematica",
        "inclusion_role": "complementar",
    },
    "P2": {
        "source_origin": "internacional",
        "brazil_scope_class": "cobertura_brasil_parcial",
        "inclusion_role": "contextual",
    },
    "P3": {
        "source_origin": "internacional",
        "brazil_scope_class": "referencia_sem_cobertura_brasil",
        "inclusion_role": "comparativa",
    },
}
REQUIRED_RULES = {
    "fontes_brasileiras_recebem_prioridade_maxima",
    "fontes_internacionais_exigem_cobertura_brasileira_demonstrável_ou_justificativa_estratégica",
    "ausência_de_cobertura_brasileira_não_autoriza_exclusão_automática",
    "prioridade_de_escopo_não_certifica_qualidade_científica_do_produto",
    "classificação_é_curatorial_e_não_deve_ser_inferida_apenas_pelo_domínio_da_url",
    "covers_brazil_indicates_any_spatial_overlap_with_brazil_not_national_coverage",
    "p0_source_origin_independent_of_covers_brazil",
}


def fail(message: str) -> None:
    raise SystemExit(f"ERRO: {message}")


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    if not path.exists():
        fail(f"arquivo ausente: {path.relative_to(ROOT)}")
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        return list(reader.fieldnames or []), list(reader)


def coverage_allowed(priority: str, covers: str, valid_values: set[str]) -> bool:
    """P0 is determined by curated institutional origin, not spatial coverage."""
    if covers not in valid_values:
        return False
    if priority == "P0":
        return True
    if priority == "P1":
        return covers == "sim"
    if priority == "P2":
        return covers in {"sim", "parcial", "não se aplica"}
    if priority == "P3":
        return covers == "não"
    return False


# Explicit regression cases: P0 accepts valid coverage states independently;
# the other tiers retain their former restrictions and invalid values fail.
coverage_values = set(json.loads(CATALOG_SCHEMA.read_text(encoding="utf-8"))["controlled_values"]["covers_brazil"])
expected_coverage = {
    "P0": {"sim", "parcial", "não", "desconhecido", "não se aplica"},
    "P1": {"sim"},
    "P2": {"sim", "parcial", "não se aplica"},
    "P3": {"não"},
}
for tier, expected_values in expected_coverage.items():
    for value in coverage_values | {"", "invalid"}:
        if coverage_allowed(tier, value, coverage_values) != (value in expected_values):
            fail(f"regressão de prioridade territorial: {tier}/{value!r}")

if not REGISTRY.exists():
    fail("registro de prioridade Brasil ausente")

header, rows = read_csv(CANONICAL)
if len(header) != EXPECTED_COLUMNS:
    fail(f"CSV canônico deve preservar {EXPECTED_COLUMNS} campos; encontrou {len(header)}")
if len(rows) < MINIMUM_BASELINE_SOURCES:
    fail(f"CSV canônico deve preservar ao menos o baseline de {MINIMUM_BASELINE_SOURCES} fontes; encontrou {len(rows)}")
canonical = {row["resource_id"].strip(): row for row in rows}
if len(canonical) != len(rows):
    fail("resource_id duplicado no CSV canônico")
ordered_ids = [row["resource_id"].strip() for row in rows]
core_ids = [f"DR{i:04d}" for i in range(1, MINIMUM_BASELINE_SOURCES + 1)]
if ordered_ids[:MINIMUM_BASELINE_SOURCES] != core_ids:
    fail("o núcleo histórico deve preservar DR0001–DR0051 nas primeiras 51 linhas")
numeric_ids = [int(resource_id[2:]) for resource_id in ordered_ids]
if numeric_ids != sorted(numeric_ids):
    fail("resource_ids devem permanecer únicos e ordenados; lacunas pós-core são permitidas para preservar identidades históricas")

registry = json.loads(REGISTRY.read_text(encoding="utf-8"))
if registry.get("registry_version") != "1.0.0":
    fail("registry_version inesperada")
if registry.get("tier_order") != EXPECTED_TIER_ORDER:
    fail("tier_order deve ser P0, P1, P2, P3")
if set(registry.get("rules", [])) != REQUIRED_RULES:
    fail("regras da política Brasil estão incompletas ou divergentes")
if not registry.get("scope_statement", "").strip():
    fail("scope_statement obrigatório")
try:
    reviewed_at = date.fromisoformat(registry.get("reviewed_at", ""))
except ValueError:
    fail("reviewed_at deve usar YYYY-MM-DD")
if reviewed_at > date.today():
    fail("reviewed_at não pode estar no futuro")

tiers = registry.get("tiers", [])
if [item.get("priority_tier") for item in tiers] != EXPECTED_TIER_ORDER:
    fail("tiers devem seguir a ordem P0–P3")

seen: set[str] = set()
counts: Counter[str] = Counter()
for tier in tiers:
    priority = tier.get("priority_tier")
    expected = EXPECTED[priority]
    for field, value in expected.items():
        if tier.get(field) != value:
            fail(f"{priority}: {field} deve ser {value}")
    for field in ("display_label", "description"):
        if not tier.get(field, "").strip():
            fail(f"{priority}: {field} obrigatório")
    resource_ids = tier.get("resource_ids", [])
    if not resource_ids or len(resource_ids) != len(set(resource_ids)):
        fail(f"{priority}: resource_ids vazio ou duplicado")
    for resource_id in resource_ids:
        if resource_id not in canonical:
            fail(f"{priority}: ID ausente no CSV canônico: {resource_id}")
        if resource_id in seen:
            fail(f"ID repetido entre prioridades: {resource_id}")
        seen.add(resource_id)
        counts[priority] += 1

        covers = canonical[resource_id]["covers_brazil"].strip()
        if covers not in coverage_values:
            fail(f"{resource_id}: covers_brazil inválido: {covers!r}")
        if not coverage_allowed(priority, covers, coverage_values):
            fail(f"{resource_id}: {priority} incompatível com covers_brazil={covers}")

if seen != set(canonical):
    missing = sorted(set(canonical) - seen)
    extra = sorted(seen - set(canonical))
    fail(f"cobertura do registro diverge do CSV; faltantes={missing}; extras={extra}")
if counts["P0"] < counts["P3"]:
    fail("fontes brasileiras não podem ser menos numerosas que referências sem Brasil")

print(
    "OK: prioridade Brasil validada — "
    + ", ".join(f"{tier}={counts[tier]}" for tier in EXPECTED_TIER_ORDER)
    + f"; {len(rows)} IDs cobertos; CSV {len(rows)} × {len(header)} preservado"
)
