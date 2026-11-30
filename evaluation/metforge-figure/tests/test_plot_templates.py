import sys
import tempfile
import unittest
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.dates import MonthLocator, date2num
from matplotlib.ticker import LogLocator, MultipleLocator

SCRIPTS = Path(__file__).resolve().parents[3] / "skills" / "metforge-figure" / "scripts"
sys.path.insert(0, str(SCRIPTS))
from contourf_template import add_colorbar, draw_contour_panel
from plot_style import format_cartesian_axes, save_figure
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

    def test_pressure_contours_use_shaded_extent_and_preserve_axis_direction(self):
        pressure = np.array([200, 400, 600, 800, 1000])
        self.ax.invert_yaxis()
        large_x = np.linspace(-1, 6, self.x.size)
        large_pressure = np.linspace(100, 1100, pressure.size)
        draw_contour_panel(
            self.ax, self.x, pressure, self.field, levels=[-1, 2, 5], cmap="viridis",
            contour=(large_x, large_pressure, self.field), contour_levels=[0, 2, 4],
        )
        self.assertEqual(self.ax.get_xlim(), (0.0, 4.0))
        self.assertEqual(self.ax.get_ylim(), (1000.0, 200.0))
        self.ax.yaxis.set_major_locator(MultipleLocator(200))
        format_cartesian_axes(self.ax, x_minor=0.5, y_minor=50)
        self.assertIn(450.0, self.ax.get_yticks(minor=True))
        self.assertEqual(self.ax.get_ylim(), (1000.0, 200.0))

    def test_nonmap_series_extent_includes_all_curves_and_bands(self):
        draw_series(self.ax, [0, 2, 4], [3, 5, 6],
                    bounds=([2, 4, 5], [4, 7, 8]))
        draw_series(self.ax, [1, 3, 6], [5, 7, 9],
                    bounds=([3, 6, 7], [6, 8, 11]))
        self.ax.set_xticks([0, 3, 6, 9])
        format_cartesian_axes(self.ax)
        self.assertEqual(self.ax.get_xlim(), (0.0, 6.0))
        y_view = self.ax.get_ylim()
        self.assertLessEqual(y_view[0], 2)
        self.assertGreaterEqual(y_view[1], 11)
        self.ax.axvline(-10)
        self.ax.axhline(0)
        self.assertEqual(self.ax.get_xlim(), (0.0, 6.0))
        self.assertEqual(self.ax.get_ylim(), y_view)

    def test_irregular_major_ticks_and_log_minor_spacing(self):
        draw_series(self.ax, [0, 1, 3], [1, 10, 100])
        self.ax.set_xticks([0, 1, 3])
        self.ax.set_yscale("log")
        log_minor = self.ax.yaxis.get_minor_locator()
        format_cartesian_axes(self.ax)
        np.testing.assert_array_equal(self.ax.get_xticks(minor=True), [0.5, 2.0])
        self.assertIsInstance(log_minor, LogLocator)
        self.assertIs(self.ax.yaxis.get_minor_locator(), log_minor)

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
        format_cartesian_axes(self.ax)
        np.testing.assert_array_equal(self.ax.get_xlim(), date2num(dates[[0, -1]]))

    def test_daily_date_minor_ticks_do_not_overlap_major_ticks(self):
        dates = np.arange("2001-01-01", "2001-01-11", dtype="datetime64[D]")
        draw_series(self.ax, dates, np.arange(dates.size))
        format_cartesian_axes(self.ax)

        days = date2num(dates)
        np.testing.assert_array_equal(self.ax.get_xticks(), days)
        np.testing.assert_array_equal(self.ax.get_xticks(minor=True), days[:-1] + 0.5)

    def test_date_minor_ticks_follow_unequal_months_after_view_change(self):
        self.ax.xaxis.set_major_locator(MonthLocator())
        self.ax.set_xlim(date2num(np.datetime64("2000-01-01")), date2num(np.datetime64("2000-04-01")))
        format_cartesian_axes(self.ax)

        self.ax.set_xlim(date2num(np.datetime64("2000-02-01")), date2num(np.datetime64("2000-05-01")))
        midpoints = np.array(["2000-02-15T12", "2000-03-16T12", "2000-04-16T00"], dtype="datetime64[h]")
        np.testing.assert_array_equal(self.ax.get_xticks(minor=True), date2num(midpoints))
