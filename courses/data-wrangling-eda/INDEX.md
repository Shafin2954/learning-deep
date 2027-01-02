# Data Wrangling & EDA

Before a model can learn anything, somebody has to find out what the data mean, repair what is broken, and decide what the
model is allowed to see. This course follows the data from the raw file to a pipeline that can be used on new cases. It
begins with loading and checking, continues with the shape of tables, missing and unusual values, and exploration, and ends
with features, validation and pipelines. Every chapter treats one topic, works with real or simulated data, and ends with a
summary, exercises with solutions, and annotated references, most of them free.

The course assumes some pandas, and the mean, the standard deviation and linear regression. Parts 5 and 6 use models from
scikit-learn. They explain what each model does with the data, and not how it works inside.

---

## Chapters

**Part 1: Loading and checking**

1. Measurement scales
2. Reading text files
3. Column types, missing markers, and memory
4. Checking data quality

**Part 2: The shape of tables**

5. Tidy data
6. Joining tables
7. Matching records without a key

**Part 3: Missing and unusual values**

8. Why data are missing
9. Filling in missing values
10. Outliers in one variable
11. Outliers in several variables

**Part 4: Exploration**

12. Exploring one variable
13. Exploring two variables
14. Two categorical variables
15. Three correlation coefficients
16. Mutual information
17. An exploration from question to report

**Part 5: Features**

18. Logarithms and power transformations
19. Putting features on a common scale
20. Bins and splines
21. Interactions and ratios
22. Categories as numbers
23. Target encoding
24. Dates, times, and cycles
25. Text as numbers
26. Features from related rows

**Part 6: Validation and pipelines**

27. Target leakage
28. Leakage through preparation and selection
29. Planning the evaluation
30. When the data change
31. Pipelines
32. Writing and testing your own steps (ends with an "Under the Trench" section on rarer topics)

**Capstone**

33. From raw files to an honest score

---

## Study notes

- **The shortest useful path** is 1, 2, 4 to 6, 8, 9, 12, 13, 17 to 19, 22, 27 to 29 and 31. It is enough to follow the
  machine-learning courses.
- Chapters 27 and 28 describe the errors that most often turn a good result into a worthless one. They repay a second reading
  after the first project of your own.
- Chapters 18 to 21 concern mainly linear models, neighbours and neural networks. Trees need few of these steps, and each
  chapter says where the difference lies.
- Chapters 22 and 23 belong together, as do 26 and 27.
- Chapter 7 may be skipped until two tables without a common key turn up.
- Chapter 29 builds on the chapters about cross-validation in Probability & Statistics (31 and 32).
- The exploration in Chapter 17 is an example to be imitated. Repeat it with a dataset that interests you.

## Environment

`numpy`, `pandas`, `scipy`, `scikit-learn` and `statsmodels`. The real datasets come with `scikit-learn` and `statsmodels`,
so nothing has to be downloaded. `docker compose up` starts the kernel on port 8000.

## Reference anchors

Each chapter lists its own references. The following books and guides accompany the whole course.

- pandas, [User Guide](https://pandas.pydata.org/docs/user_guide/index.html). Free.
- scikit-learn, [User Guide](https://scikit-learn.org/stable/user_guide.html). Free.
- M. Kuhn and K. Johnson, [*Feature Engineering and Selection*](https://bookdown.org/max/FES/). Free online.
- G. James, D. Witten, T. Hastie and R. Tibshirani,
  [*An Introduction to Statistical Learning*](https://www.statlearning.com). Free PDF.
- R. J. Hyndman and G. Athanasopoulos, [*Forecasting: Principles and Practice*](https://otexts.com/fpp3/). Free online.
