# Data Science Internship — Prelytix Private Limited

Hi, I'm **Prem Sanjeevbhai Bhatt**. This repository has all the practice code and daily tasks I completed during my internship.

| Detail | Info |
|--------|------|
| Name | Prem Sanjeevkumar Bhatt |
| Internship | Data Science (21 days) |
| Company | Prelytix Private Limited, Anand |
| What's Inside | Practice code and daily tasks, one folder per day |
| Topics Covered | NumPy, Pandas, Matplotlib, Seaborn, and basic Machine Learning |

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=flat-square)
![Seaborn](https://img.shields.io/badge/Seaborn-4C72B0?style=flat-square)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)

> **Quick Note:** A clean, practical record of what I learned and built each day during my TYBCA internship.

### About Me & Internship

| Detail | Info |
|--------|------|
| Name | Prem Sanjeevkumar Bhatt |
| Class | TYBCA |
| Company | Prelytix Private Limited, Anand |
| Guide | Mr. Mayank Rajput |
| Duration | 18/11/2026 to 12/12/2026 (21 Days) |
| Tools & Libraries | Python, NumPy, Pandas, Matplotlib, Seaborn, Scikit-Learn, VS Code, Google Colab, Kaggle |

---

### How the Folders Are Arranged

Instead of putting everything in one place, I grouped my daily folders by topic:

* **Part 1: NumPy (Days 1 to 3)**
  * `day_01_numpy_intro/` — Creating arrays and checking properties (`6 files`)
  * `day_02_numpy_arrays_ops/` — Indexing, slicing, math functions, reshaping, and `practice_challenges/` (`11 files`)
  * `day_03_numpy_intermediate/` — Broadcasting, linear equations, filtering, file I/O, and `extra_challenges/` (`20 files`)

* **Part 2: Pandas (Days 4 to 6)**
  * `day_04_pandas_intro/` — Series, DataFrames, and reading data (`5 files`)
  * `day_05_pandas_selection/` — Selecting rows/columns, handling missing data, and `practice_challenges/` (`8 files`)
  * `day_06_pandas_wrangling/` — GroupBy, merging, pivot tables, string cleaning, and `day_challenges/` (`18 files + CSV`)

* **Part 3: Data Visualization & EDA (Days 7 to 12)**
  * `day_07_matplotlib_basics/` — Histograms (`3 files`)
  * `day_08_matplotlib_scatter_plots/` — Line and scatter charts (`3 files`)
  * `day_09_matplotlib_charts_subplots/` — Bar charts, pie charts, and subplots (`3 files`)
  * `day_10_seaborn_intro/` — Scatterplots and KDE plots (`5 files`)
  * `day_11_seaborn_styling_plots/` — Barplots, heatmaps, pairplots, and themes (`8 files`)
  * `day_12_eda_and_cleaning/` — EDA practice on Diamonds and Heart Disease datasets (`3 files + CSV + saved PNGs`)

* **Part 4: Machine Learning Basics (Days 13 to 15)**
  * `day_13_ml_regression_models/` — Train-test split, Linear Regression, and Decision Tree Regression (`2 files`)
  * `day_14_ml_classification/` — Logistic Regression and Decision Tree Classification (`2 files`)
  * `day_15_model_evaluation_clustering/` — Overfitting check, cross-validation, and K-Means clustering (`3 files`)

* **Part 5: Final Project (Days 16 to 19)**
  * Shared project repo: [satellite-monitoring-and-classification](https://github.com/ataraxia-ashish/satellite-monitoring-and-classification)

---

### What I Did Each Day

#### Week 1: NumPy & Pandas

> **Week 1 Focus:** Arrays, vectorization, DataFrames, cleaning messy data, and grouping records.

* **Day 1 (18/11/2026) — `day_01_numpy_intro`**
  * Learned why NumPy arrays are faster than Python lists, how to create arrays (`zeros`, `ones`, `full`, `eye`, `arange`, `linspace`, random arrays), and how to check `shape`, `ndim`, `size`, and `dtype`.
  * Files: `numpy_getting_started.py`, `creating_arrays.py`, `built_in_array_creators.py`, `array_properties.py`, `array_properties_practice.py`, `array_practice.py`

* **Day 2 (19/11/2026) — `day_02_numpy_arrays_ops`**
  * Practiced 1D and 2D indexing/slicing, math operations, ufuncs, reshaping (`reshape`, `ravel`, `flatten`), and stacking/splitting arrays (`vstack`, `hstack`, `vsplit`, `hsplit`).
  * Files: `array_indexing_slicing.py`, `math_ops_and_ufuncs.py`, `reshape_stack_split_arrays.py`, and 5 challenge scripts inside `practice_challenges/`.

* **Day 3 (20/11/2026) — `day_03_numpy_intermediate`**
  * Worked on broadcasting, standardization, filtering with `np.where`, fancy indexing, sorting/ranking, saving/loading NumPy files, solving linear equations, and pairwise distance matrices.
  * Files: `broadcasting_shape_check.py`, `center_standardize_practice.py`, `linear_equations_solver.py`, `manual_line_fitting.py`, `pairwise_distance_matrix.py`, `numpy_file_io.py`, plus 3 tasks in `extra_challenges/` (Monte Carlo Pi, image array manipulation, student rank system).

* **Day 4 (23/11/2026) — `day_04_pandas_intro`**
  * Learned Pandas `Series` and `DataFrame` basics, index alignment, and checking data using `info()`, `describe()`, `dtypes`, and `value_counts()`.
  * Files: `pandas_getting_started.py`, `pandas_series_basics.py`, `series_practice.py`, `pandas_dataframe_basics.py`, `dataframe_practice.py`

* **Day 5 (24/11/2026) — `day_05_pandas_selection`**
  * Practiced selecting rows and columns with `.loc` and `.iloc`, filtering rows with conditions, modifying columns, and handling missing values (`isnull`, `dropna`, `fillna`).
  * Files: `dataframe_indexing_selection.py`, `filtering_rows_practice.py`, `column_manipulation_practice.py`, `handling_missing_data.py`, and 3 tasks in `practice_challenges/`.

* **Day 6 (25/11/2026) — `day_06_pandas_wrangling`**
  * Used `apply` and `map`, `groupby` aggregations, `merge` and `concat`, pivot tables, crosstabs, sorting/ranking, and `.str` methods for text cleaning.
  * Files: `groupby_split_apply_combine.py`, `merge_and_concat_basics.py`, `pivot_tables_and_crosstab.py`, `string_methods_pandas.py`, `export_and_eda_pipeline.py`, plus 4 tasks in `day_challenges/` using `titanic_passengers.csv`.

#### Week 2: Matplotlib, Seaborn & EDA

> **Week 2 Focus:** Turning raw numbers into clear charts, distributions, and exploratory insights.

* **Day 7 (26/11/2026) — `day_07_matplotlib_basics`**
  * Started with Matplotlib and learned how to plot histograms using `plt.hist()` with custom bins and edge colors.
  * Files: `matplotlib_getting_started.py`, `histogram_plots.py`, `histogram_practice.py`

* **Day 8 (27/11/2026) — `day_08_matplotlib_scatter_plots`**
  * Plotted line graphs and scatter plots while customizing marker styles, sizes, colors, transparency (`alpha`), and legends.
  * Files: `basic_scatter_plot.py`, `scatter_markers_colors.py`, `line_scatter_practice.py`

* **Day 9 (28/11/2026) — `day_09_matplotlib_charts_subplots`**
  * Created bar charts, horizontal bar charts, pie charts with `explode` and `autopct`, grids, axis limits, and multi-plot grids using `plt.subplots()`.
  * Files: `bar_and_pie_charts.py`, `plot_styling_and_subplots.py`, `bar_pie_subplots_practice.py`

* **Day 10 (30/11/2026) — `day_10_seaborn_intro`**
  * Used Seaborn to draw scatter and line plots with `hue`, `size`, and `style`, plus KDE plots (`kdeplot`) to compare distributions.
  * Files: `seaborn_intro_practice.py`, `seaborn_scatter_line.py`, `scatterplot_visual_mappings.py`, `kde_distribution_plot.py`, `relational_plots_practice.py`

* **Day 11 (01/12/2026) — `day_11_seaborn_styling_plots`**
  * Practiced categorical plots (`barplot`, `countplot`), boxplots, correlation heatmaps, pairplots, and changing themes and color palettes.
  * Files: `bar_and_count_plots.py`, `box_heatmap_pairplot.py`, `categorical_distribution_plots.py`, `matrix_and_pair_plots.py`, `themes_and_color_palettes.py`

* **Day 12 (02/12/2026) — `day_12_eda_and_cleaning`**
  * Did full exploratory data analysis on two datasets (**Diamonds** and **Heart Disease**) and saved the final charts as PNG images (`diamonds_eda_chart.png` and `heart_disease_chart.png`).
  * Files: `diamonds_eda_practice.py`, `heart_health_eda.py`

#### Week 3: Machine Learning & Final Project

> **Week 3 Focus:** Training basic regression, classification, and clustering models, then building our orbital project.

* **Day 13 (03/12/2026) — `day_13_ml_regression_models`**
  * Learned the basic ML workflow: cleaning data, splitting into train/test sets (`train_test_split`), and predicting Titanic fares using `LinearRegression` and `DecisionTreeRegressor`.
  * Files: `fare_linear_regression.py`, `fare_decision_tree_regressor.py`

* **Day 14 (04/12/2026) — `day_14_ml_classification`**
  * Built classification models to predict Titanic survival using `LogisticRegression` and `DecisionTreeClassifier`, and checked accuracy and confusion matrices.
  * Files: `survival_logistic_model.py`, `titanic_decision_tree.py`

* **Day 15 (05/12/2026) — `day_15_model_evaluation_clustering`**
  * Checked how `max_depth` causes overfitting or underfitting, compared models with 5-fold cross-validation, and grouped passengers into 3 clusters using `StandardScaler` and `KMeans`.
  * Files: `tree_depth_overfitting_check.py`, `cross_val_model_comparison.py`, `titanic_kmeans_clustering.py`

---

### Final Project: Satellite Monitoring and Classification (Days 16 to 19)

* **Project Repo:** [satellite-monitoring-and-classification](https://github.com/ataraxia-ashish/satellite-monitoring-and-classification)
* **Status:** `Demo / In Progress`

> **Team Work:** A joint project with **Ashish Makwana** to classify Earth-orbit objects as active satellites or debris and view them on a 3D map.

* **What I worked on (Web App):** I built the web application using **React, Vite, Tailwind CSS, TypeScript, and Express** so users can view Earth, Moon, and Solar System orbits in 3D, filter by orbit type (LEO, MEO, GEO, HEO), upload a CSV file, and see objects colored by how debris-like their orbit is.
* **What my teammate worked on (ML Model):** Ashish handled the CelesTrak dataset cleaning, orbital feature engineering, training the `HistGradientBoosting` classifier, and testing it across breakup events (getting an honest F1 score of **0.82** on LEO debris).

**Daily Project Progress:**
1. **Day 16 (07/12/2026):** Understood the problem statement and explored the CelesTrak dataset (19,610 objects: 16,929 active satellites and 2,681 debris).
2. **Day 17 (08/12/2026):** Cleaned and merged GP and SATCAT data, checked debris distribution by altitude and latitude, and prepared features.
3. **Day 18 (09/12/2026):** Built baseline ML models and connected the Python backend to the web app.
4. **Day 19 (10/12/2026):** Improved features, tested model generalization, and tested CSV upload predictions in the 3D web viewer.

---

### Progress & Thanks
- **Current Progress:** `Days 1–19 Done` · `Days 20–21 Pending` — I will update Days 20 and 21 once the final wrap-up is done.
- Thank you to **Mr. Mayank Rajput** at **Prelytix Private Limited** for teaching and guiding us throughout this internship.
