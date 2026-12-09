# Retail bank customer churn

I used SQL to see which groups of customers were most likely to have left in a 10,000-record banking dataset.

[Slides](https://aditikumar2157.github.io/bank-churn-analysis/case-study.html) · [SQL](analysis.sql) · [Results](segment_results.csv)

| Group | Customers | Exits | Churn |
| --- | ---: | ---: | ---: |
| All customers | 10,000 | 2,037 | 20.37% |
| Germany | 2,509 | 814 | 32.44% |
| France | 5,014 | 810 | 16.15% |
| Spain | 2,477 | 413 | 16.67% |

Germany and France had almost the same number of exits, but Germany had about half as many customers. Germany also had the highest churn rate within each of the four age bands. Among customers aged 45–59, the rate was 66.02% in Germany, 43.42% in France and 39.28% in Spain.

The churn rate was lowest for two-product customers at 7.58%. I’d investigate differences in product mix before recommending a second-product offer. The workbook shows who left, but it can’t tell me how an offer would change that.

## Run it

```sh
python -m pip install -r requirements.txt
python run.py --demo --output demo_results.csv
```

The demo uses six fictional customers. If you have the original workbook, use `python run.py --workbook /path/to/Churn_Modelling.xlsx --output rerun.csv`. The workbook stays private and the published CSV contains only group totals.

I counted customers with `Exited = 1` and divided by the number of customers in each group. The Python runner checks for duplicate customer IDs and compares the SQLite results with a separate tally.
