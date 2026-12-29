# Probability, Statistics & Inference

Probability describes what data look like when we know the process that generates them. Statistics works in the other
direction and asks what the data tell us about the process. This course treats both, up to the questions that arise when
machine-learning models are evaluated: how good is this model, how sure are we, and can its probabilities be trusted?
Results are derived, checked by simulation, and illustrated with figures. Every chapter treats one topic and ends with a
summary, exercises with solutions, and annotated references, most of them free.

The course assumes basic calculus (derivatives and simple integrals) and some Python. Vectors and matrices appear only in
a few places.

---

## Chapters

**Part 1: Probability**
1. Probability and events
2. Conditional probability and independence
3. Bayes' theorem
4. Random variables and their distributions
5. Expectation and variance

**Part 2: Distributions**

6. Successes in repeated trials: Bernoulli, binomial, geometric
7. The Poisson distribution
8. The normal distribution
9. Waiting times: exponential and gamma
10. Transforming random variables

**Part 3: Several variables**

11. Joint, marginal, and conditional distributions
12. Covariance and correlation
13. Conditional expectation
14. Moment generating functions

**Part 4: Large samples**

15. The law of large numbers
16. The central limit theorem
17. Standard error and the t-distribution
18. Chi-squared and F distributions

**Part 5: Estimation**

19. Maximum likelihood estimation
20. Bias, efficiency, and Fisher information
21. Confidence intervals
22. The bootstrap

**Part 6: Testing**

23. Hypothesis tests and p-values
24. Comparing two groups
25. Power and effect size
26. Multiple testing

**Part 7: Bayesian inference**

27. Bayesian inference for a proportion
28. Bayesian means, rates, and predictions
29. MAP estimation and regularization

**Part 8: Evaluating models**

30. The bias–variance decomposition
31. Cross-validation
32. Cross-validation for dependent data
33. Measuring calibration
34. Calibrating classifiers (ends with an "Under the Trench" section on rarer topics)

**Capstone**

35. An inference toolkit from scratch

---

## Study notes

- **The shortest useful path** is 1 to 6, 8, 12, 15 to 17, 19, 21 to 23, 27, 30 and 31. It is enough to follow the
  machine-learning courses.
- Chapters 15 to 17 form the bridge between the two halves of the course. Every interval and every test later on rests on
  the standard error introduced there.
- Chapter 19 explains where the loss functions of machine learning come from, and Chapter 29 does the same for
  regularization. They are worth reading together.
- Chapters 23 to 26 should be read as a unit. A p-value without knowledge of power and of the number of tests is easily
  misread.
- Chapters 30 to 34 can be read early by anyone who already trains models, with earlier chapters looked up as needed.
- Chapter 14 is the most technical one. It may be skipped at first, since later chapters use only its results.
- Many statements about statistical methods are checked by simulation. Changing the assumptions in these programs is the
  best way to learn where a method stops working.

## Environment

`numpy`, `scipy` and `scikit-learn`. `docker compose up` starts the kernel on port 8000.

## Reference anchors

Each chapter lists its own references. The following books and courses accompany the whole course.

- J. K. Blitzstein and J. Hwang, [*Introduction to Probability*](http://probabilitybook.net). Free online version.
- C. M. Grinstead and J. L. Snell, [*Introduction to Probability*](https://math.dartmouth.edu/~prob/prob/prob.pdf). Free PDF.
- J. Orloff and J. Bloom, [*Introduction to Probability and
  Statistics*](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/), MIT
  OpenCourseWare. Free notes and problems.
- B. Efron and T. Hastie, [*Computer Age Statistical Inference*](https://hastie.su.domains/CASI/). Free PDF.
- A. Gelman et al., [*Bayesian Data Analysis*](https://sites.stat.columbia.edu/gelman/book/). Free PDF for non-commercial
  use.
