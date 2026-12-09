# Retail bank customer churn

A SQLite case study by Aditi Kumar on which customer segments accounted for the most exits and where exit rates were highest. This project revisits the original customer churn presentation using the supplied 10,000-record retail banking workbook.

| Segment | Customers | Exits | Churn |
| --- | ---: | ---: | ---: |
| All customers | 10,000 | 2,037 | 20.37% |
| Germany | 2,509 | 814 | 32.44% |
| France | 5,014 | 810 | 16.15% |
| Spain | 2,477 | 413 | 16.67% |
| Ages 45–59 | 1,814 | 897 | 49.45% |
| High balance | 4,799 | 1,211 | 25.23% |
| Two products | 4,590 | 348 | 7.58% |

Germany had the highest churn rate and roughly the same exit volume as France. Customers aged 45–59 had the highest rate among the four age bands. Among product counts, two-product customers had the lowest observed rate. The four-product group had 60 exits among 60 customers, so its size matters when interpreting the result.

Germany had the highest rate within each of the four age bands in this sample. Among customers aged 45–59, the rate was **66.02%** in Germany (373/565), **43.42%** in France (350/806), and **39.28%** in Spain (174/443). This comparison accounts for broad age bands only.

Investigate the geography gap and test whether an offer for a relevant second product improves retention. Segment rates describe associations in this sample. A controlled pilot would be needed to estimate the effect of an offer.

## Presentation and project files

[Full chart-led presentation](https://aditikumar2157.github.io/bank-churn-analysis/case-study.html) · [Validated aggregate data](segment_results.csv)

The presentation carries the validated analysis from the business question through market, age, product and balance findings to a proposed retention experiment.

## Run the analysis

With Python 3.10+ and from the repository root:

```sh
python -m pip install -r requirements.txt
python run.py --demo --output demo_results.csv
python run.py --workbook /path/to/Churn_Modelling.xlsx --output rerun.csv
```

The demo uses six fictional records to exercise the workflow, including age and balance boundaries. The workbook run uses the original `Raw Data` sheet. The source workbook stays private, so public readers can run the demo and inspect the checked-in aggregate results.

## Method and validation

- One record per customer. Churn is the number of records with `Exited = 1` divided by the total count in the segment.
- Age bands are 18–29, 30–44, 45–59 and 60+. Balance bands are below 50,000, 50,000 up to 100,000, and 100,000 or higher.
- The loader checks unique customer IDs and valid inputs, then passes only the analysis fields into an in-memory database. An independent Python tally checks all SQL counts, exits and rounded rates.
- The workbook has no observation window or event timing used in this analysis, so the rates describe the sample and do not estimate future churn.

[SQL queries](analysis.sql) · [Validated results](segment_results.csv) · [Full presentation](https://aditikumar2157.github.io/bank-churn-analysis/case-study.html)
