#!/usr/bin/env python3
"""Render the municipal Landsat LST map for the audited Lavras V3 run.

Requires Python bindings for GDAL, NumPy and Matplotlib. See the visual
asset audit for the input files from the run and the command to reproduce it.
"""

import argparse
import csv

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch
from osgeo import gdal, ogr, osr


def load_municipal_raster(raster_path, boundary_path, resolution):
    gdal.UseExceptions()
    ogr.UseExceptions()
    raster = gdal.Open(raster_path)
    boundary = ogr.Open(boundary_path)
    layer = boundary.GetLayer()
    crs = osr.SpatialReference()
    crs.ImportFromEPSG(31983)
    if not (raster.GetSpatialRef().IsSame(crs) and layer.GetSpatialRef().IsSame(crs)):
        raise ValueError("Expected SIRGAS 2000 / UTM zone 23S for both inputs.")

    transform = raster.GetGeoTransform()
    if transform[1:3] != (resolution, 0) or transform[4:6] != (0, -resolution):
        raise ValueError(f"Expected a north-up {resolution} m grid.")
    mask = gdal.GetDriverByName("MEM").Create("", raster.RasterXSize, raster.RasterYSize, 1)
    mask.SetGeoTransform(transform)
    mask.SetSpatialRef(crs)
    gdal.RasterizeLayer(mask, [1], layer, burn_values=[1])
    inside = mask.ReadAsArray().astype(bool)
    band = raster.GetRasterBand(1)
    values = band.ReadAsArray()
    valid = inside & np.isfinite(values) & (values != band.GetNoDataValue())

    left, pixel_width, _, top, _, pixel_height = transform
    right = left + raster.RasterXSize * pixel_width
    bottom = top + raster.RasterYSize * pixel_height
    extent = left, right, bottom, top

    layer.ResetReading()
    feature = layer.GetNextFeature()
    rings = [np.array(ring.GetPoints()) for ring in feature.GetGeometryRef()]
    return values, inside, valid, extent, rings


def draw_municipal_context(ax, extent, rings):
    left, right, bottom, top = extent
    for coordinates in rings:
        ax.plot(coordinates[:, 0], coordinates[:, 1], color="#334c52", linewidth=0.7)

    ax.set(xlim=(left - 500, right + 500), ylim=(bottom - 500, top + 500))
    ax.set_axis_off()
    scale_x, scale_y = left + 350, bottom + 600
    ax.plot([scale_x, scale_x + 5000], [scale_y, scale_y], color="#243e45", lw=2)
    ax.text(scale_x + 2500, scale_y + 450, "5 km", ha="center", color="#243e45", size=9)
    ax.annotate("N", xy=(0.96, 0.96), xytext=(0.96, 0.885), xycoords="axes fraction",
                ha="center", va="top", color="#243e45",
                arrowprops={"arrowstyle": "-|>", "color": "#243e45", "lw": 1.4})


def render(raster_path, boundary_path, audit_path, output_path):
    values, inside, valid, extent, rings = load_municipal_raster(raster_path, boundary_path, 100)
    with open(audit_path, encoding="utf-8", newline="") as audit_file:
        row = next(row for row in csv.DictReader(audit_file) if row["raster"].startswith("Landsat LST"))
    observed = values[valid]
    if (
        inside.sum() != int(row["municipal_pixels"])
        or valid.sum() != int(row["valid_pixels_inside"])
        or not np.allclose([observed.min(), np.median(observed), observed.max()],
                           [float(row[key]) for key in ("min", "median", "max")])
    ):
        raise ValueError("Raster and boundary do not reproduce the audited municipal counts and temperatures.")

    missing_color = "#d3dce2"
    fig = plt.figure(figsize=(7, 7.3), dpi=180, facecolor="white")
    ax = fig.add_axes((0.06, 0.19, 0.88, 0.69))
    fig.text(0.06, 0.963, "Temperatura da superfície em Lavras", size=17,
             color="#173f32", weight="bold", va="top")
    fig.text(0.06, 0.916, "Mediana Landsat 8/9 · abril a julho de 2026", size=11, color="#34484e")

    ax.imshow(np.ma.masked_where(~(inside & ~valid), inside),
              cmap=ListedColormap([missing_color]), extent=extent, interpolation="nearest",
              origin="upper", vmin=0, vmax=1)
    image = ax.imshow(np.ma.masked_where(~valid, values), extent=extent, cmap="inferno",
                      interpolation="nearest", origin="upper", vmin=18, vmax=44)
    draw_municipal_context(ax, extent, rings)

    bar = fig.colorbar(image, cax=fig.add_axes((0.06, 0.145, 0.53, 0.02)),
                      orientation="horizontal", ticks=[18, 24, 30, 36, 44])
    bar.ax.set_title("Temperatura da superfície (°C)", loc="left", fontsize=9, pad=6)
    bar.ax.tick_params(labelsize=9, length=2)
    bar.outline.set_linewidth(0.5)
    fig.legend(handles=[Patch(facecolor=missing_color, label="Sem observação válida")],
               loc="center left", bbox_to_anchor=(0.63, 0.154), frameon=False, fontsize=9)
    coverage = f"{valid.sum() / inside.sum():.2%}".replace(".", ",")
    fig.text(0.06, 0.078, f"{coverage} de cobertura válida · grade e suporte térmico de 100 m",
             size=9, color="#34484e")
    fig.text(0.06, 0.051, "Landsat Collection 2 Level-2 ST · SIRGAS 2000 / UTM 23S (EPSG:31983)",
             size=9, color="#34484e")
    fig.savefig(output_path, pil_kwargs={"quality": 88, "method": 6})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raster")
    parser.add_argument("boundary")
    parser.add_argument("audit")
    parser.add_argument("output")
    arguments = parser.parse_args()
    render(arguments.raster, arguments.boundary, arguments.audit, arguments.output)
