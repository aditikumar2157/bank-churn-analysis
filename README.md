# Retail bank customer churn

I used SQL to see which groups of customers were most likely to leave in a dataset of 10,000 retail bank customers. I compared churn by country, age, balance, and product count, then looked at country and age together to see whether the country gap showed up within age groups.

[Slides](https://aditikumar2157.github.io/bank-churn-analysis/slides.html) · [Tableau dashboard](https://aditikumar2157.github.io/bank-churn-analysis/tableau.html) · [SQL queries](analysis.sql) · [Results](segment_results.csv)

| Group | Customers | Exits | Churn |
| --- | ---: | ---: | ---: |
| All customers | 10,000 | 2,037 | 20.37% |
| Germany | 2,509 | 814 | 32.44% |
| France | 5,014 | 810 | 16.15% |
| Spain | 2,477 | 413 | 16.67% |

Germany and France had almost the same number of exits, but Germany had about half as many customers. Germany also had the highest churn rate within each of the four age bands. Among customers aged 45–59, the rate was 66.02% in Germany, 43.42% in France, and 39.28% in Spain.

Two-product customers had the lowest churn rate at 7.58%. All 60 customers with four products exited. I'd check product mix and account history before reading too much into that small group or recommending an offer.

## How I calculated churn

I used one row per customer and counted `Exited = 1` as an exit. The SQL divides exits by the total number of customers in each group. Python loads the workbook into SQLite, checks for duplicate customer IDs, and compares the SQL results with a separate count.

## Run it

```sh
python -m pip install -r requirements.txt
python run.py --demo --output demo_results.csv
```

The demo uses a six-row example dataset. To run the original workbook, use `python run.py --workbook /path/to/Churn_Modelling.xlsx --output rerun.csv`. The published CSV contains group totals.
