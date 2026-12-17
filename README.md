# ChartBuilder

_Simple module for building charts &amp; diagrams, based on matplotlib library_

This library simplifies basic plot rendering by hiding the complex matplotlib API.

Библиотека упрощает базовую отрисовку графиков, пряча сложный API matplotlib.

## Requirements:

    - Python >= 3.6

    - matplotlib
    
    - pillow

### Preparing:
    
    - Install package: pip install dist/ChartBuilder-[version].tar.gz
    
    - Or copy required files manually in your project folder & install requirements


### Build:

```python3 setup.py sdist``` (or ```python3 -m build --sdist```).


### Tests:

```python3 -m unittest discover -s tests``` 

## Usage:

```python
    
    from chartbuilder.chartbuilder import Scatter, Pie, Bar, LineGraph, Hist, ChartDataHelper as CDH
    
```

### 1. Scatter Diagram with multiple data source:

```python
    
    p1 = Scatter('Sample 1 - Scatter', 'Value X', 'Value Y')
    
    p1.setFaceColor('darkgray', alpha = 0.5)    ## Optional, set background color (base colors or CSS4)
    
    p1.setBgColor('whitesmoke', alpha = 0.9)    ## Optional, set chart background color (base colors or CSS4)
    
    #p1.setFontColor('white')                   ## Optional, set title, axis labels, x & y ticks color (base colors or CSS4)
    
    #p1.setBgImage('img/bgimage.jpg')           ## Optional, set chart background image
    
    #p1.HideTicks()                             ## Optional, hide x & y ticks & disable grid
    
    #p1.DisableGrid()                           ## Optional, disable grid
    
    data = []
    
    data.append(p1.ScatterData(a, 'Dataset A', 'g'))
    
    data.append(p1.ScatterData(b, 'Dataset B', 'b'))
    
    data.append(p1.ScatterData(c, 'Dataset C', 'r'))
    
    p1.fileToSave('result/01_scatter-1.svg')    ## Optional, file to save current chart
    
    p1.Plot(*data)
    
```

### 1. Точечная диаграмма (`Scatter`)

```python
from chartbuilder import Scatter

chart = Scatter(title="Распределение точек", xlabel="Ось X", ylabel="Ось Y")
chart.setSize(width=800, height=600, dpi=90)
chart.fileToSave("scatter.png")

chart.Plot(
    chart.ScatterData([(1, 2), (2, 4), (3, 1), (4, 5)], label="Группа A", color="blue", marker="o"),
    chart.ScatterData([(1.5, 3), (2.5, 2), (3.5, 4)], label="Группа B", color="red", marker="^"),
)
```

![Scatter Diagram with multiple data source](result/01_scatter-1.svg)

![Scatter Diagram with multiple data source](result/02_scatter-2.svg)

### 2. Line Graph(s) with multiple data source:

```python
    
    p3 = LineGraph('Sample 3 - Line Diagram', 'Value', 'Count')
    
    p3.setFaceColor('darkgray', alpha = 0.5)    ## Optional, set background color (base colors or CSS4)
    
    p3.setBgColor('whitesmoke', alpha = 0.9)    ## Optional, set chart background color (base colors or CSS4)
    
    #p3.setFontColor('white')                   ## Optional, set title, axis labels, x & y ticks color (base colors or CSS4)
    
    #p3.setBgImage('img/bgimage.jpg')           ## Optional, set chart background image
    
    #p3.HideTicks()                             ## Optional, hide x & y ticks & disable grid
    
    #p3.DisableGrid()                           ## Optional, disable grid
    
    data = []
    
    data.append(p3.LineData(ac, 'Dataset A (sigma 1.1)', 'r'))
    
    data.append(p3.LineData(bc, 'Dataset B (sigma 1.2)', 'g'))
    
    data.append(p3.LineData(cc, 'Dataset C (sigma 1.5)', 'b'))
    
    data.append(p3.LineData(dc, 'Dataset D (sigma 1.7)', 'm'))
    
    p3.fileToSave('result/03_linegraph.svg')    ## Optional, file to save current chart
    
    p3.Plot(*data)
    
```

### 2. Линейный график (`LineGraph`)

Точки в `LineData` автоматически сортируются по возрастанию координаты X.

```python
from chartbuilder import LineGraph

chart = LineGraph(title="Динамика показателей", xlabel="День", ylabel="Значение")
chart.setBgColor("whitesmoke")
chart.fileToSave("line.png")

chart.Plot(
    chart.LineData([(3, 15), (1, 10), (2, 25), (4, 20)], label="План", color="green"),
    chart.LineData([(1, 12), (2, 18), (3, 22), (4, 28)], label="Факт", color="orange"),
)
```

![Line Graph](result/03_linegraph.svg)

### 3. Histogram(s):

```python
    
    p5 = Hist('Sample 5 - Histogram', 'Value', 'Count')
    
    p5.setFaceColor('darkgray', alpha = 0.5)    ## Optional, set background color (base colors or CSS4)
    
    p5.setBgColor('whitesmoke', alpha = 0.9)    ## Optional, set chart background color (base colors or CSS4)
    
    #p5.setFontColor('white')                   ## Optional, set title, axis labels, x & y ticks color (base colors or CSS4)
    
    #p5.setBgImage('img/bgimage.jpg')           ## Optional, set chart background image
    
    #p5.HideTicks()                             ## Optional, hide x & y ticks & disable grid
    
    #p5.DisableGrid()                           ## Optional, disable grid
    
    data = []
    
    data.append(p5.HistData(a, 10, 'Dataset A','r'))
    
    data.append(p5.HistData(b, 10, 'Dataset B', 'g'))
    
    p5.fileToSave('result/05_histogram.svg')    ## Optional, file to save current chart
    
    p5.Plot(*data)
    
```

### 3. Гистограмма (`Hist`)

При передаче нескольких объектов `HistData` графики строятся вертикальным стеком друг под другом.

```python
from chartbuilder import Hist

chart = Hist(title="Распределение значений", xlabel="Интервалы", ylabel="Частота")
chart.fileToSave("hist.png")

values = [12, 15, 18, 21, 22, 25, 29, 31, 35, 38, 42, 45]
chart.Plot(
    chart.HistData(values, step=10, hist_title="Шаг группировки = 10", color="steelblue"),
)
```

![Histogram](result/05_histogram.svg)

### 4. Different Bar diagrams:

```python
    
    p7 = Bar('Sample 7 - Bar diagram with custom names on x-axis and % on y-axis (histogram in %)', 'Range', '% of values')
    
    p7.setFaceColor('darkgray', alpha = 0.5)    ## Optional, set background color (base colors or CSS4)
    
    p7.setBgColor('whitesmoke', alpha = 0.9)    ## Optional, set chart background color (base colors or CSS4)
    
    #p7.setFontColor('white')                   ## Optional, set title, axis labels, x & y ticks color (base colors or CSS4)
    
    #p7.setBgImage('img/bgimage.jpg')           ## Optional, set chart background image
    
    #p7.HideTicks()                             ## Optional, hide x & y ticks & disable grid
    
    #p7.DisableGrid()                           ## Optional, disable grid
    
    p7.setXTicks(item_names)                    ## Optional, set custom values to x-ticks
    
    data = []
    
    data.append(p7.BarData(agp, 'Dataset A', 'c'))
    
    data.append(p7.BarData(bgp, 'Dataset B',  'm'))
    
    p7.fileToSave('result/07_bar.svg')          ## Optional, file to save current chart
    
    p7.Plot(*data)
    
```

### 4. Столбчатая диаграмма (`Bar`)

Поддерживает замену подписей оси X через `setXTicks()`.

```python
from chartbuilder import Bar

chart = Bar(title="Продажи по кварталам", xlabel="Квартал", ylabel="Выручка")
chart.setXTicks(["Q1", "Q2", "Q3", "Q4"])
chart.fileToSave("bar.png")

chart.Plot(
    chart.BarData([(1, 120), (2, 150), (3, 90), (4, 210)], bar_title="2026 год", color="teal"),
)
```

![Simple Bar Diagram](result/04_bar.svg)

![Bar Diagram - Histogram](result/06_bar.svg)

![Bar Diagram - Histogram (in %)](result/07_bar.svg)

### 5. Pie diagrams (with the ability to set a minimum threshold value (in percent)):

```python
    
    p9 = Pie('Sample 9 - Pie Diagramm with custom item`s names')
    
    p9.setFaceColor('darkgray', alpha = 0.5)    ## Optional, set background color (base colors or CSS4)
    
    #p9.setFontColor('white')                   ## Optional, set title, axis labels, x & y ticks color (base colors or CSS4)
    
    #p9.setBgImage('img/bgimage.jpg')           ## Optional, set chart background image
    
    p9.setItemNames(item_names)                 ## Optional, set custom names to pie chart items
    
    data = []
    
    data.append(p9.PieData(ag, 'Dataset A'))
    
    data.append(p9.PieData(bg, 'Dataset B (filtered)', minpercent = 8))
    
    p9.fileToSave('result/09_pie.svg')          ## Optional, file to save current chart
    
    p9.Plot(*data)
    
```

### 5. Круговая диаграмма (`Pie`)

Формат входных данных: `[(значение, название), ...]`. Сектора с долей меньше `minpercent` автоматически отбрасываются.

```python
from chartbuilder import Pie

chart = Pie(title="Доли рынка")
chart.fileToSave("pie.png")

data = [
    (45, "Продукт A"),
    (30, "Продукт B"),
    (20, "Продукт C"),
    (5, "Прочее"),
]
chart.Plot(
    chart.PieData(data, pie_title="Сегмент 1", minpercent=6),
)
```

![Pie Duagram](result/09_pie.svg)

### 6. Tracking (like a scatter diagram) on map (with selected map from image file): 

```python
    
    prepared_map, width, height, corner_points = CDH.map_prepare(f"img/square_map.jpg") ## square map image used as background image

    ac = CDH.data_crop(a, 0, 0, width, height) ## remove points outside the map from the set
    
    bc = CDH.data_crop(b, 0, 0, width, height) ## remove points outside the map from the set

    p10 = Scatter('Square Map')
    
    p10.setSize(width, height)
    
    p10.setBgImage(prepared_map)
    
    p10.HideTicks()
    
    data = []
    
    data.append(p10.ScatterData(corner_points, None, 'k', "+")) ## set corner points
    
    data.append(p10.ScatterData(ac, 'Route A track', 'r'))
    
    data.append(p10.ScatterData(bc, 'Route B track', 'b'))
    
    p10.fileToSave('result/10_square_map.svg')
    
    p10.Plot(*data)
    
```

### Map prepared from image (square):

![Prepared Map File (Square)](result/prepared_square_map.png)

### Tracking on the map:

![Tracking On Map](result/10_square_map.svg)

### Map prepared from image (rectangular):

![Prepared Map File (Rectangular)](result/prepared_rectangular_map.png)

### Tracking on the map:

![Tracking On Map](result/11_rectangular_map.svg)

## Samples

Sample datasets and ChartBuilder usage see also in [sample.py](https://github.com/greentracery/ChartBuilder/blob/main/sample.py)

---
## API Reference

### Base Class `ChartBuilder`

Common configuration methods available for all chart types:

| Method | Description |
| :--- | :--- |
| `__init__(title=None, xlabel=None, ylabel=None)` | Initializes the chart with a main title and axis labels. |
| `setTitle(title=None)` | Sets the main title (or figure-wide `suptitle` for multiple subplots). |
| `setXLabel(xlabel=None)` | Sets the label text for the X-axis. |
| `setYLabel(ylabel=None)` | Sets the label text for the Y-axis. |
| `setSize(width, height, dpi=None)` | Sets the width and height (per subplot row) in pixels, as well as the `dpi` resolution. |
| `fileToSave(filename)` | Specifies the output file path for saving (`.png`, `.svg`, `.pdf`). If not called, `plt.show()` is invoked. |
| `EnableGrid()` / `DisableGrid()` | Enables or disables coordinate grid lines. |
| `HideTicks()` | Hides tick marks and numeric labels on both X and Y axes. |
| `setXTicks(x_ticks)` | Sets custom text labels for the X-axis ticks. |
| `setFaceColor(facecolor, alpha=1.0)` | Sets the outer figure background color and opacity (`0.0–1.0`). |
| `setBgColor(bgcolor, alpha=1.0)` | Sets the inner plot area background color and opacity (`0.0–1.0`). |
| `setBgImage(filename)` | Sets an image file to be rendered as the plot background. |
| `setFontColor(fontcolor)` | Sets the font color for titles, axis labels, and tick labels. |
| `getMarkersList()` | Returns a list of all supported point marker identifiers. |
| `getColorsList()` | Returns a list of all supported color names (`BASE_COLORS` + `CSS4_COLORS`). |

---

### Helper Class `ChartDataHelper`

Static utility methods for data preprocessing and filtering:

| Method | Description |
| :--- | :--- |
| `data_count(src_data)` | Counts occurrences of each unique element in `O(N)` time. Returns `[(element, count), ...]`. |
| `data_sort_by_x(x_y_data)` | Sorts a sequence of pairs by their first element (`X`). |
| `data_sort_by_y(x_y_data)` | Sorts a sequence of pairs by their second element (`Y`). |
| `data_percentage(counted_data)` | Converts raw counts from `[(element, count), ...]` into percentage shares rounded to 2 decimal places. |
| `data_to_ranges(src_data, step=10)` | Maps numeric values into intervals of width `step`, returning `[(bin_start, bin_end), ...]`. |
| `map_prepare(mapfile)` | Prepares a map image for use as a `Scatter` background by adding compensated white borders. Returns `(out_path, width, height, corner_points)`. |
| `data_crop(src_data, min_x, min_y, max_x, max_y)` | Filters out `(x, y)` points lying outside the specified bounding box. |

---

## Справочник API

### Базовый класс `ChartBuilder`

Общие методы, доступные для всех типов диаграмм:

| Метод | Описание |
| :--- | :--- |
| `__init__(title=None, xlabel=None, ylabel=None)` | Инициализирует график с заголовком и подписями осей. |
| `setTitle(title=None)` | Устанавливает основной заголовок (или общий `suptitle`). |
| `setXLabel(xlabel=None)` | Устанавливает подпись оси X. |
| `setYLabel(ylabel=None)` | Устанавливает подпись оси Y. |
| `setSize(width, height, dpi=None)` | Задает ширину, высоту одного подграфика (в пикселях) и разрешение `dpi`. |
| `fileToSave(filename)` | Указывает путь для сохранения файла (`.png`, `.svg`, `.pdf`). Если не вызван — вызывает `plt.show()`. |
| `EnableGrid()` / `DisableGrid()` | Включает или отключает координатную сетку. |
| `HideTicks()` | Скрывает деления и числовые подписи на осях X и Y. |
| `setXTicks(x_ticks)` | Задает пользовательские текстовые метки для оси X. |
| `setFaceColor(facecolor, alpha=1.0)` | Устанавливает цвет и непрозрачность (`0.0–1.0`) внешнего холста. |
| `setBgColor(bgcolor, alpha=1.0)` | Устанавливает цвет и непрозрачность (`0.0–1.0`) области построения. |
| `setBgImage(filename)` | Задает изображение в качестве фона координатной области. |
| `setFontColor(fontcolor)` | Устанавливает цвет шрифта заголовков, подписей и делений. |
| `getMarkersList()` | Возвращает список всех поддерживаемых маркеров точек. |
| `getColorsList()` | Возвращает список всех поддерживаемых имен цветов (`BASE_COLORS` + `CSS4_COLORS`). |

---

### Вспомогательный класс `ChartDataHelper`

Набор статических методов для подготовки и фильтрации данных:

| Метод | Описание |
| :--- | :--- |
| `data_count(src_data)` | Подсчитывает частоту вхождения каждого элемента за `O(N)`. Возвращает `[(элемент, количество), ...]`. |
| `data_sort_by_x(x_y_data)` | Сортирует последовательность пар по первому элементу (`X`). |
| `data_sort_by_y(x_y_data)` | Сортирует последовательность пар по второму элементу (`Y`). |
| `data_percentage(counted_data)` | Переводит количества из `[(элемент, количество), ...]` в проценты с округлением до 2 знаков. |
| `data_to_ranges(src_data, step=10)` | Распределяет числа по интервалам шириной `step`, возвращая список `[(начало, конец), ...]`. |
| `map_prepare(mapfile)` | Подготавливает изображение карты для подложки в `Scatter` (добавляет компенсирующие белые поля). Возвращает `(путь, ширина, высота, угловые_точки)`. |
| `data_crop(src_data, min_x, min_y, max_x, max_y)` | Оставляет только точки `(x, y)`, лежащие строго внутри заданного прямоугольника. |
