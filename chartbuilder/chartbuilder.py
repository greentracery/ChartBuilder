# Simple chartbuilder based on matplotlib library
# Homepage: https://github.com/greentracery/ChartBuilder
# Requirements:
# - matplotlib
# - Pillow (PIL)
# Usage:
# p = Scatter('Main Title', 'X Axis Label', 'Y Axis Label')
# [optional] p.setSize(width, height, dpi)
# [optional] p.fileToSave('filename') # png, svg, pdf
# p.Plot(
#       p.ScatterData( dataset1 = list of tuple(s) [(x, y), ], 'Legend Label 1', 'Color 1' = ['g' | 'r' | 'b' etc ]),
#       p.ScatterData( dataset2 = list of tuple(s) [(x, y), ], 'Legend Label 2', 'Color 2' = ['g' | 'r' | 'b' etc ]),
#       p.ScatterData( dataset3 = list of tuple(s) [(x, y), ], 'Legend Label 3', 'Color 3' = ['g' | 'r' | 'b' etc ]),
#       ...
# )
# p = Pie('Main Title')
# [optional] p.setSize(width, height, dpi) # image height = count(datasets) * height
# [optional] p.fileToSave('filename') # png, svg, pdf
# p.Plot(
#       p.PieData( dataset1 = list of tuple(s) [(value , name), ], 'Pie Title 1', min_value), #items smaller than min_value will be ignored
#       p.PieData( dataset2 = list of tuple(s) [(value , name), ], 'Pie Title 2', min_value),
#       p.PieData( dataset3 = list of tuple(s) [(value , name), ], 'Pie Title 3', min_value),
#       ...
# )

from abc import ABC, abstractmethod
from collections import Counter
import math
import os
import random
from typing import Any, List, Optional, Sequence, Tuple, Union

from matplotlib import colors as mcolors
from matplotlib import pyplot as plt
from matplotlib.axes import Axes
from matplotlib.figure import Figure
from matplotlib.lines import Line2D
from PIL import Image, ImageOps


class ChartBuilder(ABC):
    """
    Abstract base class for ChartBuilder, serving as a prototype for all chart types.

    :ivar title: Main title (or supertitle) for the chart image.
    :ivar xlabel: Label text for the X-axis.
    :ivar ylabel: Label text for the Y-axis.
    :ivar filename: Destination file path for saving the rendered chart.
    :ivar imgbackground: Path to the image file used as a chart background.
    :ivar facecolor: Outer figure background color (base or CSS4 name).
    :ivar facecolor_alpha: Opacity for the outer figure background (0.0 to 1.0).
    :ivar bgcolor: Inner plot area background color (base or CSS4 name).
    :ivar bgcolor_alpha: Opacity for the inner plot area background (0.0 to 1.0).
    :ivar fontcolor: Text color for titles, axis labels, and ticks.
    :ivar grid: Flag indicating whether grid lines are displayed.
    :ivar ticks: Flag indicating whether axis ticks are displayed.
    :ivar custom_x_ticks: Custom tick labels for the X-axis.
    :ivar dpi: Image resolution in dots per inch.
    :ivar width: Image width in pixels.
    :ivar height: Image height in pixels (per subplot row).
    """

    title: Optional[str] = None
    xlabel: Optional[str] = None
    ylabel: Optional[str] = None
    filename: Optional[str] = None
    imgbackground: Optional[str] = None
    facecolor: Optional[str] = None
    facecolor_alpha: float = 1.0
    bgcolor: Optional[str] = None
    bgcolor_alpha: float = 1.0
    fontcolor: str = "black"

    grid: bool = True
    ticks: bool = True
    custom_x_ticks: Optional[list] = None

    dpi: int = 90
    width: int = 800
    height: int = 600

    margins = {
        "left": 0.084,
        "right": 0.920,
        "top": 0.900,
        "bottom": 0.092,
    }

    _COLORS = list(mcolors.BASE_COLORS.keys()) + list(mcolors.CSS4_COLORS.keys())
    _MARKERS = list(Line2D.markers.keys())

    def __init__(
        self,
        title: Optional[str] = None,
        xlabel: Optional[str] = None,
        ylabel: Optional[str] = None,
    ):
        """
        Initializes a new ChartBuilder instance.

        :param title: Main title (or supertitle) for the chart.
        :param xlabel: Label for the X-axis.
        :param ylabel: Label for the Y-axis.
        """
        self.title = title
        self.xlabel = xlabel
        self.ylabel = ylabel

    def setTitle(self, title: Optional[str] = None):
        """
        Sets the main title (or supertitle) of the chart.

        :param title: Title string or None to clear.
        """
        self.title = title

    def setXLabel(self, xlabel: Optional[str] = None):
        """
        Sets the label for the X-axis.

        :param xlabel: X-axis label string or None to clear.
        """
        self.xlabel = xlabel

    def setYLabel(self, ylabel: Optional[str] = None):
        """
        Sets the label for the Y-axis.

        :param ylabel: Y-axis label string or None to clear.
        """
        self.ylabel = ylabel

    def setSize(self, width: int, height: int, dpi: Optional[int] = None):
        """
        Sets the output image dimensions and optional resolution.

        :param width: Image width in pixels.
        :param height: Image height in pixels (per subplot row).
        :param dpi: Optional resolution in dots per inch.
        """
        self.width = width
        self.height = height
        if dpi is not None:
            self.dpi = dpi

    def fileToSave(self, filename: str):
        """
        Sets the target file path for saving the rendered chart instead of displaying it.

        :param filename: File path with extension (e.g., 'chart.png', 'chart.svg', 'chart.pdf').
        """
        self.filename = filename

    def EnableGrid(self):
        """Enables grid lines on the plot."""
        self.grid = True

    def DisableGrid(self):
        """Disables grid lines on the plot."""
        self.grid = False

    def HideTicks(self):
        """Hides tick marks and tick labels on both X and Y axes."""
        self.ticks = False

    def setXTicks(self, x_ticks: list):
        """
        Sets custom text labels for the X-axis ticks.

        :param x_ticks: List of custom tick labels matching the number of X values.
        """
        self.custom_x_ticks = x_ticks

    @staticmethod
    def _clamp_alpha(alpha: float) -> float:
        """
        Clamps an opacity value to the valid [0.0, 1.0] range.

        :param alpha: Input opacity value.
        :return: Clamped float between 0.0 and 1.0.
        """
        return max(0.0, min(1.0, float(alpha)))

    def setFaceColor(self, facecolor: str, alpha: float = 1.0):
        """
        Sets the outer figure background color and opacity.

        :param facecolor: Color name from matplotlib BASE_COLORS or CSS4_COLORS.
        :param alpha: Opacity level from 0.0 (transparent) to 1.0 (opaque).
        """
        if facecolor in self._COLORS:
            self.facecolor = facecolor
            self.facecolor_alpha = self._clamp_alpha(alpha)

    def setBgColor(self, bgcolor: str, alpha: float = 1.0):
        """
        Sets the inner plot area background color and opacity.

        :param bgcolor: Color name from matplotlib BASE_COLORS or CSS4_COLORS.
        :param alpha: Opacity level from 0.0 (transparent) to 1.0 (opaque).
        """
        if bgcolor in self._COLORS:
            self.bgcolor = bgcolor
            self.bgcolor_alpha = self._clamp_alpha(alpha)

    def setBgImage(self, filename: str):
        """
        Sets the path to an image file to be rendered as the plot background.

        :param filename: Path to the background image file.
        """
        self.imgbackground = filename

    def setFontColor(self, fontcolor: str):
        """
        Sets the font color for titles, axis labels, and tick labels.

        :param fontcolor: Color name from matplotlib BASE_COLORS or CSS4_COLORS.
        """
        if fontcolor in self._COLORS:
            self.fontcolor = fontcolor

    def getMarkersList(self) -> list:
        """
        Returns a copy of all available matplotlib marker identifiers.

        :return: List of valid marker strings/codes.
        """
        return list(self._MARKERS)

    def getColorsList(self) -> list:
        """
        Returns a copy of all available matplotlib color names.

        :return: List of valid color name strings.
        """
        return list(self._COLORS)

    @classmethod
    def get_random_color(cls) -> str:
        """
        Selects a random color name from the supported color palette.

        :return: Random color name string.
        """
        return random.choice(cls._COLORS)

    @staticmethod
    def is_sequence(obj: Any) -> bool:
        """
        Checks whether the given object is a standard collection (list, tuple, set, dict).

        :param obj: Object to inspect.
        :return: True if obj is a collection, False otherwise.
        """
        return isinstance(obj, (list, tuple, set, dict))

    def showbgimage(
        self,
        ax: Axes,
        minmax: Optional[Tuple[float, float, float, float]] = None,
        aspect: str = "auto",
    ):
        """
        Reads the configured background image file and renders it onto the given Axes.

        :param ax: Target matplotlib Axes instance.
        :param minmax: Optional bounding box tuple (min_x, max_x, min_y, max_y).
        :param aspect: Aspect ratio mode ('auto' or 'equal').
        """
        if not self.imgbackground:
            return
        try:
            img = plt.imread(self.imgbackground)
            if minmax is not None:
                extent = list(minmax)
            else:
                extent = [0, self.width / self.dpi, 0, self.height / self.dpi]
            ax.imshow(
                img,
                interpolation="antialiased",
                aspect=aspect,
                extent=extent,
                zorder=0,
            )
        except (FileNotFoundError, OSError, ValueError):
            pass

    def _create_figure(self, rows: int = 1, adjust_margins: bool = True) -> Figure:
        """
        Creates and initializes a matplotlib Figure with configured size, DPI, and face color.

        :param rows: Number of vertical subplot rows (scales total figure height).
        :param adjust_margins: Whether to apply default subplot margins.
        :return: Configured matplotlib Figure instance.
        """
        rows = max(1, rows)
        fig = plt.figure(
            dpi=self.dpi,
            figsize=(self.width / self.dpi, (rows * self.height) / self.dpi),
        )
        if self.facecolor is not None:
            fig.patch.set_facecolor(self.facecolor)
            fig.patch.set_alpha(self.facecolor_alpha)

        if adjust_margins:
            fig.subplots_adjust(**self.margins)

        return fig

    def _configure_axes(
        self,
        ax: Axes,
        subplot_title: Optional[str] = None,
        is_single_plot: bool = True,
    ):
        """
        Applies background color, background image, grid, titles, labels, and ticks to an Axes.

        :param ax: Target matplotlib Axes instance.
        :param subplot_title: Optional title specific to this subplot.
        :param is_single_plot: If True, uses self.title when subplot_title is None.
        """
        if self.bgcolor is not None:
            ax.set_facecolor(self.bgcolor)
            ax.patch.set_alpha(self.bgcolor_alpha)

        if self.imgbackground is not None:
            min_x, max_x = ax.get_xlim()
            min_y, max_y = ax.get_ylim()
            self.showbgimage(ax, (min_x, max_x, min_y, max_y))

        ax.grid(self.grid)

        if subplot_title is not None:
            ax.set_title(subplot_title, color=self.fontcolor)
        elif is_single_plot and self.title is not None:
            ax.set_title(self.title, color=self.fontcolor)

        if self.xlabel is not None:
            ax.set_xlabel(self.xlabel, color=self.fontcolor)
        if self.ylabel is not None:
            ax.set_ylabel(self.ylabel, color=self.fontcolor)

        if not self.ticks:
            ax.set_xticks([])
            ax.set_yticks([])
        else:
            ax.tick_params(axis="x", colors=self.fontcolor)
            ax.tick_params(axis="y", colors=self.fontcolor)

    def _finalize_plot(self, fig: Figure, use_suptitle: bool = False):
        """
        Applies figure supertitle, saves or displays the plot, and closes the figure to free memory.

        :param fig: Rendered matplotlib Figure instance.
        :param use_suptitle: Whether to render self.title as a figure-wide supertitle.
        """
        if use_suptitle and self.title is not None:
            fig.suptitle(self.title, color=self.fontcolor)

        try:
            if self.filename is not None:
                fig.savefig(self.filename)
            else:
                plt.show()
        finally:
            plt.close(fig)

    @abstractmethod
    def Plot(self, *data):
        """
        Builds and renders (or saves) the chart from the provided data objects.

        :param data: One or more chart-specific data container instances.
        """
        pass


class Scatter(ChartBuilder):
    """
    ChartBuilder implementation for rendering 2D Scatter plots.
    """

    class ScatterData:
        """
        Data container representing a single point series for a Scatter plot.

        :ivar dataset: List of (x, y) coordinate tuples.
        :ivar label: Legend label for this point series.
        :ivar color: Color name for the points.
        :ivar marker: Marker style identifier.
        """

        def __init__(
            self,
            dataset: Sequence[Tuple[float, float]],
            label: Optional[str] = None,
            color: Optional[str] = None,
            marker: Optional[str] = None,
        ):
            """
            Initializes a ScatterData series.

            :param dataset: Sequence of (x, y) coordinate pairs.
            :param label: Optional legend label for the series.
            :param color: Optional color name; defaults to a random color if omitted or invalid.
            :param marker: Optional marker style; defaults to the first available marker if invalid.
            """
            self.dataset = list(dataset) if dataset is not None else []
            self.label = label
            self.color = (
                color
                if color in ChartBuilder._COLORS
                else ChartBuilder.get_random_color()
            )
            self.marker = (
                marker
                if marker in ChartBuilder._MARKERS
                else ChartBuilder._MARKERS[0]
            )

    def Plot(self, *data: ScatterData):
        """
        Builds and renders (or saves) a Scatter plot from one or more ScatterData sets.

        :param data: Variable number of ScatterData instances.
        """
        fig = self._create_figure(rows=1)
        ax = fig.add_subplot(1, 1, 1)
        has_legend = False

        for item in data:
            if isinstance(item, self.ScatterData) and item.dataset:
                valid_points = [
                    pt for pt in item.dataset if self.is_sequence(pt) and len(pt) == 2
                ]
                if not valid_points:
                    continue
                x = [pt[0] for pt in valid_points]
                y = [pt[1] for pt in valid_points]

                if item.label is not None:
                    ax.scatter(
                        x,
                        y,
                        label=item.label,
                        color=item.color,
                        marker=item.marker,
                        zorder=2,
                    )
                    has_legend = True
                else:
                    ax.scatter(x, y, color=item.color, marker=item.marker, zorder=2)

        self._configure_axes(ax, is_single_plot=True)
        if has_legend:
            ax.legend()

        self._finalize_plot(fig, use_suptitle=False)


class LineGraph(ChartBuilder):
    """
    ChartBuilder implementation for rendering 2D Line graphs.
    """

    class LineData:
        """
        Data container representing a single line series for a LineGraph.

        :ivar dataset: List of (x, y) coordinate tuples sorted by X.
        :ivar label: Legend label for this line series.
        :ivar color: Color name for the line.
        """

        def __init__(
            self,
            dataset: Sequence[Tuple[float, float]],
            label: Optional[str] = None,
            color: Optional[str] = None,
        ):
            """
            Initializes a LineData series and sorts points by X coordinate.

            :param dataset: Sequence of (x, y) coordinate pairs.
            :param label: Optional legend label for the line.
            :param color: Optional line color name; defaults to a random color if omitted or invalid.
            """
            raw_data = list(dataset) if dataset is not None else []
            self.dataset = ChartDataHelper.data_sort_by_x(raw_data)
            self.label = label
            self.color = (
                color
                if color in ChartBuilder._COLORS
                else ChartBuilder.get_random_color()
            )

    def Plot(self, *data: LineData):
        """
        Builds and renders (or saves) a LineGraph from one or more LineData sets.

        :param data: Variable number of LineData instances.
        """
        fig = self._create_figure(rows=1)
        ax = fig.add_subplot(1, 1, 1)
        has_legend = False

        for item in data:
            if isinstance(item, self.LineData) and item.dataset:
                valid_points = [
                    pt for pt in item.dataset if self.is_sequence(pt) and len(pt) == 2
                ]
                if not valid_points:
                    continue
                x = [pt[0] for pt in valid_points]
                y = [pt[1] for pt in valid_points]

                if item.label is not None:
                    ax.plot(x, y, label=item.label, color=item.color, zorder=2)
                    has_legend = True
                else:
                    ax.plot(x, y, color=item.color, zorder=2)

        self._configure_axes(ax, is_single_plot=True)
        if has_legend:
            ax.legend()

        self._finalize_plot(fig, use_suptitle=False)


class Hist(ChartBuilder):
    """
    ChartBuilder implementation for rendering vertically stacked Histograms.
    """

    class HistData:
        """
        Data container representing a single histogram distribution.

        :ivar values: List of numeric values to bin.
        :ivar step: Bin width step.
        :ivar hist_title: Title for this individual histogram subplot.
        :ivar color: Fill color name for the histogram bars.
        """

        def __init__(
            self,
            dataset: Sequence[Union[int, float]],
            step: Union[int, float] = 10,
            hist_title: Optional[str] = None,
            color: Optional[str] = None,
        ):
            """
            Initializes a HistData container.

            :param dataset: Sequence of numeric values.
            :param step: Width of each histogram bin (must be > 0, defaults to 10).
            :param hist_title: Optional title for the histogram subplot.
            :param color: Optional bar color name; defaults to a random color if omitted or invalid.
            """
            self.values = list(dataset) if dataset is not None else []
            self.step = step if step > 0 else 10
            self.hist_title = hist_title
            self.color = (
                color
                if color in ChartBuilder._COLORS
                else ChartBuilder.get_random_color()
            )

    def Plot(self, *data: HistData):
        """
        Builds and renders (or saves) one or more vertically stacked Histograms.

        :param data: Variable number of HistData instances.
        """
        valid_items = [d for d in data if isinstance(d, self.HistData) and d.values]
        if not valid_items:
            return

        diag_cnt = len(valid_items)
        fig = self._create_figure(rows=diag_cnt)

        for idx, item in enumerate(valid_items, start=1):
            ax = fig.add_subplot(diag_cnt, 1, idx)

            min_val = math.floor(min(item.values))
            max_val = math.ceil(max(item.values))
            bins = []
            curr = float(min_val - 1)
            while curr <= max_val + item.step:
                bins.append(curr)
                curr += item.step

            ax.hist(
                item.values,
                bins=bins,
                histtype="bar",
                rwidth=0.8,
                color=item.color,
                zorder=2,
            )
            self._configure_axes(ax, subplot_title=item.hist_title, is_single_plot=False)

        self._finalize_plot(fig, use_suptitle=True)


class Bar(ChartBuilder):
    """
    ChartBuilder implementation for rendering vertically stacked Bar charts.
    """

    class BarData:
        """
        Data container representing a single Bar chart dataset.

        :ivar x_values: Sorted list of X-axis categories or positions.
        :ivar y_values: List of corresponding bar heights.
        :ivar bar_title: Title for this individual bar chart subplot.
        :ivar color: Fill color name for the bars.
        """

        def __init__(
            self,
            dataset: Sequence[Tuple[Union[int, float, str], Union[int, float]]],
            bar_title: Optional[str] = None,
            color: Optional[str] = None,
        ):
            """
            Initializes a BarData container and sorts entries by X value.

            :param dataset: Sequence of (x, y) pairs.
            :param bar_title: Optional title for the bar chart subplot.
            :param color: Optional bar color name; defaults to a random color if omitted or invalid.
            """
            raw_data = list(dataset) if dataset is not None else []
            sorted_data = ChartDataHelper.data_sort_by_x(raw_data)
            self.x_values = [item[0] for item in sorted_data]
            self.y_values = [item[1] for item in sorted_data]
            self.bar_title = bar_title
            self.color = (
                color
                if color in ChartBuilder._COLORS
                else ChartBuilder.get_random_color()
            )

    def Plot(self, *data: BarData):
        """
        Builds and renders (or saves) one or more vertically stacked Bar charts.

        :param data: Variable number of BarData instances.
        """
        valid_items = [d for d in data if isinstance(d, self.BarData) and d.x_values]
        if not valid_items:
            return

        diag_cnt = len(valid_items)
        fig = self._create_figure(rows=diag_cnt)

        for idx, item in enumerate(valid_items, start=1):
            ax = fig.add_subplot(diag_cnt, 1, idx)
            ax.bar(item.x_values, item.y_values, color=item.color, zorder=2)

            self._configure_axes(ax, subplot_title=item.bar_title, is_single_plot=False)

            if self.ticks and self.custom_x_ticks is not None:
                if len(self.custom_x_ticks) == len(item.x_values):
                    ax.set_xticks(item.x_values)
                    ax.set_xticklabels(self.custom_x_ticks)
                else:
                    ax.set_xlabel(
                        "Error: count of custom x-ticks and count of values doesn't match",
                        color=self.fontcolor,
                    )

        self._finalize_plot(fig, use_suptitle=True)


class Pie(ChartBuilder):
    """
    ChartBuilder implementation for rendering vertically stacked Pie charts.

    :ivar custom_item_names: Optional list of custom labels overriding sector names.
    """

    custom_item_names: Optional[list] = None

    class PieData:
        """
        Data container representing a single Pie chart dataset.

        :ivar values: Sorted list of numeric sector values.
        :ivar labels: List of sector names corresponding to values.
        :ivar minvalue: Minimum absolute threshold derived from minpercent.
        :ivar pie_title: Title for this individual pie chart subplot.
        """

        def __init__(
            self,
            dataset: Sequence[Tuple[Union[int, float], str]],
            pie_title: Optional[str] = None,
            minpercent: Union[int, float] = 0,
        ):
            """
            Initializes a PieData container and sorts sectors by numeric value.

            :param dataset: Sequence of (value, name) tuples.
            :param pie_title: Optional title for the pie chart subplot.
            :param minpercent: Minimum percentage threshold (0-100); smaller sectors are excluded.
            """
            raw_data = list(dataset) if dataset is not None else []
            sorted_data = ChartDataHelper.data_sort_by_x(raw_data)
            self.values = [item[0] for item in sorted_data]
            self.labels = [str(item[1]) for item in sorted_data]
            total = sum(self.values)
            self.minvalue = (minpercent * total / 100.0) if total > 0 else 0.0
            self.pie_title = pie_title

    def setXTicks(self, x_ticks: list):
        """No-op override: X-axis ticks are not applicable to Pie charts."""
        pass

    def EnableGrid(self):
        """No-op override: Grid lines are not applicable to Pie charts."""
        pass

    def DisableGrid(self):
        """No-op override: Grid lines are not applicable to Pie charts."""
        pass

    def HideTicks(self):
        """No-op override: Axis ticks are not applicable to Pie charts."""
        pass

    def setItemNames(self, item_names: list):
        """
        Sets custom sector names to override the labels stored in PieData.

        :param item_names: List of custom sector name strings.
        """
        self.custom_item_names = item_names

    def Plot(self, *data: PieData):
        """
        Builds and renders (or saves) one or more vertically stacked Pie charts.

        :param data: Variable number of PieData instances.
        """
        valid_items = [d for d in data if isinstance(d, self.PieData) and d.values]
        if not valid_items:
            return

        diag_cnt = len(valid_items)
        fig = self._create_figure(rows=diag_cnt, adjust_margins=False)

        for idx, item in enumerate(valid_items, start=1):
            current_labels = list(item.labels)
            if (
                self.custom_item_names is not None
                and len(self.custom_item_names) == len(current_labels)
            ):
                current_labels = list(self.custom_item_names)

            filtered = [
                (val, lbl)
                for val, lbl in zip(item.values, current_labels)
                if val >= item.minvalue
            ]
            if not filtered:
                continue

            values = [pair[0] for pair in filtered]
            labels = [pair[1] for pair in filtered]
            total = sum(values)
            if total <= 0:
                continue

            legend_labels = [
                "{0} ({1:.1%})".format(lbl, val / total)
                for lbl, val in zip(labels, values)
            ]

            ax = fig.add_subplot(diag_cnt, 1, idx)
            if self.bgcolor is not None:
                ax.set_facecolor(self.bgcolor)
                ax.patch.set_alpha(self.bgcolor_alpha)

            ax.pie(values, autopct="%1.1f%%", shadow=True, startangle=90)
            ax.axis("equal")
            ax.legend(
                bbox_to_anchor=(-0.16, 0.45, 0.25, 0.25),
                loc="best",
                labels=legend_labels,
            )

            if self.imgbackground is not None:
                min_x, max_x = ax.get_xlim()
                min_y, max_y = ax.get_ylim()
                self.showbgimage(ax, (min_x, max_x, min_y, max_y), aspect="equal")

            if item.pie_title is not None:
                ax.set_title(item.pie_title, color=self.fontcolor)

        self._finalize_plot(fig, use_suptitle=True)


class ChartDataHelper:
    """
    Utility class providing static helper methods for data preprocessing and image preparation.
    """

    @staticmethod
    def data_count(src_data: Sequence) -> List[Tuple[Any, int]]:
        """
        Counts the number of occurrences for each unique element in the sequence in O(N) time.

        :param src_data: Input sequence of hashable items.
        :return: List of (element, count) tuples.
        """
        return list(Counter(src_data).items())

    @staticmethod
    def data_sort_by_x(x_y_data: Sequence[Sequence]) -> list:
        """
        Sorts a sequence of pairs (tuples or lists) by their first element (X).

        :param x_y_data: Sequence of 2-element sequences.
        :return: New list sorted in ascending order by the first element.
        """
        return sorted(x_y_data, key=lambda v: v[0])

    @staticmethod
    def data_sort_by_y(x_y_data: Sequence[Sequence]) -> list:
        """
        Sorts a sequence of pairs (tuples or lists) by their second element (Y).

        :param x_y_data: Sequence of 2-element sequences.
        :return: New list sorted in ascending order by the second element.
        """
        return sorted(x_y_data, key=lambda v: v[1])

    @staticmethod
    def data_percentage(
        counted_data: Sequence[Tuple[Any, Union[int, float]]]
    ) -> List[Tuple[Any, float]]:
        """
        Converts raw item counts into percentage shares rounded to 2 decimal places.

        :param counted_data: Sequence of (element, count) tuples.
        :return: List of (element, percentage) tuples.
        """
        items = list(counted_data)
        total_sum = sum(val[1] for val in items)
        if total_sum == 0:
            return [(val[0], 0.0) for val in items]
        return [(val[0], round((val[1] * 100.0) / total_sum, 2)) for val in items]

    @staticmethod
    def data_to_ranges(
        src_data: Sequence[Union[int, float]],
        step: Union[int, float] = 10,
    ) -> List[Tuple[Union[int, float], Union[int, float]]]:
        """
        Maps each numeric value in the source sequence to its corresponding range bin (start, end).

        :param src_data: Sequence of numeric values.
        :param step: Width of each range interval (must be > 0).
        :return: List of (bin_start, bin_end) tuples for each matching value.
        """
        if not src_data or step <= 0:
            return []
        min_val = math.floor(min(src_data))
        max_val = math.ceil(max(src_data))
        bins = []
        curr = min_val - 1
        while curr < max_val + step:
            bins.append(curr)
            curr += step
        return [
            (b, b + step)
            for b in bins
            for value in src_data
            if b <= value < b + step
        ]

    @staticmethod
    def map_prepare(mapfile: str) -> Tuple[str, int, int, List[Tuple[int, int]]]:
        """
        Prepares a map image for use as a Scatter plot background by adding compensated white borders.

        :param mapfile: Path to the source map image file.
        :return: Tuple of (prepared_file_path, original_width, original_height, corner_points).
        """
        axis_margin_ratio = 20
        abs_mapfile_path = os.path.abspath(mapfile)
        abs_folder = os.path.dirname(abs_mapfile_path)

        with Image.open(abs_mapfile_path) as im:
            width, height = im.size
            border = int(max(width, height) / axis_margin_ratio)
            img = ImageOps.expand(im, border=border, fill="#ffffff")
            new_width, new_height = img.size

            pad_x = int(width + 2 * (width / axis_margin_ratio))
            pad_y = int(height + 2 * (height / axis_margin_ratio))

            crops = (
                (new_width - pad_x) // 2,
                (new_height - pad_y) // 2,
                new_width - (new_width - pad_x) // 2,
                new_height - (new_height - pad_y) // 2,
            )
            img2 = img.crop(crops)
            out_path = os.path.join(
                abs_folder, "prepared_map_{0}_{1}.jpg".format(width, height)
            )
            img2.save(out_path, quality=80)

        corner_points = [(0, 0), (0, height), (width, 0), (width, height)]
        return out_path, width, height, corner_points

    @staticmethod
    def data_crop(
        src_data: Sequence[Tuple[float, float]],
        min_x: float,
        min_y: float,
        max_x: float,
        max_y: float,
    ) -> List[Tuple[float, float]]:
        """
        Filters out 2D coordinate points lying outside the specified bounding box.

        :param src_data: Sequence of (x, y) coordinate tuples.
        :param min_x: Exclusive lower bound for X.
        :param min_y: Exclusive lower bound for Y.
        :param max_x: Exclusive upper bound for X.
        :param max_y: Exclusive upper bound for Y.
        :return: List of (x, y) tuples strictly inside the bounding box.
        """
        return [
            item
            for item in src_data
            if min_x < item[0] < max_x and min_y < item[1] < max_y
        ]
