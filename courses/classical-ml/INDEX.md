# Classical ML

This course treats the methods that learn from tables: weighted sums, neighbours, probabilities, trees and boosting for data
with a target, and clustering and maps for data without one. Most of them are still the best choice for data of this kind,
and their ideas return in every later course. Each chapter treats one method. It derives the method, builds a short version
in NumPy, compares it with the library, and states when the method fails. Every chapter ends with a summary, exercises with
solutions, and annotated references, most of them free.

The course assumes NumPy, the basic notions of probability, and least squares. Derivatives and eigenvectors appear in some
chapters, with a reference to the place where they are explained.

---

## Chapters

**Part 1: Learning and judging**

1. Learning from examples
2. Losses and risk
3. Model complexity

**Part 2: Weighted sums**

4. Linear regression
5. Checking a regression
6. Ridge regression
7. The lasso and the elastic net
8. Logistic regression
9. Judging a classifier
10. More than two classes
11. Poisson regression
12. Generalized linear models
13. Splines and additive models

**Part 3: Similarity and probability**

14. Nearest neighbours
15. The curse of dimensionality
16. Naive Bayes
17. Naive Bayes for text
18. Linear discriminant analysis
19. Quadratic boundaries and Fisher's projection

**Part 4: Margins and kernels**

20. Support vector machines
21. Kernels

**Part 5: Trees and ensembles**

22. Decision trees
23. The size of a tree
24. Bagging
25. Random forests
26. Which features matter
27. AdaBoost
28. Gradient boosting
29. Regularized boosting: XGBoost
30. LightGBM and CatBoost
31. Tuning boosted trees

**Part 6: Groups without names**

32. K-means
33. How many clusters
34. Gaussian mixtures and the EM algorithm
35. Clusters as dense regions
36. Hierarchical clustering
37. Spectral clustering

**Part 7: Fewer dimensions**

38. Principal components in practice
39. Maps of high-dimensional data: t-SNE
40. UMAP (ends with an "Under the Trench" section on rarer topics)

**Capstone**

41. Boosting and clustering from scratch

---

## Study notes

- **The shortest useful path** is 1 to 4, 6, 8, 9, 22, 25, 28, 31, 32, 33 and 38. It is enough to follow the courses on
  evaluation, time series and deep learning.
- Chapters 2, 4, 8 and 10 contain what the deep learning courses assume: losses, weighted sums, the sigmoid and the softmax.
- Chapters 22, 24, 25, 28 and 29 build on each other and should be read in this order.
- Chapters 11 and 12 matter for counts and amounts of money. They may be skipped at first, as may 19, 27 and 37.
- Chapter 21 uses the dual form of ridge regression from Chapter 6, Exercise 4.
- Chapters 39 and 40 show how maps are made and how they mislead. Read both before you put such a picture into a report.

## Environment

`numpy`, `pandas`, `scipy`, `scikit-learn`, `statsmodels`, `xgboost`, `lightgbm`, `catboost` and `umap-learn`. The datasets
come with `scikit-learn` or are simulated, so nothing has to be downloaded. `docker compose up` starts the kernel on port
8000. Chapters 8 to 18 use the parameter `alpha` of `LogisticRegression`, which newer versions of scikit-learn offer in place
of `C`, with `alpha` equal to one divided by `C`.

## Reference anchors

Each chapter lists its own references. The following books and guides accompany the whole course.

- G. James, D. Witten, T. Hastie and R. Tibshirani,
  [*An Introduction to Statistical Learning*](https://www.statlearning.com). The best companion to this course. Free PDF.
- T. Hastie, R. Tibshirani and J. Friedman,
  [*The Elements of Statistical Learning*](https://hastie.su.domains/ElemStatLearn/), 2nd ed. The same topics with more
  mathematics. Free PDF.
- K. P. Murphy, [*Probabilistic Machine Learning: An Introduction*](https://probml.github.io/pml-book/book1.html). Free PDF.
- scikit-learn, [User Guide](https://scikit-learn.org/stable/user_guide.html). Free.
