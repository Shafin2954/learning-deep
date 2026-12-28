# Math & Optimization for ML

The linear algebra, calculus, and optimization that machine learning actually uses. Every result is derived, every
derivation is checked by running code, and every idea is stated in plain words first.

Pitched at: someone who has met matrices and derivatives before but has never computed a Jacobian by hand, derived Adam,
or worked out why a training loss turned into `nan`.

---

## Chapters

**Part 1 — Vectors**
1. Vectors, dot products, and projections
2. Norms: different rulers for the same vector
3. Distance on real data: correlation, high dimensions, kernels
4. Bases, coordinates, and Gram–Schmidt

**Part 2 — Matrices**
5. Matrices as linear maps; the four subspaces, projection
6. Linear systems: LU, Cholesky, QR, least squares
7. Eigendecomposition: power iteration, spectral theorem, stability
8. SVD and low-rank approximation; randomized SVD, LoRA
9. PCA from the math; probabilistic and kernel PCA
10. Positive definiteness, quadratic forms, Schur complements

**Part 3 — Calculus and the shape of a loss**
11. Matrix calculus: gradients, Jacobians, Hessians, autodiff
12. Convex sets and functions; smoothness, strong convexity, duality's building blocks

**Part 4 — Optimization**
13. Gradient descent: step sizes, convergence rates, SGD noise
14. Momentum, Nesterov, AdaGrad, Adam, AdamW, schedules
15. Second-order methods: Newton, BFGS, L-BFGS, conjugate gradient
16. Constrained optimization: Lagrange, KKT, duality, proximal methods

**Part 5 — Making it work on a real computer**
17. Numerical stability: floats, overflow, log-sum-exp, mixed precision

*(Ch. 17 ends with an "Under the Trench" section on rarer topics.)*

**Capstone**
18. A numerical optimization library from scratch

---

## Study notes

- **Short on time?** Read 1, 2, 5, 8, 11, 13, 14, 17. That is enough to follow the deep-learning courses.
- **Ch. 1–4 use the newest format:** a picture for each big idea, "Check yourself" questions, three levels of exercise, and
  references. The later chapters still use the older, denser one.
- Try each "Check yourself" question before you open the answer.
- Ch. 7–9 (eigen, SVD, PCA) tell one story from three angles. Read them close together.
- Ch. 12–15 build on each other. The number to follow through all four is the condition number $\kappa$: plain gradient descent
  needs about $\kappa$ steps, momentum about $\sqrt\kappa$, and Newton doesn't care.
- Ch. 16 is where the SVM, softmax, and lasso turn out to be the same idea. Read it before Classical ML ch. 9.
- Ch. 17 is short on theory and saves the most debugging time. Come back to its checklist whenever you see `nan`.
- Skim a derivation the first time if it slows you down; the code and the "In plain words" notes carry the idea. Then come
  back and do it with a pencil.

## Environment

`numpy`, `scipy`, `sympy`, `torch` (CPU is enough), `scikit-learn`, and `statsmodels`, the last two mostly to check your
own implementations against. `docker compose up` starts the kernel on :8000.

## Reference anchors

- **Linear algebra:** Gilbert Strang, *Introduction to Linear Algebra*; Trefethen & Bau, *Numerical Linear Algebra*.
- **Convexity and duality:** Boyd & Vandenberghe, *Convex Optimization* (free online), ch. 2–5, 9–11.
- **Algorithms:** Nocedal & Wright, *Numerical Optimization*, ch. 2–7, 12.
- **Machine-learning view:** Bottou, Curtis & Nocedal, *Optimization Methods for Large-Scale Machine Learning* (2018).
- **Numerics:** Goldberg, *What Every Computer Scientist Should Know About Floating-Point Arithmetic*.
- The derivations and framing here are our own; use the references for depth.
