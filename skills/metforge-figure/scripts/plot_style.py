"""Shared axes, labels, typography, and PNG/PDF export for the plot templates."""

from pathlib import Path

from matplotlib.dates import DateLocator
from matplotlib.ticker import (
    AutoMinorLocator, FixedLocator, LinearLocator, Locator, MaxNLocator,
    MultipleLocator, NullLocator,
)


DPI = 300
SERIES_COLORS = (
    "#1f77b4", "#FFD700", "#ff7f0e", "#2ca02c", "#d62728",
    "#9467bd", "#8c564b", "#e377c2", "#7f7f7f",
)
FIGURE_STYLE = {
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
    "axes.linewidth": 0.8,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "legend.fontsize": 9,
    "legend.frameon": False,
    "lines.linewidth": 1.2,
    "pdf.fonttype": 42,
    "figure.facecolor": "white",
    "savefig.facecolor": "white",
    "savefig.transparent": False,
    "savefig.dpi": DPI,
}


def quantity_label(name, units):
    """Use explicit units, including '1' for a dimensionless quantity."""
    if not isinstance(units, str) or not units.strip():
        raise ValueError("Supply the plotted quantity's units, or '1' if dimensionless.")
    return f"{name.strip()} [{units.strip()}]"


class _MajorMidpointLocator(Locator):
    """Compute one minor tick per gap between the current major ticks."""

    def __call__(self):
        ticks = sorted(set(self.axis.get_majorticklocs()))
        midpoints = [left + (right - left) / 2 for left, right in zip(ticks, ticks[1:])]
        return self.raise_if_exceeds(midpoints)


def _set_minor_locator(axis, spacing):
    if spacing is not None:
        locator = spacing if isinstance(spacing, Locator) else MultipleLocator(spacing)
        axis.set_minor_locator(locator)
        return
    if axis.get_scale() != "linear" or not isinstance(axis.get_minor_locator(), NullLocator):
        return

    major = axis.get_major_locator()
    if isinstance(major, (DateLocator, FixedLocator)):
        axis.set_minor_locator(_MajorMidpointLocator())
    elif isinstance(major, (LinearLocator, MaxNLocator, MultipleLocator)):
        axis.set_minor_locator(AutoMinorLocator(2))


def format_cartesian_axes(
    ax, *, xlim=None, ylim=None, x_minor=None, y_minor=None, y_margin=0.05,
):
    """Fit plotted data and set minor ticks on ordinary, non-map axes.

    Set major ticks and plot the data and intervals first. A minor spacing is
    a number in axis units or an explicit Matplotlib Locator.
    """
    ax.margins(x=0, y=y_margin)
    ax.set_xlim(ax.get_xlim() if xlim is None else xlim)
    ax.set_ylim(ax.get_ylim() if ylim is None else ylim)
    _set_minor_locator(ax.xaxis, x_minor)
    _set_minor_locator(ax.yaxis, y_minor)


def save_figure(fig, stem, *, dpi=DPI):
    """Save tightly cropped PNG and PDF files with the same layout."""
    stem = Path(stem)
    stem.parent.mkdir(parents=True, exist_ok=True)
    png = stem.parent / f"{stem.name}.png"
    pdf = stem.parent / f"{stem.name}.pdf"
    extra_artists = fig.get_default_bbox_extra_artists()
    # A colorbar label can extend beyond a short axis's layout bounds.
    for ax in fig.axes:
        for label in (ax.xaxis.label, ax.yaxis.label):
            if label.get_visible() and label.get_in_layout() and label.get_text():
                extra_artists.append(label)
    for path in (png, pdf):
        fig.savefig(path, dpi=dpi, bbox_inches="tight", bbox_extra_artists=extra_artists)
    return png, pdf
