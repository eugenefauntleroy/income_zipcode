# Household Income Analysis by Geography

A data-analysis portfolio project by Michito Iwata, exploring how publicly available household income data can inform geographic market research.

## Current case study (December 2026)

**[Selected Seattle-area ZCTAs | 2020–2024 ACS income screen](analysis_2024/README.md)**

A reproducible, source-documented analysis using official U.S. Census Bureau estimates, household counts, geographic identifiers and margins of error. It distinguishes area concentration from household count and avoids treating overlapping five-year estimates as annual change or income as purchase intent.

![Selected Seattle-area ZCTAs](analysis_2024/outputs/income_screen.svg)

## Original exploratory notebook

[`income_zipcode.ipynb`](income_zipcode.ipynb) is retained unchanged as an archived exploratory analysis of annual labels 2011–2021. It used pandas, NumPy and matplotlib to explore household-income bracket percentages, visualize average distributions and plot selected area profiles.

The original CSV was loaded from a local Colab path and is not included here; its provenance and original outputs have not been independently reproduced. The historical analysis also treated ZCTA identifiers as numbers, used unweighted means over areas and did not fully account for missing medians, overlapping estimate periods, inflation or margins of error. It is not recommended for current decision-making. The revised case study resolves these concerns for the stated one-period screening question using a documented Census data snapshot.
