# learning-deep — Complete Curriculum & Site Plan (v2)

**Goal:** total coverage of machine learning + data science, **basic → advanced**,
so you never hit a concept in the wild that wasn't taught here. Rare / hard /
niche topics are not dropped — they're parked at the end of each course under
**Under the Trench** with a one-line summary, so you at least know the name, the
idea, and when to reach for it.

Every course ends with a **Capstone**: a hard, integrative, **from-scratch**
project meant to be done **with no AI assistance ("no vibe coding")** and
solvable **using only that course's content**. If a capstone needs something, the
course teaches it. That's the contract.

Pitched at your level: strong math/stats already, Kaggle (boosting, stacking,
pseudo-labeling), RAG/pgvector, explored SSM/MoE/LNN/KAN, full-stack backends
(Supabase, FastAPI, n8n, Proxmox). No beginner-Python filler.

---

## 1. How each course is structured

```
Course
 ├── Chapters (ordered basic → advanced)        ← the spine
 ├── Under the Trench (rare/hard, 1-line each)   ← so nothing is a surprise later
 └── Capstone (hard, from-scratch, no AI)        ← uses every learning outcome
```

**Chapter page** (W3Schools shape): Concept → Example (read-only) → **Try it
Yourself** (editable, runs on the real kernel) → Exercise (hidden solution).
State persists down a page (notebook behavior) via a per-page kernel session.

**Capstone page**: problem statement · hard constraints (what you may NOT use) ·
"Skills/chapters it uses" checklist · acceptance criteria · a hidden reference
solution you only open after submitting yours.

---

## 2. Site map (top menu, grouped)

| Group              | Courses |
|--------------------|---------|
| **Foundations**    | 1 Python for Data Work · 2 Math & Optimization · 3 Probability, Statistics & Inference |
| **Data**           | 4 Data Wrangling & EDA |
| **Core ML**        | 5 Classical Machine Learning · 6 Time Series & Forecasting |
| **Deep Learning**  | 7 DL Foundations · 8 CNNs & Computer Vision · 9 Sequence Models & Transformers · 10 Generative Models · 11 Modern & Alternative Architectures · 12 NLP & LLMs |
| **Specialized**    | 13 Reinforcement Learning · 14 Graph ML · 15 Recommender Systems · 16 Bayesian & Probabilistic ML |
| **Applied / Prod** | 17 Evaluation, Tuning & Interpretability · 18 Applied / Competition ML · 19 System Design & Architecture · 20 MLOps |

Left sidebar = active course's chapters. `●` = chapter ships a runnable demo.

---

## 3. Course catalog

### 0. Start Here
How the site works · how the kernel/state works · reading examples · doing
exercises · doing capstones (the no-AI rule, why it matters) · local setup.

---

### 1. Python for Data Work
Written in the book style of CLAUDE.md rule 13, one topic per chapter.

*NumPy:* 1. Arrays · 2. Number types · 3. Operations on whole arrays · 4. Sums along an axis · 5. Slices and views ·
6. Masks and positions · 7. Broadcasting · 8. Memory layout · 9. Matrix products and einsum · 10. Random numbers
*pandas:* 11. Series and the index · 12. DataFrames · 13. Selecting rows and columns · 14. Sorting and counting ·
15. Text columns · 16. Groups and summaries · 17. Calculations within groups · 18. Combining tables · 19. Reshaping ·
20. Indexes with several levels · 21. Dates and times · 22. Resampling and windows
*Speed, memory, figures:* 23. Measuring speed · 24. Saving memory · 25. Polars · 26. Figures with Matplotlib ·
27. Statistical and interactive plots

**Under the Trench**
- *`as_strided`* — builds sliding windows as views by setting the strides of Chapter 8 by hand, and reads foreign memory if they are wrong; `sliding_window_view` is the safe version.
- *Structured arrays* — arrays whose elements consist of named fields, like the records of a binary file or a structure in the language C.
- *Memory-mapped files* — arrays that lie in a file and are loaded piece by piece, with `np.memmap` or `np.load(mmap_mode="r")`.
- *`SettingWithCopyWarning`* — the warning of older pandas versions about changes that might not reach the original; copy-on-write has made it superfluous.
- *Pairwise broadcasting* — computes all differences of two lists with `a[:, None] - b[None, :]`, the basis of distance matrices, and needs memory for every pair.
- *The array API and GPU arrays* — a common standard that lets the same code run on NumPy, CuPy, JAX and PyTorch arrays.
- *Arrow-backed columns* — pandas columns that are stored in the Arrow format and can be passed to Polars or DuckDB without copying.
- *Generalized ufuncs* — functions such as `matmul` that work on whole rows or matrices and still broadcast over the remaining axes.

**Capstone — A small analytical engine.** A columnar table with vectorized filters, a grouped summary and a join on an untidy
file with millions of rows, within a fixed budget of time and memory. The engine uses **NumPy only**. *Uses:* ch. 1–27.

---

### 2. Math & Optimization for ML
*Your math, re-aimed at ML, all runnable.*
1. Vectors, Dot Products, and Projections ●
2. Norms and Distances ●
3. Distance on Real Data: Correlation, High Dimensions, Kernels ●
4. Bases, Coordinates, and Gram–Schmidt ●
5. Matrices as Linear Maps ●
6. Rank and the Four Subspaces ●
7. Solving Linear Systems: LU, Cholesky, and Conditioning ●
8. Least Squares and QR ●
9. Eigenvectors and Symmetric Matrices ●
10. Power Iteration, PageRank, and Spectral Clustering ●
11. The Singular Value Decomposition ●
12. Low-Rank Approximation ●
13. Principal Component Analysis ●
14. Probabilistic and Kernel PCA ●
15. Quadratic Forms and Positive Definite Matrices ●
16. Gaussian Distributions and Covariance Estimation ●
17. Gradients and Matrix Calculus ●
18. Automatic Differentiation ●
19. Convex Sets and Convex Functions ●
20. Subgradients and the Lasso ●
21. Gradient Descent ●
22. Stochastic Gradient Descent ●
23. Momentum and Acceleration ●
24. Adaptive Methods: AdaGrad and Adam ●
25. Newton's Method ●
26. Conjugate Gradient and Quasi-Newton Methods ●
27. Constraints and Lagrange Multipliers ●
28. Projections and Proximal Methods ●
29. Duality and Support Vector Machines ●
30. Floating-Point Arithmetic ●
31. Numerical Stability in Machine Learning ●

**Under the Trench**
- *Subnormals, interval arithmetic, stochastic rounding* — the edges of floating point.
- *FP8/NF4 and mixed-precision refinement* — very few bits, used carefully.
- *Krylov methods beyond CG* — MINRES, GMRES, LSQR, Lanczos.
- *SDPs, mirror descent, Frank–Wolfe* — constrained methods beyond projection.
- *Implicit differentiation & checkpointed reverse mode* — gradients through solvers; memory for time.
- *Tensor contractions & einsum paths* — contraction order changes the cost.

**Capstone — Numerical optimization library from scratch.** Factorizations, a randomized
SVD, a tiny autodiff, and every optimizer of ch. 21–29 in pure NumPy; solve five ML
problems and explain each solver's behaviour. **No scipy.optimize / sklearn in the
library.** *Uses:* ch. 1–31.

---

### 3. Probability, Statistics & Inference
*The stats pillar everything else stands on.* Written in the book style of CLAUDE.md rule 13, one topic per chapter.

*Probability:* 1. Probability and events · 2. Conditional probability and independence · 3. Bayes' theorem ·
4. Random variables · 5. Expectation and variance
*Distributions:* 6. Bernoulli, binomial, geometric · 7. Poisson · 8. Normal · 9. Exponential and gamma ·
10. Transformations
*Several variables:* 11. Joint distributions · 12. Covariance and correlation · 13. Conditional expectation ·
14. Moment generating functions
*Large samples:* 15. Law of large numbers · 16. Central limit theorem · 17. Standard error and t · 18. Chi-squared and F
*Estimation:* 19. Maximum likelihood · 20. Bias, efficiency, Fisher information · 21. Confidence intervals ·
22. Bootstrap
*Testing:* 23. Hypothesis tests and p-values · 24. Comparing two groups · 25. Power and effect size ·
26. Multiple testing
*Bayesian inference:* 27. Beta–binomial · 28. Normal means, rates, prediction · 29. MAP and regularization
*Evaluating models:* 30. Bias–variance · 31. Cross-validation · 32. Dependent data · 33. Measuring calibration ·
34. Calibrating classifiers

**Under the Trench**
- *Exponential family & sufficiency* — the unifying form behind most distributions.
- *Delta method in several dimensions* — covariance of a transformed estimator.
- *EM algorithm* — MLE with latent variables.
- *Fisher information matrix* — the several-parameter version and the natural gradient.
- *Sub-Gaussian concentration* — finite-sample tail bounds beyond Hoeffding.
- *Copulas* — model dependence separately from marginals.
- *Survival analysis (Kaplan–Meier, Cox)* — time-to-event with censoring.
- *Extreme value theory* — modeling the tails / rare maxima.
- *Sequential testing* — tests that stay valid under repeated looks.
- *Conformal prediction* — prediction sets with guaranteed coverage.

**Capstone — Inference toolkit.** Implement MLE for several distributions, a
bootstrap-CI engine, permutation tests, a conjugate Bayesian updater, and a
calibration/reliability analysis — **all from scratch** — then write a correct,
caveated statistical analysis of a real dataset (e.g., dengue vs climate:
Spearman vs Pearson, contingency tests). **No statsmodels for the core.** *Uses:*
ch. 1–34.

---

### 4. Data Wrangling & EDA
Written in the book style of CLAUDE.md rule 13, one topic per chapter.

*Loading and checking:* 1. Measurement scales · 2. Reading text files · 3. Column types and memory · 4. Data quality checks
*Shape:* 5. Tidy data · 6. Joining tables · 7. Record linkage
*Missing and unusual values:* 8. Missing-data mechanisms · 9. Imputation · 10. Outliers · 11. Multivariate outliers
*Exploration:* 12. One variable · 13. Two variables · 14. Contingency tables · 15. Correlation · 16. Mutual information ·
17. An exploration from question to report
*Features:* 18. Power transforms · 19. Scaling · 20. Bins and splines · 21. Interactions · 22. Categorical encoding ·
23. Target encoding · 24. Dates and cycles · 25. Text · 26. Aggregates
*Validation and pipelines:* 27. Target leakage · 28. Leakage from preparation and selection · 29. Planning the evaluation ·
30. Distribution shift · 31. Pipelines · 32. Custom transformers

**Under the Trench**
- *Weight of evidence and information value* — the logarithm of the odds of each bin as a feature, and a sum over the bins as a measure of its strength; the standard language of credit scoring.
- *SMOTE and its variants* — artificial cases of a rare class, interpolated between neighbours; class weights or a shifted decision threshold are often simpler and keep the probabilities usable.
- *Selection models and pattern mixtures* — models for data that are missing not at random, which state the assumed mechanism explicitly.
- *Collective entity linkage* — joins records by using the relations between them, for example shared addresses or co-authors, in addition to the names.
- *Maximal information coefficient* — a score for dependence of any shape on a scale from 0 to 1, whose power is lower than that of simpler tests in many cases.
- *Distance correlation and HSIC* — measures of dependence that are zero only for independence and work for whole vectors.
- *Data contracts* — agreements between the producers and users of a table on columns, types, meaning and delay, checked automatically.
- *Feature stores* — systems that compute, version and serve features for training and use from one definition, with point-in-time joins.
- *Slowly changing dimensions* — tables that keep each version of a record with its period of validity, so that past states can be reconstructed.
- *Differential privacy* — adds controlled noise to statistics so that no single person can be recognized from them.

**Capstone — From raw files to an honest score.** One messy dataset of at least two tables, from loading to a stored
pipeline: checks, joins, missing and unusual values, exploration, features, a register of leaks, a validation plan written
beforehand, and a test set that is opened once. The validated result must agree with the test result. *Uses:* ch. 1–32.

---

### 5. Classical Machine Learning
Written in the book style of CLAUDE.md rule 13, one topic per chapter.

*Learning and judging:* 1. Learning from examples · 2. Losses and risk · 3. Model complexity
*Weighted sums:* 4. Linear regression · 5. Checking a regression · 6. Ridge · 7. Lasso and elastic net · 8. Logistic
regression · 9. Judging a classifier · 10. More than two classes · 11. Poisson regression · 12. Generalized linear models ·
13. Splines and additive models
*Similarity and probability:* 14. Nearest neighbours · 15. Curse of dimensionality · 16. Naive Bayes · 17. Naive Bayes for
text · 18. LDA · 19. QDA and Fisher's projection
*Margins and kernels:* 20. Support vector machines · 21. Kernels
*Trees and ensembles:* 22. Decision trees · 23. Size of a tree · 24. Bagging · 25. Random forests · 26. Feature importance ·
27. AdaBoost · 28. Gradient boosting · 29. XGBoost · 30. LightGBM and CatBoost · 31. Tuning
*Groups:* 32. K-means · 33. Number of clusters · 34. Gaussian mixtures and EM · 35. Density clustering · 36. Hierarchical
clustering · 37. Spectral clustering
*Fewer dimensions:* 38. Principal components · 39. t-SNE · 40. UMAP

**Under the Trench**
- *Kernel smoothing and LOESS* — fit a small weighted regression around every point; excellent for drawing a trend, too slow for large data.
- *Isotonic regression* — the best step function that never falls; used for calibrating scores.
- *Quantile regression* — predicts a quantile instead of the mean by means of an asymmetric absolute loss.
- *Gaussian processes* — a distribution over functions, defined by a kernel, that gives every prediction its uncertainty.
- *Independent component analysis (ICA)* — separates mixed signals, such as voices recorded by several microphones, by looking for independent sources.
- *Isomap and locally linear embedding (LLE)* — older methods that unroll curved surfaces with the help of a network of neighbours.
- *Association rules (Apriori, FP-growth)* — find products that are often bought together, described by support, confidence and lift.
- *One-class SVM and isolation forest* — detect anomalies by enclosing the normal data, or by how few random cuts isolate a point.
- *Multi-label and multi-output learning* — several targets for each example, which may depend on each other.
- *Ordinal regression* — for classes with an order, such as small, medium and large, by a model of cumulative probabilities.
- *Conformal prediction* — turns any model into one that gives intervals or sets with a guaranteed coverage, under the sole assumption that the examples are exchangeable.

**Capstone — Boosting and clustering from scratch.** A regression tree and gradient boosting (shrinkage, samples, early
stopping) within 5% of LightGBM's RMSE, then k-means, a Gaussian mixture with EM and PCA on a dataset with a justified number
of groups. **No ready-made models for the core.** *Uses:* ch. 1–40.

---

### 6. Time Series & Forecasting
Written in the book style of CLAUDE.md rule 13, one topic per chapter.

*Describing a series:* 1. Looking at a time series · 2. Autocorrelation · 3. Stationarity · 4. Differences and unit roots ·
5. Adjustments · 6. Decomposition · 7. STL
*Forecasts and evaluation:* 8. Simple forecasts · 9. Forecast errors · 10. Backtesting
*Exponential smoothing:* 11. Level · 12. Trend · 13. Season · 14. State space models and the Kalman filter
*ARIMA:* 15. Autoregression · 16. Moving average models · 17. ARIMA · 18. Seasonal ARIMA · 19. Dynamic regression
*Machine learning:* 20. Features · 21. Several steps ahead · 22. One model for many series · 23. Combining forecasts
*Several series:* 24. Vector autoregression · 25. Granger causality · 26. Cointegration
*Uncertainty:* 27. ARCH · 28. GARCH · 29. Prediction intervals · 30. Quantiles and scores · 31. Conformal prediction
*Neural networks:* 32. DeepAR · 33. N-BEATS · 34. Attention and foundation models

**Under the Trench**
- *Prophet* — a regression with a piecewise linear trend, Fourier seasons and holidays, popular because it needs little tuning, and often beaten by exponential smoothing.
- *Hierarchical reconciliation* — adjusts the forecasts of products, regions and totals so that they add up, for example with the method MinT.
- *Dynamic time warping* — a distance between series that allows stretching and shifting in time, used for clustering and the classification of series.
- *Change-point detection* — finds the moments at which the level, the trend or the variance of a series changes, for example with the algorithm PELT.
- *Croston and TSB* — methods for intermittent demand that separate the size of a demand from its frequency; TSB also handles products that fade out.
- *Spectral analysis* — describes a series by the strength of its frequencies, computed with the Fourier transform.
- *Wavelets* — split a series into components that are local in time as well as in frequency, for signals whose rhythm changes.
- *Long memory (ARFIMA)* — differences of a fractional order for series whose autocorrelations fall extremely slowly.
- *Regime switching* — models that change between hidden states, such as boom and recession, with probabilities of a Markov chain.
- *Gaussian processes* — Bayesian regression over time with kernels for trend, season and noise, suitable for short and irregular series.
- *Temporal point processes* — models for the times of single events, such as the Hawkes process for earthquakes or trades.
- *Nowcasting* — estimates the present before the official data arrive, from early indicators with different frequencies.

**Capstone — A forecasting system from scratch.** A backtester, exponential smoothing with trend and season, an
autoregression by least squares, boosting with own features, a combination and calibrated intervals for one real series, and
a global model for at least fifty related series. **No ready-made models for the core.** *Uses:* ch. 1–31.

---

### 7. Deep Learning Foundations
*From scratch first, then PyTorch. Runs on your GPU.*
1. Neuron → perceptron → MLP ●
2. Forward pass & computational graphs
3. Backpropagation by hand ●
4. Autograd: build reverse-mode diff ●
5. Loss functions & when to use each
6. Optimizers: SGD, momentum, Adam, schedules ●
7. Initialization (Xavier/He) & why it matters
8. Normalization: batch / layer / group ●
9. Regularization: dropout, weight decay, early stopping ●
10. PyTorch tensors, modules, the training loop ●
11. Data loading, batching, augmentation pipelines
12. Debugging training: NaNs, dead units, overfitting ●
13. Mixed precision, gradient clipping, accumulation

**Under the Trench**
- *Second-order/natural-gradient & K-FAC* — curvature methods for nets.
- *Loss landscape & mode connectivity* — why SGD finds good minima.
- *Lottery ticket hypothesis & pruning* — sparse subnetworks that train alone.
- *Quantization & knowledge distillation* — shrink models for deployment.
- *SAM (sharpness-aware minimization)* — optimize for flat minima.
- *Gradient checkpointing* — trade compute for memory on big models.
- *Neural tangent kernel* — the infinite-width theory link.
- *Hardware: GPU memory, kernels, the roofline* — why your batch OOMs.

**Capstone — Autograd engine + MLP from scratch.** Build a tensor-valued reverse-
mode autograd and an optimizer suite (SGD/momentum/Adam), implement dropout +
batchnorm yourself, and train an MLP on a real dataset matching a torch baseline.
**No `torch.autograd` / `torch.nn` for the core.** *Uses:* ch. 1–12.

---

### 8. CNNs & Computer Vision
1. Convolution & cross-correlation; why it works ●
2. Padding, stride, dilation, receptive field
3. Pooling & downsampling
4. Classic CNNs: LeNet → ResNet (skip connections) ●
5. Batchnorm in CNNs; modern blocks
6. Transfer learning & fine-tuning ●
7. Data augmentation for vision (incl. mixup/cutmix)
8. Object detection: IoU, anchors, NMS ●
9. Detectors: R-CNN family, YOLO, DETR
10. Semantic & instance segmentation (U-Net, Mask R-CNN) ●
11. Vision Transformers (ViT) & hybrids ●
12. Self-supervised vision (contrastive, MAE)

**Under the Trench**
- *Deformable & dilated convolutions* — flexible/large receptive fields.
- *Feature pyramids (FPN)* — multi-scale detection.
- *Keypoint & pose estimation* — heatmap regression.
- *Optical flow & video models* — motion across frames.
- *NeRF & 3D / point clouds* — view synthesis and 3D vision.
- *OCR pipelines* — detection + recognition (you use Whisper's cousin world).
- *Grad-CAM & saliency* — see what a CNN looks at.
- *Model compression for vision (MobileNet, depthwise-separable)* — edge inference.

**Capstone — CNN + detection/segmentation, mostly from scratch.** Implement conv
forward+backward at least once; train a small CNN in torch on an image task;
implement an IoU/NMS pipeline and either a simple detector head or a U-Net
segmenter; report mAP or mIoU. *Uses:* ch. 1–11.

---

### 9. Sequence Models, Attention & Transformers
1. Sequence problems & tokenization basics
2. RNNs; backprop through time ●
3. Vanishing gradients; LSTM & GRU ●
4. Bidirectional & deep recurrent nets
5. Seq2seq & the encoder–decoder
6. Attention, from scratch ●
7. Self-attention & multi-head attention ●
8. Positional encoding (sinusoidal, learned, RoPE) ●
9. The Transformer block (full) ●
10. Training Transformers: warmup, label smoothing, masking
11. Decoding: greedy, beam, sampling, KV cache ●
12. Encoder-only vs decoder-only vs enc-dec (BERT vs GPT vs T5)

**Under the Trench**
- *Efficient attention (Performer, Linformer, sparse, sliding-window)* — beat O(n²).
- *FlashAttention* — IO-aware exact attention that's just faster.
- *Grouped-/Multi-query attention (GQA/MQA)* — shrink the KV cache.
- *ALiBi & long-context positional schemes* — extrapolate past training length.
- *Pointer networks & CTC* — copy mechanisms / alignment-free seq labeling.
- *Memory-augmented & recurrent-memory transformers* — carry state across segments.
- *Speculative & assisted decoding* — generate faster with a draft model.

**Capstone — Transformer from scratch, trained.** Implement multi-head self-
attention, positional encoding, and a full encoder/decoder; train a char-level or
toy-translation model; implement a KV cache for generation. **No `nn.Transformer`.**
*Uses:* ch. 1–12. (nanoGPT-level, self-built.)

---

### 10. Generative Models
1. What "generative" means; likelihood vs implicit
2. Autoencoders & the latent space ●
3. Variational autoencoders: ELBO, reparameterization ●
4. GANs: minimax game, training ●
5. GAN failure modes & fixes (WGAN-GP, etc.)
6. Normalizing flows (change of variables) ●
7. Diffusion models: forward noise, reverse denoise ●
8. DDPM training & sampling; classifier-free guidance ●
9. Latent diffusion & conditioning (text→image idea)
10. Autoregressive generation (pixels/tokens)
11. Evaluating generative models (FID, IS, NLL)

**Under the Trench**
- *Score-based models & SDEs* — the continuous view unifying diffusion.
- *Energy-based models & contrastive divergence* — unnormalized densities.
- *VQ-VAE & discrete latents* — tokenizing images/audio.
- *Consistency & flow-matching models* — few-step fast generation.
- *Restricted Boltzmann machines* — historical, MCMC-trained generators.
- *Conditional GANs / pix2pix / CycleGAN* — paired/unpaired translation.

**Capstone — VAE + diffusion from scratch.** Implement a VAE (reparam, ELBO) and a
DDPM (noise schedule, loss, sampling) on a small image set; add a simple GAN;
compare samples and discuss tradeoffs. *Uses:* ch. 1–11.

---

### 11. Modern & Alternative Architectures
*Current (2026). The move beyond vanilla attention — your research thread.*
1. The efficiency problem: O(n²), KV-cache cost ●
2. Linear & kernelized attention recap
3. State Space Models: S4 → SSD intuition ●
4. **Mamba / Mamba-2**: selective state spaces, the scan ●
5. Other recurrents: RWKV, RetNet, Hyena ●
6. Mixture-of-Experts: routing & sparse compute ●
7. MoE in practice: load balancing, Mixtral-style ●
8. Hybrids: Jamba / Samba / Nemotron (Mamba+Attn+MoE) ●
9. Liquid Neural Networks (LNNs)
10. Kolmogorov–Arnold Networks (KANs) ●
11. Cross-architecture distillation (Attention→Mamba)
12. Reading architecture papers systematically; choosing per use-case

**Under the Trench**
- *Mixture-of-Depths / early-exit* — spend compute only where needed.
- *Linear-attention deltas (DeltaNet, Gated DeltaNet)* — newest linear variants.
- *Sparse/Switch routing internals & expert collapse* — why MoE training breaks.
- *Retrieval-augmented architectures (RETRO)* — bake retrieval into the model.
- *Mixture-of-Attention-heads / SwitchHead* — sparsity inside attention.
- *Hardware-aware design (the Mamba trick)* — algorithms shaped by GPU memory.

**Capstone — Build & benchmark an attention alternative.** Implement a minimal
Mamba/SSM block (selective scan) **or** an MoE layer with routing + load balancing,
plus a GQA attention; benchmark throughput and quality vs vanilla attention on a
sequence task; write the tradeoff analysis. *Uses:* ch. 1–11 (and DL Foundations,
Transformers).

---

### 12. NLP & Large Language Models
*Straight into Fixeth + your pgvector RAG world.*
1. Text preprocessing; the tokenization problem ●
2. Subword tokenizers (BPE, WordPiece, Unigram) ●
3. Bag-of-words / TF-IDF → classic text classification ●
4. Static embeddings (Word2Vec/GloVe) ●
5. Contextual embeddings; BERT vs GPT families
6. Using `transformers`: pipelines & inference ●
7. Sentence embeddings & semantic similarity ●
8. Fine-tuning: full vs LoRA/PEFT (with a small run) ●
9. Instruction tuning, RLHF/DPO (the idea)
10. Prompting & structured/JSON output
11. **RAG**: chunking, embedding, vector + BM25 hybrid (RRF), reranking ●
12. Query transformation: rewriting, HyDE, decomposition ●
13. **GraphRAG & agentic RAG** (plan→retrieve→reflect→verify) ●
14. Evaluating LLM/RAG (recall@k, groundedness, RAGAS) ●
15. Multilingual/Bengali: tokenization & script pitfalls

**Under the Trench**
- *Quantization for inference (GPTQ/AWQ, GGUF)* — run big models on your laptop.
- *KV-cache management & paged attention (vLLM)* — serve LLMs efficiently.
- *Long-context tricks & context compression* — fit more, pay less.
- *Speculative decoding* — faster generation with a draft model.
- *Structured generation / constrained decoding (grammars)* — guarantee valid output.
- *Tool use & function calling internals* — how agents call APIs.
- *Embedding model fine-tuning & hard-negative mining* — sharpen retrieval.
- *Guardrails, jailbreak & prompt-injection defense* — production safety.
- *Classic NLP (NER, POS, dependency parsing, coref)* — still useful, pre-LLM.

**Capstone — RAG system from scratch + eval.** Build chunking, a hybrid index
(dense + BM25 with RRF), a reranker, query rewriting/HyDE, and generation; add a
small agentic loop (retrieve→reflect→retrieve); evaluate retrieval (recall@k,
precision@k) and answer groundedness on a QA set. **No LangChain/LlamaIndex — wire
it yourself.** *Uses:* ch. 1–15. (Mirrors Fixeth.)

---

### 13. Reinforcement Learning
*Tabular → deep, Sutton-grounded.*
1. The RL problem; agent–environment; reward ●
2. Multi-armed bandits; explore vs exploit; UCB ●
3. Markov Decision Processes; value functions
4. Dynamic programming: policy & value iteration ●
5. Monte Carlo prediction & control
6. Temporal-difference learning; SARSA; Q-learning ●
7. n-step & eligibility traces (TD(λ))
8. Function approximation; the deadly triad
9. Deep Q-Networks: replay, target nets ●
10. Policy gradients: REINFORCE; baselines ●
11. Actor–critic; A2C; PPO ●
12. Continuous control: DDPG, TD3, SAC
13. Model-based RL & planning (Dyna, MCTS/AlphaZero)

**Under the Trench**
- *Offline / batch RL (CQL, BCQ)* — learn from logged data, no environment.
- *Inverse RL & imitation (behavior cloning, GAIL)* — recover reward from demos.
- *Distributional RL (C51, QR-DQN)* — model the whole return distribution.
- *Multi-agent RL* — cooperation/competition among agents.
- *Exploration beyond ε-greedy (intrinsic/curiosity, RND)* — sparse-reward tasks.
- *Hierarchical RL & options* — temporally extended actions.
- *RLHF as RL* — where PPO meets language models.
- *Bandits in production (Thompson sampling, contextual)* — recommendation/ads.

**Capstone — Tabular → deep RL from scratch.** Implement value iteration,
Q-learning, and SARSA on a gridworld; then DQN (replay + target net) and
REINFORCE/PPO on CartPole; compare sample efficiency. **No RL libraries (env API
only).** *Uses:* ch. 1–11.

---

### 14. Graph Machine Learning
1. Graphs: representations, sparsity, tasks
2. Classic node features & centralities
3. Node embeddings: DeepWalk, node2vec ●
4. The message-passing framework ●
5. Graph Convolutional Networks (GCN) ●
6. GraphSAGE (sampling, inductive) ●
7. Graph Attention Networks (GAT) ●
8. Pooling & graph-level readout (graph classification)
9. Link prediction & negative sampling ●
10. Scaling GNNs (neighbor/cluster sampling)
11. Knowledge-graph embeddings (TransE, etc.)

**Under the Trench**
- *Spectral graph theory & the graph Laplacian* — the math under GCN.
- *Over-smoothing & over-squashing* — why deep GNNs degrade.
- *Heterogeneous & temporal graphs* — multi-type / evolving graphs.
- *Graph transformers* — attention over graphs.
- *Expressive power & the WL test* — what GNNs can't distinguish.
- *Community detection & graph clustering* — Louvain, modularity.
- *GraphRAG link* — KG construction feeds your RAG course.

**Capstone — GNN from scratch + real graph task.** Implement a GCN layer (message
passing) from scratch, then build GraphSAGE/GAT in a framework; do node
classification and link prediction (with negative sampling) on a real graph;
report metrics. *Uses:* ch. 1–11.

---

### 15. Recommender Systems
1. The recommendation problem; explicit vs implicit
2. Evaluation: NDCG, MAP, recall@k, temporal splits ●
3. Neighborhood CF (user/item-based) ●
4. Matrix factorization: SVD/ALS ●
5. Implicit feedback: BPR, weighted ALS ●
6. Factorization machines ●
7. Neural CF & two-tower retrieval ●
8. Sequential / session-based (GRU4Rec, SASRec)
9. Content & hybrid recommenders; cold-start ●
10. Candidate generation → ranking (two-stage)
11. Bandits & online learning for recsys

**Under the Trench**
- *Wide & Deep / DeepFM / DLRM* — industrial CTR architectures.
- *Graph-based recsys (LightGCN)* — CF as a graph problem.
- *Diversity, novelty, serendipity, fairness* — beyond accuracy.
- *Exposure bias & debiasing* — logged data is not random.
- *Approximate nearest neighbors (FAISS/HNSW)* — serve retrieval at scale.
- *Multi-task & multi-objective ranking* — optimize clicks + dwell + revenue.
- *Reranking & calibration in ranking* — final-stage polish.

**Capstone — Recommender stack.** Implement matrix factorization (ALS + BPR) from
scratch, a two-tower neural recommender, and a sequential model; evaluate with
ranking metrics under temporal splits; handle cold-start. *Uses:* ch. 1–10.

---

### 16. Bayesian & Probabilistic ML
1. Bayesian inference recap; priors & posteriors ●
2. Conjugate models end-to-end ●
3. Why sampling: the intractable posterior
4. MCMC: Metropolis–Hastings from scratch ●
5. Gibbs sampling ●
6. Hamiltonian Monte Carlo & NUTS (the idea)
7. Convergence diagnostics (R-hat, ESS, trace) ●
8. Probabilistic programming (PyMC/NumPyro) ●
9. Hierarchical / multilevel models ●
10. Variational inference & the ELBO ●
11. Gaussian processes from scratch ●
12. Bayesian deep learning (MC dropout, ensembles)

**Under the Trench**
- *Empirical Bayes* — estimate the prior from the data.
- *Nonparametric Bayes (Dirichlet process)* — infinite mixtures, unknown #clusters.
- *Bayesian optimization* — sample-efficient black-box tuning (links to HPO).
- *Probabilistic graphical models (Bayes nets, MRFs, belief propagation)* — structured joints.
- *Expectation propagation* — an alternative to VI.
- *Stochastic VI & normalizing-flow posteriors* — scale/flexibility for VI.
- *Causal Bayesian models & do-calculus* — intervention, not just correlation.

**Capstone — Probabilistic modeling from scratch + PPL.** Implement Metropolis–
Hastings and Gibbs on a hierarchical model from scratch; rebuild it in a PPL and
run full posterior + diagnostics (R-hat, ESS); fit a Gaussian Process regressor
from scratch. *Uses:* ch. 1–11 (and Prob/Stats foundations).

---

### 17. Evaluation, Tuning & Interpretability
Written in the book style of CLAUDE.md rule 13, one topic per chapter.

*Measures:* 1. Confusion matrix · 2. ROC curves · 3. Precision–recall curves · 4. Several classes · 5. Regression ·
6. Rankings · 7. Uncertainty of a score
*Decisions:* 8. Thresholds from costs · 9. Capacity and several actions · 10. Calibration · 11. Changed base rates
*Validation:* 12. Leaks · 13. Nested cross-validation · 14. Comparing two models · 15. The winner's curse
*Tuning:* 16. Grid and random search · 17. Bayesian optimization · 18. Optuna · 19. Stopping trials early ·
20. Several objectives
*Explaining:* 21. Importance · 22. Partial dependence · 23. Accumulated effects · 24. Shapley values · 25. SHAP ·
26. Surrogate models · 27. Counterfactuals
*After the training:* 28. Error analysis · 29. Wrong labels · 30. Fairness · 31. Keeping track of experiments

**Under the Trench**
- *Conformal prediction sets* — sets of classes that contain the right one with a guaranteed frequency, built from the scores on held-out data.
- *Influence functions* — estimate how a prediction would change if one training case were removed, without training again.
- *Data Shapley* — the Shapley value with training cases as players, which measures what each case contributes to the quality.
- *Concept activation vectors* — test whether a network uses a concept that people understand, such as "striped", by a direction in its inner representation.
- *Partial AUC* — the area under the ROC curve within the range of false positive rates that is acceptable in use.
- *Always-valid inference* — intervals that remain correct although one looks at a running comparison every day.
- *Population-based training* — changes the settings of many parallel networks during their training and copies the good ones.
- *Multi-fidelity Gaussian processes* — combine cheap rough trials and expensive exact ones in one surrogate model.
- *Population stability index* — a common number for the change of a distribution in operation, with rules of thumb for alarms.
- *Causal fairness* — asks whether a decision would have been the same if the person had belonged to the other group, with a causal model.

**Capstone — An evaluation and tuning system.** A program that divides the data, measures with own functions and intervals,
tunes with early stopping, calibrates, sets a threshold from costs, explains the model, searches weak slices and wrong labels,
and compares the present with the new model in a report. *Uses:* ch. 1–31.

---

### 18. Applied / Competition ML (Kaggle)
Written in the book style of CLAUDE.md rule 13, one topic per chapter.

*Reading the task:* 1. How competitions work · 2. The metric · 3. Leaks · 4. Noise of the leaderboard
*Validation:* 5. Validation scheme · 6. Validation and leaderboard · 7. Seeds and repetitions · 8. Adversarial validation ·
9. Importance weights
*Features:* 10. First baselines · 11. Statistics of groups · 12. Counts and combined categories · 13. Features from the past ·
14. Target encoding in folds · 15. Anonymous columns · 16. Hidden entities · 17. Selecting features
*Combining:* 18. Why averaging works · 19. Blend weights · 20. Ranks and logits · 21. Stacking · 22. Hill climbing
*The last days:* 23. Pseudo-labels · 24. Post-processing for the metric · 25. Final training · 26. Submission files ·
27. Final choice and report

**Under the Trench**
- *Multi-level stacking* — three or more levels of models, where each level needs clean out-of-fold predictions of the one before.
- *Metric mathematics* — knowing for each metric the best constant, the best transformation of the target and the gradient, before the first model is trained.
- *Learning with noisy labels* — losses and filters that reduce the weight of rows whose given label is probably wrong.
- *Denoising autoencoder features* — a network learns to repair rows with swapped values, and its inner layers become features for other models.
- *Test-time training* — adapting a model on the unlabelled test rows during the submission run.
- *Knowledge distillation* — one small model is trained on the soft predictions of a large ensemble.
- *RAPIDS cuDF and cuML* — data frames and classical models on graphics cards, which make hundreds of feature experiments per day possible.
- *Adversarial weight perturbation* — training against small changes of the weights, which has stabilized many text and image models in competitions.

**Capstone — A complete competition.** From the description of the task and the search for leaks to a defended validation,
measured feature blocks, at least five models, an honest blend, pseudo-labels, post-processing, a tested submission file and a
report that can be repeated. *Uses:* ch. 1–27.

---

### 19. System Design & Architecture
*General distributed systems → ML systems. Concept + diagram + (often) a runnable
Python demo + a paper design exercise. DDIA-grounded.*

**Fundamentals**
1. How to approach a design: requirements → API → data → scale
2. Back-of-envelope estimation; latency numbers ●

**Building blocks**
3. Clients, servers, proxies, reverse proxies, load balancers
4. Load-balancing & **consistent hashing** (build it) ●
5. Caching: where/what/eviction; **LRU/LFU from scratch** ●
6. Cache invalidation & stampede protection ●
7. **Bloom filters** (build one) ●
8. Message queues, pub/sub, event-driven design
9. CDNs & object/blob storage

**Data layer (DDIA)**
10. SQL vs NoSQL; pick by access pattern
11. Storage engines: **B-tree vs LSM-tree** ●
12. Indexing & query plans (why your query is slow)
13. Replication: leader/follower, multi-leader, leaderless/quorums
14. Partitioning / **sharding** ●
15. Transactions: ACID, isolation levels, snapshot isolation, serializability
16. CAP, linearizability vs causal consistency ●
17. Consensus: Raft / Paxos (the idea)
18. Batch vs stream processing; change data capture

**Scale & reliability**
19. Stateless services & horizontal scaling
20. **Rate limiting: token bucket / leaky bucket** (build it) ●
21. Idempotency, retries, **backoff + jitter** (simulate thundering herd) ●
22. Circuit breakers, bulkheads, backpressure
23. Observability: logs, metrics, traces, SLO/SLI

**ML systems design**
24. Training vs serving; batch vs online (real-time) inference
25. Feature stores & training/serving skew
26. Model registry, versioning, shadow & canary rollout
27. **RAG system architecture** end-to-end (ingest→embed→store→retrieve→rerank→generate) ●
28. Data/feature pipelines; where n8n / Airflow fit
29. Production monitoring: data & concept drift, feedback loops

**Case studies (design exercises)**
30. Design: URL shortener · news feed · chat · a job-scraper pipeline (yours) ·
    a vector-search service · a ZATCA e-invoicing SaaS backend (yours)

**Under the Trench**
- *Vector clocks & CRDTs* — track causality / merge concurrent edits.
- *Two-phase / three-phase commit & sagas* — distributed transactions and their escape hatch.
- *Gossip & membership protocols* — how clusters agree who's alive.
- *Quorum math (R+W>N) & read repair* — tune consistency vs availability.
- *Bulk data formats (Parquet/Arrow/Avro) & columnar warehouses* — analytics storage.
- *Lambda vs Kappa architecture* — batch+stream vs stream-only.
- *Multi-region, consistency, and clock skew (Spanner/TrueTime)* — global systems.
- *Idempotency keys & exactly-once semantics* — the hard part of queues.

**Capstone — Build a sharded, cached, rate-limited service + design one big system.**
Implement a key-value service with consistent-hashing sharding, an LRU cache with
stampede protection, a token-bucket limiter, a bloom filter, and retries with
backoff+jitter; load-test it; write the design doc (CAP/consistency tradeoffs).
Then fully design one large system on paper (e.g., your RAG service or e-invoicing
SaaS). *Uses:* ch. 1–30.

---

### 20. MLOps & Productionization
*Lean; complements System Design's ML section.*
1. Packaging a model: artifacts, schemas, versioning
2. Serving with FastAPI: async, batching ●
3. Containerizing; resource limits; reproducible builds
4. CI/CD for models (test data, test the model, gate on metrics) ●
5. Pipelines & scheduling (n8n / Airflow) — your world ●
6. Experiment & model tracking (MLflow-style)
7. Monitoring: drift, data quality, alerting ●
8. Retraining triggers & the feedback loop
9. Cost, latency, and scaling inference

**Under the Trench**
- *Feature stores (Feast)* — consistent offline/online features in production.
- *Model/data versioning (DVC) & lineage* — reproduce any past result.
- *Canary / shadow / A-B model rollout* — ship safely.
- *Edge & on-device deployment (ONNX, TFLite)* — run off the server.
- *GPU serving & batching (Triton, vLLM)* — high-throughput inference.
- *Infra as code & GitOps* — your Proxmox/WireGuard world, formalized.
- *Data/ML observability platforms* — end-to-end quality tracking.

**Capstone — Productionize a model end to end.** Package a model with a schema,
serve via FastAPI (async + batched), containerize with limits, add a CI gate on
metrics, a drift monitor, and a retraining trigger wired through n8n/Airflow;
document the lifecycle. *Uses:* ch. 1–9. (Your pipeline/deploy world.)

---

## 4. Cross-links (study one, reinforce another)

- Math→SVD/PCA ↔ Classical ML→PCA ↔ Generative→latent spaces
- Prob/Stats→calibration/bias-variance ↔ Eval→calibration ↔ Classical ML→model selection
- Prob/Stats→MCMC/VI ↔ Bayesian ML (full treatment)
- DL Foundations→autograd ↔ every deep-learning course
- Sequence/Transformers ↔ Modern Architectures ↔ NLP/LLMs (same backbone, three lenses)
- NLP→RAG ↔ System Design→RAG architecture ↔ Graph ML→GraphRAG
- Eval→HPO/Optuna ↔ Bayesian→Bayesian optimization ↔ Kaggle→tuning
- Data Wrangling→leakage/validation ↔ Kaggle→trustworthy CV (the same discipline)
- MLOps ↔ System Design→ML systems (build vs design two views of production)

## 5. Build order

1. **Phase 0 — platform:** Next.js shell (menu, sidebar, page template), wire
   `TryItYourself` to the runner. Backend already done & tested.
2. **Phase 1 — prove the loop:** Classical ML ch. 1–4 end-to-end (concept →
   example → try-it → exercise) + the per-page kernel session.
3. **Phase 2 — Foundations:** Python · Math · Prob/Stats · Data Wrangling.
4. **Phase 3 — Core ML:** finish Classical ML · Time Series · Eval/Tuning · Kaggle.
5. **Phase 4 — Deep Learning:** DL Foundations · CNN/CV · Sequence/Transformers ·
   Generative · Modern Architectures · NLP/LLMs.
6. **Phase 5 — Specialized:** RL · Graph ML · RecSys · Bayesian.
7. **Phase 6 — Systems:** System Design · MLOps.

Per course, write chapters first, then Under-the-Trench stubs, then the capstone
spec (with its no-AI rule and acceptance criteria).

## 6. Reference anchors (honest grounding)

The topic spines were cross-checked against standard references and current work,
then reorganized and described in our own words:
- **Classical ML & Stats:** ISLR, ESL (Hastie/Tibshirani/Friedman).
- **Deep Learning:** Goodfellow–Bengio–Courville; CS231n (vision); CS224n (NLP).
- **Reinforcement Learning:** Sutton & Barto (2nd ed.) + modern deep-RL.
- **System Design / data layer:** Designing Data-Intensive Applications (Kleppmann).
- **Modern architectures & RAG (2025–2026):** Mamba/Mamba-2, MoE, RWKV/RetNet,
  Jamba/Nemotron hybrids; advanced/Graph/agentic RAG, RAGAS-style evaluation.

These are anchors, not the source of the wording — every chapter and capstone here
is written for this site and for your background.
