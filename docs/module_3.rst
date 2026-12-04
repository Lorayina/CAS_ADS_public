
Module 3 – Machine Learning
===========================

Overview
--------

This project explores the application of unsupervised and
supervised machine learning techniques to species occurrence
data, with a particular focus on the Eurasian lynx
(*Lynx lynx*) in Switzerland.

The analysis is based on geographical, temporal and
environmental features.

The project is divided into two main parts.

Unsupervised Learning
---------------------

The first part investigates spatial patterns in Eurasian
lynx observations using unsupervised learning techniques.

The methods include:

* K-Means clustering
* Silhouette score analysis
* Comparison of different feature sets
* Comparison of different observation periods
* Principal Component Analysis (PCA)

The analysis explores whether geographical clustering can
provide insights into the spatial distribution of lynx
observations.

Supervised Learning
-------------------

The second part investigates whether Eurasian lynx and
European badger (*Meles meles*) observations can be
distinguished using the available features.

The following methods are applied:

* Logistic Regression
* Feature comparison and evaluation
* Cyclic encoding of monthly observations
* Random Forest Classification

Model Performance
-----------------

The Random Forest classifier achieved the following
performance on the test dataset:

* Accuracy: 91.0%
* Balanced Accuracy: 91.0%
* F1-Score: 90.8%


Jupyter Notebook
----------------

The complete implementation of the project is available
as an interactive, notebook-style document.

The notebook includes the data preparation, exploratory
analysis, machine learning models, visualisations and
evaluation results.

:doc:`Open the complete Jupyter Notebook <M3_Lynx_Project>`

