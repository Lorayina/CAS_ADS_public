
Module 2 – Statistical Inference for Data Science
=================================================

Overview
-------------------------------------------

This module presents and interprets the statistical analysis of Eurasian lynx (*Lynx lynx*) observations in Switzerland. Building on the dataset and analysis implemented in Module 1, the presentation focuses on identifying spatial and temporal patterns in the recorded observations.

The analysis is based on 29,297 lynx observations filtered from an initial collection of 311,682 records provided by KORA and GBIF Switzerland.

Research Focus
----------------------------------

The presentation investigates three main aspects of lynx observation patterns:

- **Temporal distribution:** How are observations distributed throughout the year, and how have monthly patterns changed over time?
- **Geographic distribution:** In which cantons are most observations recorded, and at which elevation levels do observations occur?
- **Seasonal and long-term elevation patterns:** Does the elevation distribution of observations differ between months or between historical and more recent periods?

Statistical Methods
---------------------------------

The analysis combines descriptive statistics, data visualization and non-parametric hypothesis testing.

Since the elevation data is not normally distributed, non-parametric tests are used to investigate differences between groups:

- **Kruskal–Wallis test:** Used to assess whether the elevation distributions of lynx observations differ significantly across the months of the year.
- **Mann–Whitney U test:** Used to compare elevation distributions between two observation periods: 1970–2005 and 2006 onwards.

Key Findings
------------------------------

The analysis reveals several notable patterns:

- **Monthly observations:** Observation counts peak in winter and early spring. March has the highest number of observations (4,343), while May has the lowest (988).
- **Changes over time:** The monthly distribution of observations has shifted over the years, with the temporal analysis focusing on the period from 1995 onwards.
- **Geographic distribution:** The highest numbers of observations are recorded in the cantons of Bern (9,012) and Vaud (4,955).
- **Elevation:** Most observations occur between approximately 700 and 1,300 metres above sea level. The elevation distribution varies across the months, with higher median elevations in summer and lower elevations in winter.
- **Seasonal differences:** The Kruskal–Wallis test indicates statistically significant differences in elevation distributions across months (p < 0.05).
- **Long-term differences:** The Mann–Whitney U test identifies a statistically significant difference between the two observation periods. The median elevation decreases from 1,190 metres in 1970–2005 to 1,007 metres from 2006 onwards (p < 0.05).

Further Investigation
--------------------------------

The observed shift towards lower elevations raises the question of whether lynx observations have increasingly occurred in geographically lower regions, or whether observations have shifted towards lower locations within the same regions.

Further analysis of geographic coordinates could help distinguish between these possible explanations.

## Repository Contents

This module contains the presentation of the statistical analysis and its findings. The underlying Python implementation and data analysis code are documented in the Module 1 Jupyter Notebook.
