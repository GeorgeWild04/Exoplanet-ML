# Classifying exoplanet candidates using Machine Learning

## An investigation into the classification of confirmed planets, planetary candidates and false-positive detections using Kepler observations


### **Introduction**

The discovery of planets beyond our Solar System, known as exoplanets, is an important area of modern astronomy. Space-based missions such as NASA's Kepler mission have enabled astronomers to identify thousands of potential exoplanets by monitoring the brightness curves of stars and searching for periodic decreases in their observed light.

However, not every detected signal corresponds to a real exoplanet. Some observations are classified as planetary candidates, requiring further detailed investigation, while others are identified as false positives caused by alternative astrophysical phenomena or instrumental effects.

Distinguishing between these categories is an important part of the exoplanet discovery process. With large catalogues containing thousands of observations and numerous properties, Machine Learning (ML) offers a potential way to identify patterns that help differentiate between genuine planets and false-positive detections.

In this investigation, different ML algorithms are applied to observational data from NASA's Kepler mission to explore how effectively these classifications can be made. Notebook 1 will focus on traditional ML techniques, while notebook 2 will pivot towards a neural network approach. Notebook 3 will then examine how choices about the data then impact the predictive performance of the neural network. Notebook 1 code will be more comprehensive to easier demonstrate all the functions and processes; the other two notebooks will borrow functions from the functions.py file for ease of reading.


### **Research question and objectives**

The central research question is:

How effectively can supervised machine-learning algorithms distinguish confirmed exoplanets, planetary candidates and false-positive detections using Kepler observational data?

To investigate this, the project has several objectives:

* Explore the Kepler Objects of Interest (KOI) catalogue and identify relevant observational features.

* Prepare the dataset for supervised and unsupervised classification, addressing missing values and selecting suitable features.

* Train and evaluate several classifier models.

* Investigate whether incorporating different subsets of observational measurements improves classification performance.

* Examine the relative importance of different feature groups and consider the computational cost of the models.

The investigation focuses on three classification outcomes: confirmed planets, planetary candidates and false positives.


### Repository Structure

* `data/`: Downloaded datasets (excluded from Git).
* `notebooks/`: Jupyter notebooks.
* `src/`: Reusable Python functions.
* `docs/`: Project documentation.
* `tests/`: Code tests.


### Software

Python, NumPy, Pandas, Matplotlib, SciPy and scikit-learn.
