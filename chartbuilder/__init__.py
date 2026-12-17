# Simple chartbuilder based on matplotlib library
# Homepage: https://github.com/greentracery/ChartBuilder

"""
ChartBuilder — простая объектно-ориентированная обертка над библиотекой matplotlib.
"""

from .chartbuilder import (
    Bar,
    ChartBuilder,
    ChartDataHelper,
    Hist,
    LineGraph,
    Pie,
    Scatter,
)

__version__ = '1.0'

__all__ = [
    "__version__",
    "ChartBuilder",
    "Scatter",
    "LineGraph",
    "Hist",
    "Bar",
    "Pie",
    "ChartDataHelper",
]
