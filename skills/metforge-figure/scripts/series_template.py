"""Multi-series panel with labeled units and optional supplied intervals."""

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import MultipleLocator

from plot_style import FIGURE_STYLE, SERIES_COLORS, format_cartesian_axes, quantity_label, save_figure


def draw_series(ax, x, y, *, bounds=None, band_alpha=0.15, **line_kwargs):
    """Plot one series and, when supplied, its (lower, upper) interval."""
    if np.ndim(y) != 1:
        raise ValueError("Pass one one-dimensional series per call.")
    line, = ax.plot(x, y, **line_kwargs)
    if bounds is not None:
        lower, upper = bounds
        ax.fill_between(
            x, lower, upper, color=line.get_color(), alpha=band_alpha,
            linewidth=0, zorder=line.get_zorder() - 0.1,
        )
    return line


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output_dir", type=Path)
    args = parser.parse_args()

    # Synthetic curves and intervals. Use the actual interval from an analysis.
    lag = np.arange(-15, 16)
    first = 1.5 * np.sin(lag / 5) * np.exp(-(lag / 13)**2)
    second = 1.2 * np.sin((lag - 2) / 5) * np.exp(-(lag / 12)**2)
    spread = 0.25 + 0.05 * np.cos(lag / 5)

    with plt.rc_context(FIGURE_STYLE):
        fig, ax = plt.subplots(figsize=(6.8, 3.7))
        for index, (name, curve) in enumerate((("Member A", first), ("Member B", second))):
            color = SERIES_COLORS[0] if index == 0 else SERIES_COLORS[4]
            draw_series(
                ax, lag, curve, label=name, color=color,
                bounds=(curve - spread, curve + spread),
            )
        draw_series(ax, lag, (first + second) / 2, label="Mean", color="black", linewidth=1.8)
        ax.xaxis.set_major_locator(MultipleLocator(5))
        ax.yaxis.set_major_locator(MultipleLocator(0.5))
        format_cartesian_axes(ax, x_minor=1, y_minor=0.25)
        ax.axvline(0, color="0.55", linewidth=0.7, linestyle=":")
        ax.axhline(0, color="0.35", linewidth=0.7)
        ax.set(
            xlabel="Lag [days]", ylabel=quantity_label("Illustrative anomaly", r"mm day$^{-1}$"),
        )
        ax.set_title("Example series with supplied intervals", loc="left")
        ax.legend(loc="upper left", ncol=2)
        fig.tight_layout()
        save_figure(fig, args.output_dir / "series_example")
        plt.close(fig)


if __name__ == "__main__":
    main()
