# Bayesian Flight Delay Analysis

**Author:** Motasem Amereh  
**Course:** CS 36210 — Introduction to Artificial Intelligence, Purdue University Northwest (Fall 2026)

This individual course project uses the law of total probability, Bayes' rule, and expected value to estimate weather-related flight delays and meeting lateness for a five-day business trip.

## Method

- Compute the probability of each weather forecast using the given prior distribution and forecast likelihood matrix.
- Calculate the posterior distribution of actual weather given each forecast.
- Estimate departure delays and flight times using posterior-weighted expected values.
- Compare meeting lateness probabilities and perform a sensitivity analysis for the third flight.

## Results

Route: Chicago (ORD) → St. Louis (STL) → Nashville (BNA) → Atlanta (ATL) → Charlotte (CLT) → Orlando (MCO).

| Metric | Result |
| --- | --- |
| Total distance | 1,439.7 miles |
| Total scheduled flight duration | 400 minutes |
| Total expected flight time | 564.70 minutes |
| Highest-risk day | Day 2 (STL–BNA) |
| Probability of lateness on Day 2 | 51.47% |

The weather probabilities and forecast matrix are assignment inputs. Flight durations and straight-line distances come from earlier course project data; airline flight numbers were unavailable, so route identifiers and modeled clock times are used. These results are model estimates, not live flight predictions.

## Run

```bash
python3 project3.py
```

## Files

- `project3.py` — Probability calculations, trip analysis, and validation.
- `Project_3_Report.pdf` — Full report and source code appendix.
- `Project_3_Presentation.pdf` — Project presentation.
