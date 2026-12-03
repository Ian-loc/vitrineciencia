#!/usr/bin/env python3
"""Render the categorical MapBiomas Collection 11 map for the Lavras V3 run."""

import argparse
import csv

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import BoundaryNorm, ListedColormap
from matplotlib.patches import Patch
from render_lavras_lst_map import draw_municipal_context, load_municipal_raster

# Labels in Portuguese and colors from the MapBiomas Collection 11 coverage legend.
CLASSES = {
    3: ("Formação Florestal", "#1f8d49"),
    4: ("Formação Savânica", "#7dc975"),
    9: ("Silvicultura", "#7a5900"),
    12: ("Formação Campestre", "#d6bc74"),
    15: ("Pastagem", "#edde8e"),
    21: ("Mosaico de Usos", "#ffefc3"),
    24: ("Área Urbanizada", "#d4271e"),
    25: ("Outras Áreas não Vegetadas", "#db4d4f"),
    33: ("Rio, Lago e Oceano", "#2532e4"),
    39: ("Soja", "#f5b3c8"),
    41: ("Outras Lavouras Temporárias", "#f54ca9"),
    46: ("Café", "#d68fe2"),
    47: ("Citrus", "#9932cc"),
    48: ("Outras Lavouras Perenes", "#e6ccff"),
}


def render(raster_path, boundary_path, audit_path, output_path):
    values, inside, valid, extent, rings = load_municipal_raster(raster_path, boundary_path, 30)

    with open(audit_path, encoding="utf-8", newline="") as audit_file:
        row = next(row for row in csv.DictReader(audit_file) if row["raster"].startswith("MapBiomas C11"))
    if inside.sum() != int(row["municipal_pixels"]) or valid.sum() != int(row["valid_pixels_inside"]):
        raise ValueError("Raster and boundary do not reproduce the audited municipal counts.")
    if set(np.unique(values[valid])) != set(CLASSES):
        raise ValueError("The municipal classes do not match the configured Collection 11 legend.")

    fig = plt.figure(figsize=(7, 8.3), dpi=180, facecolor="white")
    ax = fig.add_axes((0.06, 0.27, 0.88, 0.63))
    fig.text(0.06, 0.97, "Cobertura e uso da terra em Lavras", size=17,
             color="#173f32", weight="bold", va="top")
    fig.text(0.06, 0.931, "MapBiomas Brasil · Coleção 11 · 2025", size=11, color="#34484e")
    colors = [color for _, color in CLASSES.values()]
    classes = np.searchsorted(list(CLASSES), values)
    ax.imshow(np.ma.masked_where(~valid, classes), cmap=ListedColormap(colors),
              norm=BoundaryNorm(np.arange(len(colors) + 1) - 0.5, len(colors)),
              extent=extent, interpolation="nearest", origin="upper")
    draw_municipal_context(ax, extent, rings)

    legend = [Patch(facecolor=color, edgecolor="#505e60", linewidth=0.45, label=name)
              for name, color in CLASSES.values()]
    fig.legend(handles=legend, loc="lower left", bbox_to_anchor=(0.06, 0.082), ncol=2,
               frameon=False, fontsize=9, borderaxespad=0, handlelength=1.15, columnspacing=1.3)
    fig.text(0.06, 0.055, "Grade de 30 m · 100% dos pixels municipais classificados",
             size=9, color="#34484e")
    fig.text(0.06, 0.032, "SIRGAS 2000 / UTM 23S (EPSG:31983) · Recorte da execução V3",
             size=9, color="#34484e")
    fig.savefig(output_path, pil_kwargs={"quality": 90, "method": 6})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raster")
    parser.add_argument("boundary")
    parser.add_argument("audit")
    parser.add_argument("output")
    args = parser.parse_args()
    render(args.raster, args.boundary, args.audit, args.output)
