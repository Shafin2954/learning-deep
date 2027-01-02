# Applied / Competition ML

This course treats the work on a table of data under the conditions of a competition: a fixed metric, hidden test rows, a
public leaderboard and a deadline. A competition is a good school, because every decision receives an answer. The methods are
those of applied work in general. A validation must resemble the later use, features must be measured one block at a time,
several models are better than one, and the last step from the model to the file needs the same care as the first.

Each chapter treats one topic with short programs and simulated data, since only then the right answer is known. No account
on a platform is needed. Every chapter ends with a summary, exercises with solutions, and annotated references, most of them
free.

The course assumes the boosting models of Classical Machine Learning, the encodings and leaks of Data Wrangling & EDA, and
the measures and validation schemes of Evaluation, Tuning & Interpretability.

---

## Chapters

**Part 1: Reading the task**

1. How a competition works
2. Understanding the measure
3. Searching for leaks in the files
4. How exact is the leaderboard?

**Part 2: Validation**

5. A validation that imitates the test
6. Validation against leaderboard
7. Seeds, folds, and small improvements
8. Can a model tell the files apart?
9. Weights for a different test population

**Part 3: Features**

10. The first baselines
11. Statistics of groups
12. Counts and combined categories
13. Features from the past
14. Target encoding in practice
15. Columns without names
16. Finding hidden persons and objects
17. Selecting features

**Part 4: Combining models**

18. Why averages of models are better
19. Weights for a blend
20. Averaging ranks and logits
21. Stacking
22. Hill climbing over many models

**Part 5: The last days**

23. Pseudo-labels
24. From prediction to submission value
25. The final training
26. Submission files and reproducible runs
27. The final choice and the report (ends with an "Under the Trench" section on rarer topics)

**Capstone**

28. A complete competition

---

## Study notes

- **The shortest useful path** is 1, 2, 5, 6, 7, 10, 11, 14, 18, 19, 24 and 26.
- Chapters 4 to 7 belong together. They answer the question which improvements are real.
- Chapter 11 has the best ratio of use to effort among the features, and Chapter 24 among the last steps.
- Chapters 15 and 16 are needed for data whose columns have no names. They can be read later.
- Chapter 18 explains why the methods of Chapters 19 to 22 work, and should be read before them.
- The best practice is a finished competition. Submissions are still scored there, and the private ranking is known.

## Environment

`numpy`, `pandas`, `scipy`, `scikit-learn` and `lightgbm`. All data are simulated or come with scikit-learn, so nothing has
to be downloaded. `docker compose up` starts the kernel on port 8000. Most examples finish within seconds, and the longest, in
Chapters 7 and 23, take about twenty seconds.

## Reference anchors

Each chapter lists its own references. The following sources accompany the whole course.

- Kaggle, [Competitions documentation](https://www.kaggle.com/docs/competitions). The rules and formats. Free.
- M. Kuhn and K. Johnson, [*Feature Engineering and Selection*](https://feat.engineering/). Free online.
- scikit-learn, [Model selection and evaluation](https://scikit-learn.org/stable/model_selection.html). Free.
- N. Erickson and others, [AutoGluon-Tabular](https://arxiv.org/abs/2003.06505). A strong automatic baseline and its design.
  Free.
