"""Shared labels, typography, and PNG/PDF export for the plot templates."""

from pathlib import Path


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
