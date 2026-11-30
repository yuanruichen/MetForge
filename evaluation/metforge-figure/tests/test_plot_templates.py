import sys
import tempfile
import unittest
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt

SCRIPTS = Path(__file__).resolve().parents[3] / "skills" / "metforge-figure" / "scripts"
sys.path.insert(0, str(SCRIPTS))
from contourf_template import add_colorbar, draw_contour_panel
from plot_style import save_figure
from series_template import draw_series


class PlotTemplateTests(unittest.TestCase):
    def setUp(self):
        self.fig, self.ax = plt.subplots()
        self.addCleanup(plt.close, self.fig)
        self.x = np.linspace(0, 4, 5)
        self.y = np.linspace(-2, 2, 5)
        self.field = self.y[:, None] + self.x

    def test_filled_contours_and_colorbar_extend_both_ends_with_units(self):
        filled, lines, arrows = draw_contour_panel(
            self.ax, self.x, self.y, self.field, levels=[-1, 0, 1, 3],
            cmap="RdBu_r", contour_levels=[0, 2, 4],
            vectors=(self.x[::2], self.y[::2], np.ones((3, 3)), np.zeros((3, 3))),
        )
        bar = add_colorbar(self.fig, filled, name="Tendency", units="W m$^{-2}$", axes=self.ax)
        self.assertEqual((filled.extend, bar.extend), ("both", "both"))
        self.assertEqual(bar.ax.get_ylabel(), "Tendency [W m$^{-2}$]")
        self.assertEqual(list(lines.levels), [0, 2, 4])
        self.assertIsNotNone(arrows)

    def test_colorbar_requires_units_and_accepts_dimensionless_values(self):
        filled, lines, arrows = draw_contour_panel(
            self.ax, self.x, self.y, self.field, levels=[-1, 2, 5], cmap="viridis"
        )
        self.assertIsNone(lines)
        self.assertIsNone(arrows)
        with self.assertRaises(ValueError):
            add_colorbar(self.fig, filled, name="Fraction", units=" ", axes=self.ax)
        self.assertEqual(len(self.fig.axes), 1)
        bar = add_colorbar(
            self.fig, filled, name="Fraction", units="1", axes=self.ax, orientation="horizontal"
        )
        self.assertEqual(bar.ax.get_xlabel(), "Fraction [1]")
        self.assertEqual(bar.extend, "both")

    def test_contour_overlay_can_use_its_own_grid(self):
        x2, y2 = self.x[::2], self.y[::2]
        overlay = y2[:, None] - x2
        _, lines, arrows = draw_contour_panel(
            self.ax, self.x, self.y, self.field, levels=[-1, 2, 5], cmap="viridis",
            contour=(x2, y2, overlay), contour_levels=[-3, 0, 1],
        )
        self.assertEqual(list(lines.levels), [-3, 0, 1])
        self.assertIsNone(arrows)

    def test_tight_export_includes_long_colorbar_label(self):
        self.fig.set_size_inches(4.5, 2.0)
        self.fig.subplots_adjust(right=0.70)
        filled, _, _ = draw_contour_panel(
            self.ax, self.x, self.y, self.field, levels=[-1, 2, 5], cmap="viridis"
        )
        cax = self.fig.add_axes([0.78, 0.40, 0.03, 0.22])
        bar = add_colorbar(
            self.fig, filled, cax=cax, name="Vertically integrated horizontal transport",
            units="mm day$^{-1}$",
        )
        self.fig.canvas.draw()
        renderer = self.fig.canvas.get_renderer()
        label_height = bar.ax.yaxis.label.get_window_extent(renderer).height / self.fig.dpi
        with tempfile.TemporaryDirectory() as tmp:
            png, pdf = save_figure(self.fig, Path(tmp) / "contour", dpi=120)
            self.assertGreater(plt.imread(png).shape[0], label_height * 120)
            self.assertEqual(pdf.read_bytes()[:5], b"%PDF-")

    def test_series_preserves_supplied_bounds_color_and_missing_values(self):
        dates = np.arange("2001-01-01", "2001-01-06", dtype="datetime64[D]")
        values = np.array([1.0, 2.0, np.nan, 3.0, 4.0])
        line = draw_series(
            self.ax, dates, values, label="Experiment", color="#1f77b4",
            bounds=(values - 0.2, values + 0.3),
        )
        self.assertEqual(line.get_label(), "Experiment")
        self.assertEqual(line.get_color(), "#1f77b4")
        np.testing.assert_equal(line.get_ydata(), values)
        self.assertEqual(len(self.ax.collections), 1)
        self.assertEqual(len(self.ax.collections[0].get_paths()), 2)
