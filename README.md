# Classifying exoplanet candidates using Machine Learning

## An investigation into the classification of confirmed planets, planetary candidates and false-positive detections using Kepler observations


### **Introduction**

The discovery of planets beyond our Solar System, known as exoplanets, is an important area of modern astronomy. Space-based missions such as NASA's Kepler mission have enabled astronomers to identify thousands of potential exoplanets by monitoring the brightness curves of stars and searching for periodic decreases in their observed light.

However, not every detected signal corresponds to a real exoplanet. Some observations are classified as planetary candidates, requiring further detailed investigation, while others are identified as false positives caused by alternative astrophysical phenomena or instrumental effects.

Distinguishing between these categories is an important part of the exoplanet discovery process. With large catalogues containing thousands of observations and numerous properties, Machine Learning (ML) offers a potential way to identify patterns that help differentiate between genuine planets and false-positive detections.

This investigation applies several machine-learning approaches to observational data from NASA's Kepler mission, exploring how effectively confirmed planets, planetary candidates and false positives can be distinguished. The project is divided into three notebooks, each investigating a different aspect of the classification problem:

* Notebook 1 – Traditional Machine Learning: Investigates supervised classification algorithms, alongside a brief exploration of unsupervised learning using K-means clustering.

* Notebook 2 – Neural Networks: Applies a Multi-Layer Perceptron (MLP) neural network, investigates hyperparameter optimisation and compares its performance with the traditional models developed in Notebook 1.

* Notebook 3 – Data and Feature Investigation: Examines how different choices concerning the input data and observational features influence neural-network classification performance.

Reusable functions are maintained separately in functions.py to improve consistency and readability across the notebooks. Notebook 1 contains more comprehensive implementations of the underlying processes, while subsequent notebooks reuse these functions where appropriate.


### **Research question and objectives**

The central research question is:

How effectively can supervised machine-learning algorithms distinguish confirmed exoplanets, planetary candidates and false-positive detections using Kepler observational data?

To investigate this, the project has several objectives:

* Explore the Kepler Objects of Interest (KOI) catalogue and identify relevant observational features.

* Prepare the dataset for machine learning, addressing missing values and selecting suitable features.

* Develop and evaluate traditional supervised classification algorithms, including Logistic Regression, Random Forest and Gradient Boosting.

* Investigate whether incorporating different subsets of observational measurements improves classification performance.

* Apply neural-network methods and investigate the influence of their architecture and hyperparameters.

* Compare traditional machine-learning algorithms with neural networks to assess their relative effectiveness.

* Examine how different data and feature-selection choices affect predictive performance.

* Consider classification performance alongside computational cost and model complexity.

The investigation focuses on three classification outcomes: confirmed planets, planetary candidates and false positives.


### **Repository Structure**

```text
Exoplanet-ML/
│
├── README.md
├── dependencies.txt
│
├── data/
│   └── raw/
│       └── kepler_koi.csv
│
└── py/
    ├── functions.py
    │
    ├── Q1_folder/
    │   └── Q1_notebook.ipynb
    │
    ├── Q2_folder/
    │   └── Q2_notebook.ipynb
    │
    ├── Q3_folder/
    │   └── Q3_notebook.ipynb
    │
    └── tests/
        ├── 01_data_exploration.ipynb
        ├── 02_data_exploration.ipynb
        ├── 03_data_exploration.ipynb
        └── q2_grid_search_results.csv
``` 

### **Dataset**

The investigation uses the NASA Exoplanet Archive's cumulative Kepler Objects of Interest (KOI) catalogue. The dataset contains observational measurements and associated disposition labels for Kepler targets, allowing supervised classification into confirmed planets, planetary candidates and false positives.

Source: https://exoplanetarchive.ipac.caltech.edu/


### **Software and dependencies**

The project is implemented in Python using the following principal libraries:

* NumPy – numerical operations.

* Pandas – data manipulation and analysis.

* Matplotlib and Seaborn – data visualisation.

* SciPy – scientific and statistical computing.

* Scikit-learn – machine-learning algorithms, preprocessing and model evaluation.