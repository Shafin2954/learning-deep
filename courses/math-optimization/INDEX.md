# Math & Optimization for ML

The linear algebra, calculus and optimization used in machine learning. Results are derived, checked by running code, and
illustrated with figures. Every chapter treats one topic and ends with a summary, exercises with solutions, and annotated
references, most of them free.

The course assumes that you have met matrices and derivatives before. It does not assume that you have calculated a
Jacobian matrix or proved a convergence rate.

---

## Chapters

**Part 1: Vectors**
1. Vectors, dot products, and projections
2. Norms and distances
3. Distance on real data: correlation, high dimensions, kernels
4. Bases, coordinates, and Gram–Schmidt

**Part 2: Matrices**

5. Matrices as linear maps
6. Rank and the four subspaces
7. Solving linear systems: LU, Cholesky, and conditioning
8. Least squares and QR

**Part 3: Matrix decompositions and data**

9. Eigenvectors and symmetric matrices
10. Power iteration, PageRank, and spectral clustering
11. The singular value decomposition
12. Low-rank approximation
13. Principal component analysis
14. Probabilistic and kernel PCA
15. Quadratic forms and positive definite matrices
16. Gaussian distributions and covariance estimation

**Part 4: Calculus and convexity**

17. Gradients and matrix calculus
18. Automatic differentiation
19. Convex sets and convex functions
20. Subgradients and the lasso

**Part 5: Optimization algorithms**

21. Gradient descent
22. Stochastic gradient descent
23. Momentum and acceleration
24. Adaptive methods: AdaGrad and Adam
25. Newton's method
26. Conjugate gradient and quasi-Newton methods

**Part 6: Constraints and duality**

27. Constraints and Lagrange multipliers
28. Projections and proximal methods
29. Duality and support vector machines

**Part 7: Computing with finite precision**

30. Floating-point arithmetic
31. Numerical stability in machine learning (ends with an "Under the Trench" section on rarer topics)

**Capstone**

32. A numerical optimization library from scratch

---

## Study notes

- **The shortest useful path** is 1, 2, 5, 9, 11, 13, 17, 18, 21, 22, 24 and 31. It is enough to follow the
  deep-learning courses.
- Chapters 9 to 14 belong together. Eigenvectors, singular vectors and principal components are three views of the same
  structure.
- Chapters 21 to 26 form a sequence in which the condition number $\kappa$ plays the central role. Gradient descent needs a
  number of steps proportional to $\kappa$, momentum proportional to $\sqrt\kappa$, and Newton's method is independent of it.
- Chapters 27 to 29 are useful before the chapter on support vector machines in Classical Machine Learning.
- Chapter 31 contains a table of unstable expressions and their replacements, to which you can return when a training run
  produces `nan`.
- A long derivation may be skipped at first. The text states its result, and the code shows it at work. On a second reading,
  work through it with pencil and paper.

## Environment

`numpy`, `scipy`, `torch` (the CPU version is enough) and `scikit-learn`, the last mostly for comparison with our own
implementations. `docker compose up` starts the kernel on port 8000.

## Reference anchors

Each chapter lists its own references. The following books accompany the whole course.

- M. P. Deisenroth, A. A. Faisal and C. S. Ong, [*Mathematics for Machine Learning*](https://mml-book.github.io/). Free PDF.
- S. Boyd and L. Vandenberghe, [*Convex Optimization*](https://web.stanford.edu/~boyd/cvxbook/). Free PDF.
- S. Boyd and L. Vandenberghe, [*Introduction to Applied Linear Algebra*](https://web.stanford.edu/~boyd/vmls/). Free PDF.
- L. N. Trefethen and D. Bau, *Numerical Linear Algebra*, and J. Nocedal and S. J. Wright, *Numerical Optimization*, for
  further study.
