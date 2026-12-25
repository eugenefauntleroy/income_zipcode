# Household income & market screening | Selected Seattle-area ZCTAs

**Portfolio case study · Michito Iwata · December 2026**

A descriptive screen for choosing where to investigate a potential retail market. This is an independent research demonstration, not a client engagement, market forecast or recommendation to target individuals.

![Households with incomes of $200,000 or more in six selected Seattle-area ZCTAs, with margins of error and the U.S. benchmark](outputs/income_screen.svg)

## Findings

- Among the six selected areas, ZCTA 98112 has the largest estimated share of households with income at or above $200,000 (43.7%, approximate 90% margin of error ±4.1 percentage points).
- ZCTA 98103 has the largest estimated number of such households among the six (8,683 ±503), despite a smaller share (32.3% ±1.6 percentage points). This illustrates why concentration and scale are distinct screening criteria.
- The U.S. estimate is 13.36% (±0.06 percentage points), calculated using the published national household count rather than an unweighted average of postal areas.
- Income is only contextual evidence. The estimates do not establish spending behavior, product demand, retail foot traffic, neighborhood boundaries, or statistical significance of differences. Shop interviews, pricing, comparable goods and a small buyer test would be necessary before investment.

## Data and uncertainty

U.S. Census Bureau, **2020–2024 American Community Survey 5-year detailed tables**. Income figures in 2024 inflation-adjusted dollars.

- [B19001: Household income in the past 12 months](https://api.census.gov/data/2024/acs/acs5/groups/B19001.html), total households (001) and $200,000 or more (017), estimates and published MOEs.
- [B19013: Median household income](https://api.census.gov/data/2024/acs/acs5/variables/B19013_001E.html), estimates and published MOEs.
- [Official table-based summary files](https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/5YRData/), retrieved 2026-12-25. The included CSV is an exact seven-row selection of these public aggregate tables, with original GEO_ID and relevant estimates/MOEs. The six ZCTAs were chosen for illustration, not sampled to represent Seattle. ZCTAs approximate postal ZIP areas; they are not city administrative boundaries. [Census geographic definitions](https://www.census.gov/programs-surveys/geography/guidance/geo-areas/zctas.html).

Compute a household share using numerator / total. The approximate 90% percentage-point MOE uses the Census subset-proportion formula, falling back to the ratio formula if the radicand is negative. The national benchmark is the directly published U.S. total geography, not a simple ZCTA mean. Use a single period rather than annual changes from overlapping five-year windows. [Census statistical testing instructions, 2025](https://www2.census.gov/programs-surveys/acs/tech_docs/statistical_testing/2025_Instructions_for_Stat_Testing_ACS.pdf).

## Reproduce

Python 3, matplotlib (tested 3.10.8). No API key required for the included snapshot.

```sh
python -m pip install -r requirements.txt
python -m unittest -v test_analysis.py
python analysis.py
```

Outputs: CSV, SVG and PNG. To independently re-extract, download the two [official summary tables](https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/5YRData/) as `b19001.dat` and `b19013.dat` into a directory, then run:

```sh
python analysis.py --source-dir /path/to/downloads
```

The script checks the source file SHA-256 hashes before extracting. This version was regenerated from the full official tables and reproduced byte-for-byte from the subset CSV. Four unit tests cover the uncertainty formulas, invalid/missing values, geography coverage and key computed estimates.

The earlier `income_zipcode.ipynb` is retained separately as a historical exploratory notebook. Its original 2011–2021 source CSV is not bundled and its chart interpretation is not the basis of this case study.
