# Charts That Work

## What I did
(Write 3-4 sentences in your own words: the dataset, the five questions
you asked, and which chart type you chose for each.)

## Chart type for each question
| Question | Chart | File |
|---|---|---|
| Which region earns the most? (comparison) | Bar chart | `charts/1_comparison_bar.png` |
| How does revenue change over the year? (trend) | Line chart | `charts/2_trend_line.png` |
| What is the category mix inside each region? (part of whole) | Stacked bar | `charts/3_part_of_whole_stacked_bar.png` |
| What do order values look like? (distribution) | Histogram | `charts/4_distribution_histogram.png` |
| Does more ad spend mean more revenue? (relationship) | Scatter plot | `charts/5_relationship_scatter.png` |

## Files
- `make_data.py`   - creates `sales.csv` and `orders.csv` (sample data, fixed seed)
- `make_charts.py` - draws the five charts into `charts/`

## How to run
    pip install pandas numpy matplotlib
    python make_data.py
    python make_charts.py

## What I learned
(Write in your own words. Ideas to reflect on: why a line chart for time
and not a bar? Why does a histogram show something a bar chart of the same
numbers would hide? Does a high correlation prove ad spend causes revenue?)
