#!/usr/bin/env python3
"""Valida a classificação funcional das distribuições por identificador DD estável."""
from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DISTRIBUTIONS = ROOT / "data" / "product_distributions.csv"
PRODUCTS = ROOT / "data" / "data_products.csv"
RESOURCES = ROOT / "data" / "data_resources.csv"
ACCESS_ROUTES = ROOT / "data" / "access_routes.json"
ROLE_MAP = ROOT / "data" / "product_distribution_roles.json"
ROLE_SCHEMA = ROOT / "schema" / "product-distribution-roles-v2.json"

DD_ID = re.compile(r"^DD\d{6}$")
ACCESS_CLASSES = {"A", "B", "C", "D", "E"}
ROLE_CLASS = {
    "DISTRIBUTION": {"A", "B"},
    "DATA_PAGE": {"B"},
    "CATALOG": {"B"},
    "DATASERVICE": {"C"},
    "VIEWER_PORTAL": {"D"},
    "VIEWER_SERVICE": {"D"},
    "METADATA_SERVICE": {"D"},
    "DOCUMENTATION_METADATA": {"D"},
    "SOFTWARE_DOCUMENTATION": {"D"},
    "UNCONFIRMED_ACCESS": {"E"},
}


def fail(message: str) -> None:
    raise SystemExit(f"ERRO: {message}")


def rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def read_json(path: Path):
    if not path.exists() or path.stat().st_size == 0:
        fail(f"arquivo ausente ou vazio: {path.relative_to(ROOT)}")
    return json.loads(path.read_text(encoding="utf-8"))


distributions = rows(DISTRIBUTIONS)
products = rows(PRODUCTS)
resources = rows(RESOURCES)
distribution_by_id = {row["distribution_id"]: row for row in distributions}
product_by_id = {row["product_id"]: row for row in products}
resource_by_id = {row["resource_id"]: row for row in resources}

if len(distribution_by_id) != len(distributions):
    fail("distribution_id duplicado no catálogo canônico")
if len(product_by_id) != len(products):
    fail("product_id duplicado no catálogo canônico")
if len(resource_by_id) != len(resources):
    fail("resource_id duplicado no catálogo canônico")

route_payload = read_json(ACCESS_ROUTES)
route_by_id = {route.get("route_id"): route for route in route_payload.get("routes") or []}
if len(route_by_id) != len(route_payload.get("routes") or []):
    fail("route_id duplicado em access_routes.json")

schema = read_json(ROLE_SCHEMA)
if schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
    fail("schema auxiliar deve usar JSON Schema 2020-12")
if schema.get("properties", {}).get("routes", {}).get("propertyNames", {}).get("pattern") != r"^DD[0-9]{6}$":
    fail("schema auxiliar deve exigir chaves DD estáveis")

payload = read_json(ROLE_MAP)
if payload.get("schema_version") != "product-distribution-roles-v2":
    fail("schema_version deve ser product-distribution-roles-v2")
if payload.get("status") != "canonical_auxiliary":
    fail("status deve ser canonical_auxiliary")
if payload.get("authority") != "data/product_distribution_roles.json":
    fail("autoridade do mapa de papéis não declarada")
if payload.get("key_field") != "distribution_id":
    fail("key_field deve ser distribution_id")
if set((payload.get("access_classes") or {}).keys()) != ACCESS_CLASSES:
    fail("access_classes deve definir exatamente A–E")

roles = payload.get("routes")
if not isinstance(roles, dict):
    fail("routes deve ser um objeto indexado por DD")
if any(not DD_ID.fullmatch(key) for key in roles):
    fail("todas as chaves de routes devem ser IDs DD estáveis; nomes não são chaves")
if set(roles) != set(distribution_by_id):
    fail(
        "cobertura do mapa de papéis diverge das distribuições; "
        f"faltantes={sorted(set(distribution_by_id) - set(roles))}; "
        f"extras={sorted(set(roles) - set(distribution_by_id))}"
    )

for ddid, distribution in distribution_by_id.items():
    role = roles[ddid]
    route = route_by_id.get(ddid)
    product = product_by_id.get(distribution["product_id"])
    if not route:
        fail(f"{ddid}: rota canônica ausente")
    if not product:
        fail(f"{ddid}: produto associado inexistente")
    if product["resource_id"] not in resource_by_id:
        fail(f"{ddid}: fonte associada inexistente")
    if route.get("target_type") != "offering" or route.get("target_id") != distribution["product_id"]:
        fail(f"{ddid}: rota não aponta para o produto da distribuição")
    if route.get("record_id") != product["resource_id"]:
        fail(f"{ddid}: record_id da rota diverge da fonte do produto")

    for field, expected in (
        ("distribution_id", ddid),
        ("product_id", distribution["product_id"]),
        ("distribution_name", distribution["distribution_name"]),
        ("verified_at", distribution["last_verified"]),
        ("evidence_reference", distribution["access_url"]),
        ("route_status", route.get("status")),
    ):
        if role.get(field) != expected:
            fail(f"{ddid}: {field} diverge da autoridade canônica")

    if role.get("access_class") not in ACCESS_CLASSES:
        fail(f"{ddid}: access_class inválida")
    role_name = role.get("role")
    if role_name not in ROLE_CLASS:
        fail(f"{ddid}: role não controlado: {role_name}")
    if role["access_class"] not in ROLE_CLASS[role_name]:
        fail(f"{ddid}: combinação role/access_class incompatível: {role_name}/{role['access_class']}")
    if not str(role.get("action") or "").strip():
        fail(f"{ddid}: action pública obrigatória")

    if role["access_class"] == "A" and role_name != "DISTRIBUTION":
        fail(f"{ddid}: classe A deve identificar arquivo de dados, não documentação ou visualizador")
    if role_name in {"DOCUMENTATION_METADATA", "SOFTWARE_DOCUMENTATION"} and role["access_class"] == "A":
        fail(f"{ddid}: documentação não pode ser classificada como download de dados")

dictionary = roles.get("DD000916")
if dictionary and (
    dictionary.get("role") != "DOCUMENTATION_METADATA"
    or dictionary.get("access_class") != "D"
    or "documentação" not in dictionary.get("action", "").lower()
):
    fail("DD000916 deve ser documentação de metadados, não download de dados")

counts = {key: sum(item["access_class"] == key for item in roles.values()) for key in sorted(ACCESS_CLASSES)}
print(
    "OK distribution roles v2: "
    f"{len(roles)} DD com IDs estáveis; "
    + ", ".join(f"{key}={value}" for key, value in counts.items())
)
