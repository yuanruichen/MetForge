"""Filled contours, optional line contours and vectors, and a shared colorbar."""

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import MultipleLocator

from plot_style import FIGURE_STYLE, format_cartesian_axes, quantity_label, save_figure


def draw_contour_panel(
    ax, x, y, field, *, levels, cmap, transform=None, norm=None,
    contour=None, contour_levels=None, contour_kwargs=None,
    vectors=None, quiver_kwargs=None,
):
    """Draw data in (y, x) order. Overlays may supply their own coordinates."""
    if contour is not None and contour_levels is None:
        raise ValueError("Supply explicit contour_levels for the contour overlay.")
    coords = {} if transform is None else {"transform": transform}
    filled = ax.contourf(
        x, y, field, levels=levels, cmap=cmap, norm=norm, extend="both", **coords
    )
    # On ordinary axes the shaded field sets the panel domain.
    limits = None
    if ax.name == "rectilinear" and transform is None:
        limits = ax.get_xlim(), ax.get_ylim()

    lines = None
    if contour_levels is not None:
        options = {"colors": "0.20", "linewidths": 0.65, "zorder": 3}
        options.update(contour_kwargs or {})
        options.update(coords)
        overlay = (x, y, field) if contour is None else contour
        lines = ax.contour(*overlay, levels=contour_levels, **options)

    arrows = None
    if vectors is not None:
        options = {"color": "purple", "width": 0.003, "zorder": 4}
        options.update(quiver_kwargs or {})
        options.update(coords)
        arrows = ax.quiver(*vectors, **options)
    if limits is not None:
        format_cartesian_axes(ax, xlim=limits[0], ylim=limits[1], y_margin=0)
    return filled, lines, arrows


def add_colorbar(fig, filled, *, name, units, axes=None, cax=None,
                 orientation="vertical", ticks=None):
    """Label a single or shared contour colorbar and extend both ends."""
    label = quantity_label(name, units)
    if filled.extend != "both":
        raise ValueError("Create the filled contours with extend='both'.")
    bar = fig.colorbar(
        filled, ax=axes, cax=cax, orientation=orientation, ticks=ticks, extend="both"
    )
    bar.set_label(label)
    return bar


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output_dir", type=Path)
    parser.add_argument("--map", action="store_true", help="Use Cartopy geographic axes.")
    args = parser.parse_args()

    # Synthetic arrays only. For a DataArray, order the dimensions as (lat, lon).
    lon = np.linspace(120, 240, 61)
    lat = np.linspace(-30, 15, 31)
    xx, yy = np.meshgrid(lon, lat)
    x = (xx - 180) / 37
    y = (yy + 8) / 15
    field = 4 * np.cos(x * np.pi) * np.exp(-y**2)
    overlay = 2 * np.cos((x - 0.30) * np.pi) * np.exp(-y**2) - 0.35
    u = 1.9 * np.cos(y) + 0.20 * np.sin(x)
    v = 0.9 * np.sin(x - 0.45 * y)
    vectors = (lon[1::6], lat[1::5], u[1::5, 1::6], v[1::5, 1::6])
    fill_levels = np.arange(-3, 3.5, 0.5)
    line_levels = [-1.0, 0.0, 1.0]
    xticks = np.arange(120, 241, 30)
    yticks = np.arange(-30, 16, 15)

    transform = None
    subplot_kw = {}
    x_axis = np.linspace(-15, 15, lon.size)
    y_axis = np.linspace(200, 1000, lat.size)
    titles = ("(a) Reference section", "(b) Perturbed section")
    if args.map:
        import cartopy.crs as ccrs
        from cartopy.mpl.ticker import LatitudeFormatter, LongitudeFormatter

        transform = ccrs.PlateCarree()
        subplot_kw = {"projection": ccrs.PlateCarree(central_longitude=180)}
        x_axis, y_axis = lon, lat
        titles = ("(a) With vectors", "(b) Contours only")

    with plt.rc_context(FIGURE_STYLE):
        fig, axes = plt.subplots(1, 2, figsize=(9.0, 3.4), subplot_kw=subplot_kw)
        fig.subplots_adjust(left=0.08, right=0.86, bottom=0.19, top=0.88, wspace=0.35)
        for index, (ax, values) in enumerate(zip(axes, (field, 0.8 * field + 0.5))):
            filled, _, arrows = draw_contour_panel(
                ax, x_axis, y_axis, values, levels=fill_levels, cmap="RdBu_r",
                contour=(x_axis, y_axis, overlay), contour_levels=line_levels, transform=transform,
                vectors=vectors if args.map and index == 0 else None, quiver_kwargs={"scale": 28},
            )
            ax.set_title(titles[index], loc="left")
            if args.map:
                ax.set_extent([lon[0], lon[-1], lat[0], lat[-1]], crs=transform)
                ax.set_xticks(xticks, crs=transform)
                ax.set_yticks(yticks, crs=transform)
                ax.xaxis.set_major_formatter(LongitudeFormatter())
                ax.yaxis.set_major_formatter(LatitudeFormatter())
            else:
                ax.set_xlabel("Lag [days]")
                if index == 0:
                    ax.set_ylabel("Pressure [hPa]")
                ax.xaxis.set_major_locator(MultipleLocator(5))
                ax.yaxis.set_major_locator(MultipleLocator(200))
                ax.invert_yaxis()
                format_cartesian_axes(ax, x_minor=1, y_minor=50, y_margin=0)
            if arrows is not None:
                ax.quiverkey(
                    arrows, 0.74, 1.12, 2.0, r"2 m s$^{-1}$", labelpos="E",
                    coordinates="axes", fontproperties={"size": 8},
                )

        panel_box = axes[-1].get_position()
        cax = fig.add_axes([0.90, panel_box.y0, 0.018, panel_box.height])
        add_colorbar(
            fig, filled, cax=cax, name="Anomaly" if args.map else "Humidity anomaly",
            units=r"mm day$^{-1}$" if args.map else r"g kg$^{-1}$",
            ticks=[-3, -2, -1, 0, 1, 2, 3],
        )
        stem = "contourf_map_example" if args.map else "contourf_example"
        save_figure(fig, args.output_dir / stem)
        plt.close(fig)


if __name__ == "__main__":
    main()
