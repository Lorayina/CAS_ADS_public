
Module 1 – Data Acquisition and Management
==========================================

Overview
------------------------------------------

This module focuses on the conceptual design and implementation of a data science project investigating the spatio-temporal distribution of Eurasian lynx (*Lynx lynx*) observations in Switzerland and neighbouring regions.

The project uses biodiversity observation data collected through the KORA monitoring network and made available via GBIF Switzerland. The initial dataset contains records from multiple species and is filtered to obtain a dataset of 29,297 lynx observations for further analysis.

The main objective is to investigate how environmental, geographic and seasonal variables relate to lynx observation patterns. The project also establishes the foundation for a predictive model estimating the probability of observing a lynx in a specific area and at a given time.

Project Objectives
-----------------------------------------

The analysis is guided by two main research questions:

1. To what extent can lynx observations be explained by environmental and seasonal variables?
2. With what accuracy can a machine learning model predict the probability of future sightings?

The first question is addressed through exploratory data analysis and statistical methods. The second provides the direction for the subsequent development of a predictive model.

Methods and Implementation
-------------------------------------------

The project is implemented in Python using Jupyter Notebooks. The notebook includes the code for retrieving, preparing and analysing the data, including the option to obtain observation records through the GBIF API.

The main steps include:

- **Data acquisition:** Importing biodiversity observation records from GBIF Switzerland, based on data provided by KORA.
- **Data preparation:** Filtering the original dataset for Eurasian lynx observations and preparing relevant variables for analysis.
- **Exploratory data analysis:** Investigating spatial and temporal observation patterns, including geographic distribution, elevation and monthly variations.
- **Data visualization:** Using plots and charts to explore distributions and identify potential patterns in the observations.
- **Statistical analysis:** Assessing distributions and applying hypothesis tests to investigate differences between groups and time periods.
- **Regression analysis:** Evaluating suitable approaches for modelling relationships between geographic and environmental variables.

The analysis uses Python libraries including Pandas, NumPy, Matplotlib, Seaborn, SciPy and Statsmodels.

Preliminary Findings
---------------------------------

The exploratory and statistical analyses indicate seasonal differences in the elevation distribution of lynx observations. A comparison of historical and more recent observations also suggests a shift towards lower elevations.

The analysis highlights the importance of considering the characteristics and potential biases of the underlying observation data, including changes in monitoring methods and observation effort over time.

## Repository Contents

The Jupyter Notebook contains the Python implementation of the project, including data acquisition, data preparation, exploratory analysis, visualizations and statistical tests. The conceptual design report documents the project objectives, methodology, data structure, quality considerations and preliminary findings.
