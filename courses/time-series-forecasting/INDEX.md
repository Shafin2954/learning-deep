# Time Series & Forecasting

This course treats data that are ordered in time and the prediction of their future. It begins with the description of a
series and with simple rules, and then develops exponential smoothing, ARIMA models, boosting with lag features, models for
several series, models for a changing volatility, and neural networks. Equal weight is given to the evaluation: how a
forecast is tested on the past, and how an honest interval is attached to it. Each chapter treats one topic, builds a short
version in NumPy, compares it with the library and tests it on real series. Every chapter ends with a summary, exercises with
solutions, and annotated references, most of them free.

The course assumes linear regression, the basic notions of probability, and pandas with dates. The chapters on boosting
assume gradient boosting, and the last three use PyTorch, which is explained as far as it is needed.

---

## Chapters

**Part 1: Describing a series**

1. Looking at a time series
2. Autocorrelation
3. Stationarity
4. Differences and unit roots
5. Adjustments before modelling
6. Decomposing a series
7. Decomposition with STL

**Part 2: Forecasts and their evaluation**

8. Simple forecasts
9. Measuring forecast errors
10. Backtesting

**Part 3: Exponential smoothing**

11. Exponential smoothing
12. Smoothing with a trend
13. Smoothing with a season
14. State space models and the Kalman filter

**Part 4: ARIMA**

15. Autoregression
16. Moving average models
17. ARIMA models
18. Seasonal ARIMA models
19. Regression with time series errors

**Part 5: Machine learning**

20. Features for machine learning forecasts
21. Forecasting several steps ahead
22. One model for many series
23. Combining forecasts

**Part 6: Several series**

24. Vector autoregression
25. Granger causality
26. Spurious regression and cointegration

**Part 7: Uncertainty**

27. Changing volatility and ARCH
28. GARCH and volatility forecasts
29. Prediction intervals
30. Quantiles, distributions, and their scores
31. Conformal prediction for time series

**Part 8: Neural networks**

32. Recurrent networks and DeepAR
33. N-BEATS and networks for windows
34. Attention and foundation models (ends with an "Under the Trench" section on rarer topics)

**Capstone**

35. A forecasting system from scratch

---

## Study notes

- **The shortest useful path** is 1, 2, 4, 6, 8 to 13, 15, 17, 20 to 23, 29 and 31. It covers most tasks in practice.
- Chapters 8 to 10 come before every model on purpose. A method that does not beat the seasonal naive rule in a backtest is
  not worth its effort.
- Chapters 15 to 18 build on each other. Chapter 14 may be skipped at first, and no later chapter depends on its details.
- Chapters 24 to 26 matter for economics and for questions about influence, and Chapters 27 and 28 for finance and risk.
- Chapter 30 is useful beyond time series. Its scores apply to every probabilistic prediction.
- Chapters 32 to 34 can be read before the deep learning courses as a first contact with such networks.

## Environment

`numpy`, `pandas`, `scipy`, `statsmodels`, `scikit-learn`, `lightgbm`, `arch` and `torch`. The series come with `statsmodels`
and `arch` or are simulated, so nothing has to be downloaded. `docker compose up` starts the kernel on port 8000. The largest
calculations, the trainings in Chapters 32 to 34, take less than half a minute on an ordinary computer.

## Reference anchors

Each chapter lists its own references. The following books and guides accompany the whole course.

- R. J. Hyndman and G. Athanasopoulos, [*Forecasting: Principles and Practice*](https://otexts.com/fpp3/), 3rd ed. The best
  companion to this course. Free online.
- R. H. Shumway and D. S. Stoffer,
  [*Time Series Analysis and Its Applications*](https://doi.org/10.1007/978-3-319-52452-8), 4th ed. The mathematical theory.
- statsmodels, [Time series analysis](https://www.statsmodels.org/stable/tsa.html). Free.
- K. Sheppard, [arch documentation](https://arch.readthedocs.io/en/latest/). Volatility models and unit root tests. Free.
