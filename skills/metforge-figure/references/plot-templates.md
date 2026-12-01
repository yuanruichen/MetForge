# Matplotlib plot templates

Use these templates when the figure needs a filled-contour panel or a series. Keep any established layout and choose the levels, domain, interval definition, and visual encodings that match the figure contract. The scripts take prepared arrays and can run as examples with synthetic input.

| Task | Template and required inputs |
| --- | --- |
| Map, Hovmöller diagram or section | [Contour template](../scripts/contourf_template.py) uses `draw_contour_panel` with coordinates, a field ordered as `(y, x)`, explicit levels and colormap. Supply `contour=(x, y, field)` and explicit contour levels for a second field. Use an optional separate `vectors=(x, y, u, v)` with thinned coordinates and components. |
| Time, lag or other 1-D series | [Series template](../scripts/series_template.py) uses `draw_series` once per curve. Pass any already calculated `bounds=(lower, upper)` in the same units and on the same coordinates. State what the interval represents in the figure or caption. |
| Common style and export | [Plot style](../scripts/plot_style.py) provides `FIGURE_STYLE` for `plt.rc_context`, unit labels such as `Precipitation [mm day⁻¹]`, the series palette and tight PNG/PDF export at 300 DPI by default. |

## Contours and vectors

Pass lon/lat coordinates with `transform=ccrs.PlateCarree()` for geographic data, and choose the display projection separately. Set the map extent and ticks explicitly. Add coastlines where they provide geographic context. For Hovmöller and pressure section plots, use ordinary axes and set axis directions explicitly. Specify contour levels and choose an appropriate sequential or centered diverging colormap. You can pass an existing project colormap by object.

For a contour-line overlay of a different quantity, identify its levels and units in the caption or legend. Thin vectors consistently and use one labeled reference arrow per scale. Comparable panels should use the same explicit quiver scale.

## Colorbars

Share a colorbar when a common scale is scientifically meaningful and the panels use the same units, level boundaries, normalization, and colormap. Consider separate bars for different shaded variables or distinct plotting ranges. Give each bar the plotted quantity and its units, using `units="1"` for a dimensionless field. Use `extend="both"` on filled contours and their colorbars.

Use `add_colorbar(fig, filled, name=..., units=..., axes=axes)` for a group with one scale. For a fixed layout, size and position a dedicated `cax` from its panel or panel group's final bounds. Align a vertical bar beside the panel or a horizontal bar below it, with room for ticks and units. In this two-panel example, `temp_filled` and `rain_filled` are drawn using their own levels and colormaps.

```python
fig.subplots_adjust(right=0.86, wspace=0.75)
fig.canvas.draw()
for ax, filled, name, units in (
    (axes[0], temp_filled, "Temperature anomaly", "K"),
    (axes[1], rain_filled, "Precipitation rate", r"mm day$^{-1}$"),
):
    bounds = ax.get_position()
    cax = fig.add_axes([bounds.x1 + 0.012, bounds.y0, 0.014, bounds.height])
    add_colorbar(fig, filled, name=name, units=units, cax=cax)
```

## Legends

Keep every legend wholly inside its subplot. Use `ax.legend()` with an interior location that leaves the key data visible. For example, use `ax.legend(loc="upper left", ncol=2)` when that corner has room for a compact two-column legend. If one legend serves several comparable panels, place it inside a suitable panel and make its scope clear.

## Series

Use matching colors and line styles for the same product or component across panels. Use thinner member curves, matching translucent intervals and a heavier black mean line when those elements are present. Mark a scientifically meaningful origin or zero line explicitly. Preserve missing values and label both axes with the actual quantities and units. Select date or lag ticks to match how the samples were defined.

## Non-map axes

- On an ordinary contour panel, the filled field sets the plot extent. Overlays can have their own grids within that view. For a section, use the sampled pressure range and set the descending axis explicitly.
- For a series, call `format_cartesian_axes(ax)` after all curves and intervals and before adding reference lines. This uses the plotted time or lag range and includes the interval bounds on the y-axis with small visual headroom. For a specified window, select the matching data and pass `xlim` or `ylim` as needed. Set major ticks before finalizing the view.
- Pass a physical minor spacing such as `x_minor=1` day or `y_minor=50` hPa when the plot calls for it. Default numeric axes use a midpoint between major ticks, including uneven fixed major ticks. Date axes place a minor tick halfway between adjacent major dates, including when the major intervals differ in length. Log axes and already configured minor locators retain their own spacing. You can also supply an explicit Matplotlib locator.

Copy the templates and shared style file together when adapting them in a notebook. From the installed skill directory, the following render three examples with the current Matplotlib environment. The map version also uses Cartopy.

```bash
python scripts/contourf_template.py example-output
python scripts/contourf_template.py example-output --map
python scripts/series_template.py example-output
```
