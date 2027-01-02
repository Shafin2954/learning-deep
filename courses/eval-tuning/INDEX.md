# Evaluation, Tuning & Interpretability

This course treats the questions that arise after a model has been trained: how good it is, how certain this is, which
decision follows from its output, how its settings are chosen, why it predicts what it predicts, and where it fails. Each
chapter treats one topic, builds a short version of the method in NumPy and compares it with the library. Many examples use
simulated data, since only then the right answer is known and the reliability of a method can be checked. Every chapter ends
with a summary, exercises with solutions, and annotated references, most of them free.

The course assumes the basic models of Classical Machine Learning, in particular logistic regression and boosting, and the
notions of a standard error and an interval from Probability & Statistics.

---

## Chapters

**Part 1: Measures**

1. The confusion matrix
2. ROC curves
3. Precision–recall curves
4. Measures for several classes
5. Measures for regression
6. Measures for rankings
7. How certain is a score?

**Part 2: Decisions**

8. Thresholds from costs
9. Limited capacity and several actions
10. Can the probabilities be trusted?
11. Resampling and changed base rates

**Part 3: Validation**

12. Leaks in the validation
13. Nested cross-validation
14. Comparing two models
15. The winner's curse

**Part 4: Tuning**

16. Grid search and random search
17. Bayesian optimization
18. Searching with Optuna
19. Stopping bad trials early
20. Several objectives at once

**Part 5: Explaining a model**

21. Which features matter?
22. Partial dependence and individual curves
23. Accumulated local effects
24. Shapley values
25. SHAP in practice
26. Simple models of complex models
27. What would have to be different?

**Part 6: After the training**

28. Error analysis
29. Wrong labels
30. Fairness between groups
31. Keeping track of experiments (ends with an "Under the Trench" section on rarer topics)

**Capstone**

32. An evaluation and tuning system

---

## Study notes

- **The shortest useful path** is 1 to 3, 5, 7, 8, 10, 12, 14, 16, 18, 21, 22, 25, 28 and 31.
- Part 1 can be read in any order after Chapter 1. Chapter 6 is needed only for search and recommendation.
- Chapters 13 to 15 belong together. They answer the question of how much of a good score is luck.
- Chapter 17 explains the theory behind Chapter 18 and may be read after it.
- Chapter 24 is the basis of Chapter 25. Whoever only wants to read SHAP plots should still read its first half.
- Chapter 28 has the best ratio of use to effort in the whole course.

## Environment

`numpy`, `pandas`, `scipy`, `scikit-learn`, `lightgbm`, `optuna` and `shap`. All data are simulated or come with
scikit-learn, so nothing has to be downloaded. `docker compose up` starts the kernel on port 8000. Most examples finish within
seconds, and the longest, in Chapter 19, takes about twenty seconds.

## Reference anchors

Each chapter lists its own references. The following sources accompany the whole course.

- C. Molnar, [*Interpretable Machine Learning*](https://christophm.github.io/interpretable-ml-book/). The methods of Part 5
  with their strengths and weaknesses. Free online.
- scikit-learn, [Model selection and evaluation](https://scikit-learn.org/stable/model_selection.html). Free.
- Optuna, [documentation](https://optuna.readthedocs.io/en/stable/). Free.
- S. Barocas, M. Hardt and A. Narayanan, [*Fairness and Machine Learning*](https://fairmlbook.org/). Free online.
