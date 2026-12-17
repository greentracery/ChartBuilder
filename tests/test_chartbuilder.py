import os
import tempfile
import unittest

import matplotlib

# Используем Agg для запуска тестов без GUI/монитора
matplotlib.use("Agg")

from PIL import Image

from chartbuilder import (
    Bar,
    ChartBuilder,
    ChartDataHelper,
    Hist,
    LineGraph,
    Pie,
    Scatter,
)


class TestChartBuilderBase(unittest.TestCase):
    """Тесты базового класса ChartBuilder и общих настроек."""

    def test_abstract_instantiation_forbidden(self):
        with self.assertRaises(TypeError):
            ChartBuilder()

    def test_setters_and_clamping(self):
        chart = Scatter("Init Title", "X", "Y")
        self.assertEqual(chart.title, "Init Title")
        self.assertEqual(chart.xlabel, "X")
        self.assertEqual(chart.ylabel, "Y")

        chart.setTitle("New Title")
        chart.setXLabel("New X")
        chart.setYLabel("New Y")
        self.assertEqual(chart.title, "New Title")
        self.assertEqual(chart.xlabel, "New X")
        self.assertEqual(chart.ylabel, "New Y")

        chart.setSize(1024, 768, dpi=150)
        self.assertEqual(chart.width, 1024)
        self.assertEqual(chart.height, 768)
        self.assertEqual(chart.dpi, 150)

        chart.DisableGrid()
        self.assertFalse(chart.grid)
        chart.EnableGrid()
        self.assertTrue(chart.grid)

        chart.HideTicks()
        self.assertFalse(chart.ticks)

        # Проверка ограничения alpha в диапазоне [0.0, 1.0]
        chart.setFaceColor("white", alpha=1.5)
        self.assertEqual(chart.facecolor, "white")
        self.assertEqual(chart.facecolor_alpha, 1.0)

        chart.setBgColor("black", alpha=-0.5)
        self.assertEqual(chart.bgcolor, "black")
        self.assertEqual(chart.bgcolor_alpha, 0.0)

        # Игнорирование несуществующих цветов
        chart.setFaceColor("non_existent_color_123")
        self.assertEqual(chart.facecolor, "white")

        chart.setFontColor("red")
        self.assertEqual(chart.fontcolor, "red")

    def test_lists_and_sequences(self):
        chart = Scatter()
        colors = chart.getColorsList()
        markers = chart.getMarkersList()
        self.assertIsInstance(colors, list)
        self.assertGreater(len(colors), 10)
        self.assertIsInstance(markers, list)
        self.assertGreater(len(markers), 5)

        self.assertTrue(ChartBuilder.is_sequence([1, 2]))
        self.assertTrue(ChartBuilder.is_sequence((1, 2)))
        self.assertTrue(ChartBuilder.is_sequence({1, 2}))
        self.assertFalse(ChartBuilder.is_sequence(123))
        self.assertFalse(ChartBuilder.is_sequence("abc"))


class TestChartTypes(unittest.TestCase):
    """Тесты генерации всех 5 типов диаграмм и сохранения в файл."""

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()

    def tearDown(self):
        self.temp_dir.cleanup()

    def _get_out_path(self, filename):
        return os.path.join(self.temp_dir.name, filename)

    def test_scatter_plot(self):
        out_file = self._get_out_path("scatter.png")
        chart = Scatter("Scatter Test", "X", "Y")
        chart.setFaceColor("lightgray", 0.8)
        chart.setBgColor("white", 1.0)
        chart.fileToSave(out_file)

        chart.Plot(
            chart.ScatterData([(1, 2), (2, 4), (3, 1)], label="Series 1", color="blue", marker="o"),
            chart.ScatterData([(2, 3), (4, 5)], color="red"),
        )
        self.assertTrue(os.path.exists(out_file))
        self.assertGreater(os.path.getsize(out_file), 0)

    def test_line_graph_sorting_and_plot(self):
        out_file = self._get_out_path("line.png")
        chart = LineGraph("Line Test", "Time", "Value")
        chart.fileToSave(out_file)

        # Передаем неотсортированные по X данные
        line_data = chart.LineData([(3, 30), (1, 10), (2, 20)], label="Trend", color="green")
        self.assertEqual(line_data.dataset, [(1, 10), (2, 20), (3, 30)])

        chart.Plot(line_data)
        self.assertTrue(os.path.exists(out_file))
        self.assertGreater(os.path.getsize(out_file), 0)

    def test_hist_plot_int_and_float(self):
        out_file = self._get_out_path("hist.png")
        chart = Hist("Hist Test", "Bins", "Count")
        chart.fileToSave(out_file)

        chart.Plot(
            chart.HistData([1, 2, 5, 12, 15, 22, 28], step=10, hist_title="Integers"),
            chart.HistData([0.5, 1.2, 2.7, 3.1, 4.8], step=1.5, hist_title="Floats"),
            chart.HistData([], step=5),  # Пустой набор должен безопасно пропускаться
        )
        self.assertTrue(os.path.exists(out_file))
        self.assertGreater(os.path.getsize(out_file), 0)

    def test_bar_plot_with_custom_xticks(self):
        out_file = self._get_out_path("bar.png")
        chart = Bar("Bar Test", "Quarter", "Sales")
        chart.setXTicks(["Q1", "Q2", "Q3"])
        chart.fileToSave(out_file)

        chart.Plot(
            chart.BarData([(2, 200), (1, 100), (3, 150)], bar_title="2026", color="navy")
        )
        self.assertTrue(os.path.exists(out_file))
        self.assertGreater(os.path.getsize(out_file), 0)

    def test_pie_plot_and_non_mutation(self):
        out_file = self._get_out_path("pie.png")
        chart = Pie("Pie Test")
        chart.fileToSave(out_file)

        pie_data = chart.PieData(
            [(50, "A"), (30, "B"), (15, "C"), (5, "Small")],
            pie_title="Market Share",
            minpercent=10,
        )
        # Проверяем, что исходные данные в PieData не мутируются после Plot()
        original_values = list(pie_data.values)
        original_labels = list(pie_data.labels)

        chart.Plot(pie_data)
        self.assertTrue(os.path.exists(out_file))
        self.assertGreater(os.path.getsize(out_file), 0)
        self.assertEqual(pie_data.values, original_values)
        self.assertEqual(pie_data.labels, original_labels)

    def test_background_image(self):
        bg_path = self._get_out_path("bg.png")
        out_file = self._get_out_path("scatter_bg.png")

        # Создаем тестовую картинку-подложку
        img = Image.new("RGB", (100, 100), color="yellow")
        img.save(bg_path)

        chart = Scatter("With BG")
        chart.setBgImage(bg_path)
        chart.fileToSave(out_file)
        chart.Plot(chart.ScatterData([(10, 10), (50, 50)]))

        self.assertTrue(os.path.exists(out_file))


class TestChartDataHelper(unittest.TestCase):
    """Тесты статических методов предобработки данных ChartDataHelper."""

    def test_data_count(self):
        res = dict(ChartDataHelper.data_count(["a", "b", "a", "c", "a"]))
        self.assertEqual(res, {"a": 3, "b": 1, "c": 1})

    def test_sorting(self):
        data = [(3, 10), (1, 30), (2, 20)]
        self.assertEqual(ChartDataHelper.data_sort_by_x(data), [(1, 30), (2, 20), (3, 10)])
        self.assertEqual(ChartDataHelper.data_sort_by_y(data), [(3, 10), (2, 20), (1, 30)])

    def test_data_percentage(self):
        counted = [("A", 1), ("B", 3)]
        self.assertEqual(ChartDataHelper.data_percentage(counted), [("A", 25.0), ("B", 75.0)])
        self.assertEqual(ChartDataHelper.data_percentage([("A", 0)]), [("A", 0.0)])

    def test_data_to_ranges(self):
        ranges = ChartDataHelper.data_to_ranges([5, 15], step=10)
        self.assertEqual(ranges, [(4, 14), (14, 24)])
        self.assertEqual(ChartDataHelper.data_to_ranges([]), [])

    def test_data_crop(self):
        points = [(0, 0), (5, 5), (10, 10), (3, 7)]
        cropped = ChartDataHelper.data_crop(points, 1, 1, 9, 9)
        self.assertEqual(cropped, [(5, 5), (3, 7)])

    def test_map_prepare(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            src_map = os.path.join(tmp_dir, "map.png")
            Image.new("RGB", (200, 100), color="green").save(src_map)

            out_path, width, height, corners = ChartDataHelper.map_prepare(src_map)
            self.assertEqual(width, 200)
            self.assertEqual(height, 100)
            self.assertEqual(corners, [(0, 0), (0, 100), (200, 0), (200, 100)])
            self.assertTrue(os.path.exists(out_path))


if __name__ == "__main__":
    unittest.main()
