# Retail bank customer churn

Which customer groups saw the most exits?

---

## Germany had the highest churn rate

Churn is the share of customers who exited in this sample

- **20.37% overall.** 2,037 exits among 10,000 customers.
- **32.44% in Germany.** 814 exits among 2,509 customers.
- **16.15% in France.** 810 exits among 5,014 customers. Spain recorded 16.67%, or 413 of 2,477.

Source  ·  Churn_Modelling.xlsx, Raw Data  ·  segment_results.csv.

---

## Churn varied by age, balance and products

Compare the denominator as well as the rate before prioritizing a segment

- **49.45% at ages 45–59.** 897 of 1,814 customers exited, the highest share across the four age bands.
- **25.23% at high balances.** 1,211 of 4,799 customers with balances of 100,000 or higher exited.
- **7.58% with two products.** 348 of 4,590 exited. At four products, all 60 customers exited.

Source  ·  Churn_Modelling.xlsx, Raw Data  ·  segment_results.csv.

---

## Test a second-product offer

The segment patterns suggest questions for follow-up

- **Investigate geography.** Check whether product mix, customer tenure or service differences help explain Germany’s higher rate.
- **Run a controlled pilot.** Compare a relevant second-product offer with a control group and track exits and complaints.
- **Reconcile the baseline.** SQLite and an independent Python tally agreed on the counts and churn rates for all 27 segments.

Source  ·  analysis.sql, run.py and segment_results.csv.

---

## Germany had the highest churn within each age band

| Market | Ages 45–59 | Exits / customers |
| --- | ---: | ---: |
| Germany | 66.02% | 373 / 565 |
| France | 43.42% | 350 / 806 |
| Spain | 39.28% | 174 / 443 |

The geographic gap persists within broad age bands. Further analysis could examine tenure and product mix.
