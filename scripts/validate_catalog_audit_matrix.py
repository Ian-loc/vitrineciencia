#!/usr/bin/env python3
"""Validate the dated catalog audit matrix against canonical catalog authorities."""

from __future__ import annotations

import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
MATRIX = ROOT / "docs" / "audits" / "CATALOG_STANDARDIZATION_MATRIX_2026-12-03.csv"


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def ids(value: str | None) -> set[str]:
    return {item.strip() for item in (value or "").split(";") if item.strip()}


def fail(message: str) -> None:
    raise SystemExit(f"ERRO: matriz de auditoria do catálogo: {message}")


sources = read_csv(DATA / "data_resources.csv")
products = read_csv(DATA / "data_products.csv")
distributions = read_csv(DATA / "product_distributions.csv")
routes = read_json(DATA / "access_routes.json").get("routes", [])
versions = read_json(DATA / "offering_versions.json").get("versions", [])
matrix = read_csv(MATRIX)

source_by_id = {row["resource_id"]: row for row in sources}
product_by_id = {row["product_id"]: row for row in products}
distribution_by_id = {row["distribution_id"]: row for row in distributions}
route_by_id = {row["route_id"]: row for row in routes}
version_by_id = {row["version_id"]: row for row in versions}

if len(source_by_id) != len(sources):
    fail("IDs DR duplicados nas autoridades canônicas")
if len(product_by_id) != len(products):
    fail("IDs DP duplicados nas autoridades canônicas")
if len(distribution_by_id) != len(distributions):
    fail("IDs DD duplicados nas autoridades canônicas")
if len(route_by_id) != len(routes):
    fail("IDs de rota duplicados")
if len(version_by_id) != len(versions):
    fail("IDs de versão duplicados")

matrix_by_key: dict[tuple[str, str], dict[str, str]] = {}
counts = Counter()
for row in matrix:
    key = (row.get("entity_type", ""), row.get("entity_id", ""))
    if key in matrix_by_key:
        fail(f"entidade duplicada na matriz: {key[0]} {key[1]}")
    matrix_by_key[key] = row
    counts[key[0]] += 1

expected_counts = {
    "source": len(sources),
    "product": len(products),
    "distribution": len(distributions),
}
if dict(counts) != expected_counts:
    fail(f"contagens divergentes: matriz={dict(counts)}; canônico={expected_counts}")

products_by_source: dict[str, list[dict[str, str]]] = defaultdict(list)
distributions_by_product: dict[str, list[dict[str, str]]] = defaultdict(list)
versions_by_product: dict[str, list[dict]] = defaultdict(list)
routes_by_source: dict[str, list[dict]] = defaultdict(list)
routes_by_product: dict[str, list[dict]] = defaultdict(list)

for product in products:
    if product["resource_id"] not in source_by_id:
        fail(f"{product['product_id']} referencia DR inexistente: {product['resource_id']}")
    products_by_source[product["resource_id"]].append(product)

for distribution in distributions:
    if distribution["product_id"] not in product_by_id:
        fail(f"{distribution['distribution_id']} referencia DP inexistente: {distribution['product_id']}")
    distributions_by_product[distribution["product_id"]].append(distribution)

for version in versions:
    if version["offering_id"] not in product_by_id:
        fail(f"{version['version_id']} referencia DP inexistente: {version['offering_id']}")
    versions_by_product[version["offering_id"]].append(version)

for route in routes:
    if route["target_type"] == "resource":
        if route["record_id"] not in source_by_id:
            fail(f"rota {route['route_id']} referencia DR inexistente: {route['record_id']}")
        if route["target_id"] != f"{route['record_id']}::resource":
            fail(f"rota {route['route_id']} possui resource target_id inconsistente")
        routes_by_source[route["record_id"]].append(route)
    elif route["target_type"] == "offering":
        if route["target_id"] not in product_by_id:
            fail(f"rota {route['route_id']} referencia DP inexistente: {route['target_id']}")
        routes_by_product[route["target_id"]].append(route)
    else:
        fail(f"tipo de alvo de rota não reconhecido: {route.get('target_type')}")

offering_route_ids = {
    route["route_id"] for route in routes if route["target_type"] == "offering"
}
if offering_route_ids != set(distribution_by_id):
    fail("IDs de rotas de oferta e distribuições DD não correspondem exatamente")

def expect_ids(row: dict[str, str], field: str, expected: set[str], label: str) -> None:
    actual = ids(row.get(field))
    if actual != expected:
        fail(
            f"{label}: {field} divergente; "
            f"esperado={sorted(expected)}; encontrado={sorted(actual)}"
        )


def expect_count(row: dict[str, str], field: str, expected: int, label: str) -> None:
    try:
        actual = int(row.get(field, ""))
    except ValueError:
        fail(f"{label}: {field} não é inteiro")
    if actual != expected:
        fail(f"{label}: {field}={actual}; esperado={expected}")


def expect_value(row: dict[str, str], field: str, expected: str, label: str) -> None:
    actual = (row.get(field) or "").strip()
    if actual != expected:
        fail(f"{label}: {field}={actual!r}; esperado={expected!r}")


def joined_values(values: list[str], split_tokens: bool = False) -> str:
    output: list[str] = []
    seen: set[str] = set()
    for value in values:
        parts = (value or "").split("|") if split_tokens else [value or ""]
        for part in parts:
            item = part.strip()
            if item and item not in seen:
                seen.add(item)
                output.append(item)
    return " | ".join(output)


for resource_id, source in source_by_id.items():
    label = f"DR {resource_id}"
    row = matrix_by_key.get(("source", resource_id))
    if row is None:
        fail(f"linha ausente para {label}")
    expect_value(row, "resource_id", resource_id, label)
    expect_value(row, "resource_target_id", f"{resource_id}::resource", label)
    linked_products = products_by_source[resource_id]
    linked_product_ids = {item["product_id"] for item in linked_products}
    linked_distributions = [
        item for product in linked_products
        for item in distributions_by_product[product["product_id"]]
    ]
    linked_versions = [
        item for product in linked_products
        for item in versions_by_product[product["product_id"]]
    ]
    source_routes = routes_by_source[resource_id]
    primary_for_source = [item for item in source_routes if item.get("primary")]
    if len(primary_for_source) != 1:
        fail(f"{label}: deveria possuir exatamente uma rota principal; encontrado {len(primary_for_source)}")
    expect_ids(row, "linked_product_ids", linked_product_ids, label)
    expect_ids(row, "linked_distribution_ids", {item["distribution_id"] for item in linked_distributions}, label)
    expect_ids(row, "linked_version_ids", {item["version_id"] for item in linked_versions}, label)
    expect_ids(row, "access_route_ids", {item["route_id"] for item in source_routes}, label)
    expect_ids(row, "primary_route_ids", {item["route_id"] for item in source_routes if item.get("primary")}, label)
    expect_count(row, "linked_products_count", len(linked_products), label)
    expect_count(row, "linked_distributions_count", len(linked_distributions), label)
    expect_count(row, "version_count", len(linked_versions), label)
    expect_count(row, "access_route_count", len(source_routes), label)
    for field, canonical_field in {
        "name": "resource_name",
        "homepage_url": "homepage_url",
        "data_access_url": "data_access_url",
        "access_documentation_url": "access_documentation_url",
        "format": "data_formats",
        "access_protocol": "access_protocols",
        "free_download": "free_download",
        "authentication_required": "authentication_required",
        "access_conditions": "access_conditions",
        "license": "license",
        "academic_evidence_type": "academic_evidence_type",
        "academic_evidence_url": "academic_evidence_url",
        "academic_evidence_note": "academic_evidence_note",
        "last_verified": "last_verified",
    }.items():
        expect_value(row, field, source.get(canonical_field, ""), label)
    expect_value(row, "last_verified", source["last_verified"], label)

for product_id, product in product_by_id.items():
    label = f"DP {product_id}"
    row = matrix_by_key.get(("product", product_id))
    if row is None:
        fail(f"linha ausente para {label}")
    resource_id = product["resource_id"]
    linked_distributions = distributions_by_product[product_id]
    linked_versions = versions_by_product[product_id]
    product_routes = routes_by_product[product_id]
    expect_value(row, "parent_id", resource_id, label)
    expect_value(row, "resource_id", resource_id, label)
    expect_value(row, "resource_target_id", f"{resource_id}::resource", label)
    expect_ids(row, "linked_distribution_ids", {item["distribution_id"] for item in linked_distributions}, label)
    expect_ids(row, "linked_version_ids", {item["version_id"] for item in linked_versions}, label)
    expect_ids(row, "access_route_ids", {item["route_id"] for item in product_routes}, label)
    expect_ids(row, "primary_route_ids", {item["route_id"] for item in product_routes if item.get("primary")}, label)
    expect_count(row, "linked_distributions_count", len(linked_distributions), label)
    expect_count(row, "version_count", len(linked_versions), label)
    expect_count(row, "access_route_count", len(product_routes), label)
    for field, canonical_field in {
        "name": "product_name",
        "kind_or_route_type": "product_kind",
        "geographic_coverage": "geographic_coverage",
        "spatial_support": "spatial_support",
        "spatial_resolution": "spatial_resolution",
        "temporal_coverage": "temporal_coverage",
        "temporal_resolution": "temporal_resolution",
        "update_frequency": "update_frequency",
        "version_or_collection": "version_or_collection",
        "product_page_url": "product_page_url",
        "methodology_url": "methodology_url",
        "access_url": "product_page_url",
        "last_verified": "last_verified",
    }.items():
        expect_value(row, field, product.get(canonical_field, ""), label)
    source = source_by_id[resource_id]
    expect_value(row, "homepage_url", source.get("homepage_url", ""), label)
    expect_value(row, "data_access_url", source.get("data_access_url", ""), label)
    linked_access = distributions_by_product[product_id]
    for field, canonical_field in {
        "format": "format",
        "access_protocol": "access_protocol",
        "access_tool": "access_tool",
        "free_download": "free_download",
        "authentication_required": "authentication_required",
        "access_conditions": "access_conditions",
        "license": "license",
        "subset_support": "subset_support",
    }.items():
        expect_value(
            row,
            field,
            joined_values([item.get(canonical_field, "") for item in linked_access], split_tokens=True),
            label,
        )
    expect_value(row, "last_verified", product["last_verified"], label)

for distribution_id, distribution in distribution_by_id.items():
    label = f"DD {distribution_id}"
    row = matrix_by_key.get(("distribution", distribution_id))
    if row is None:
        fail(f"linha ausente para {label}")
    product = product_by_id[distribution["product_id"]]
    resource_id = product["resource_id"]
    linked_versions = versions_by_product[product["product_id"]]
    distribution_routes = [
        route for route in routes
        if route["route_id"] == distribution_id
        and route["target_type"] == "offering"
        and route["target_id"] == distribution["product_id"]
    ]
    expect_value(row, "parent_id", distribution["product_id"], label)
    expect_value(row, "resource_id", resource_id, label)
    expect_value(row, "resource_target_id", f"{resource_id}::resource", label)
    expect_ids(row, "linked_version_ids", {item["version_id"] for item in linked_versions}, label)
    expect_ids(row, "access_route_ids", {item["route_id"] for item in distribution_routes}, label)
    expect_count(row, "version_count", len(linked_versions), label)
    expect_count(row, "access_route_count", len(distribution_routes), label)
    for field, canonical_field in {
        "name": "distribution_name",
        "access_url": "access_url",
        "format": "format",
        "access_protocol": "access_protocol",
        "access_tool": "access_tool",
        "free_download": "free_download",
        "authentication_required": "authentication_required",
        "access_conditions": "access_conditions",
        "license": "license",
        "subset_support": "subset_support",
        "last_verified": "last_verified",
    }.items():
        expect_value(row, field, distribution.get(canonical_field, ""), label)
    expect_value(row, "version_or_collection", product.get("version_or_collection", ""), label)
    expect_value(row, "product_page_url", product.get("product_page_url", ""), label)
    expect_value(row, "methodology_url", product.get("methodology_url", ""), label)
    expect_value(row, "last_verified", distribution["last_verified"], label)
    if len(distribution_routes) != 1:
        fail(f"{label}: deveria corresponder a exatamente uma rota v2 de oferta")

missing_rows = [
    key for key in matrix_by_key
    if key[0] == "source" and key[1] not in source_by_id
    or key[0] == "product" and key[1] not in product_by_id
    or key[0] == "distribution" and key[1] not in distribution_by_id
]
if missing_rows:
    fail(f"linhas sem autoridade canônica: {missing_rows}")

primary_sources = sum(
    bool(route.get("primary"))
    for route in routes if route["target_type"] == "resource"
)
if primary_sources != len(sources):
    fail(f"rotas principais de DR: {primary_sources}; esperado {len(sources)}")

print(
    "OK: matriz auditável alinhada às autoridades canônicas — "
    f"{len(sources)} DR, {len(products)} DP, {len(distributions)} DD, "
    f"{len(routes)} rotas e {len(versions)} versões; relações e IDs sem divergências."
)
