# Python for Data Work

Whoever works with data in Python needs three things: arrays for calculating, tables for organizing, and figures for showing.
This course treats all three with the libraries NumPy, pandas, Polars, Matplotlib, seaborn and Plotly. It explains how
numbers lie in memory, how a calculation is expressed for a whole column at once, and how tables are selected, grouped,
joined and reshaped. Every chapter treats one topic, runs real code, and ends with a summary, exercises with solutions, and
annotated references, most of them free.

The course assumes ordinary Python: variables, lists, dictionaries, functions and loops. No knowledge of NumPy or pandas is
needed. Some examples mention averages, standard deviations or normal distributions, which Probability & Statistics explains.

---

## Chapters

**Part 1: Arrays with NumPy**

1. Arrays
2. Number types
3. Operations on whole arrays
4. Sums along an axis
5. Slices and views
6. Masks and positions
7. Broadcasting
8. How arrays lie in memory
9. Matrix products and einsum
10. Random numbers

**Part 2: Tables with pandas**

11. Series and the index
12. DataFrames
13. Selecting rows and columns
14. Sorting, ranking, and counting
15. Text columns
16. Groups and their summaries
17. Calculations within groups
18. Combining tables
19. Reshaping tables
20. Indexes with several levels
21. Dates and times
22. Resampling and moving windows

**Part 3: Speed, memory, and figures**

23. Measuring and improving speed
24. Saving memory
25. Polars
26. Figures with Matplotlib
27. Statistical and interactive plots (ends with an "Under the Trench" section on rarer topics)

**Capstone**

28. A small analytical engine

---

## Study notes

- **The shortest useful path** is 1 to 7, 11 to 13, 16, 18 and 26. It is enough to follow the other courses.
- Chapters 4 and 7 decide how easily everything about neural networks is understood later. Most errors in such programs are
  errors of shape. Do their exercises with pencil and paper before running them.
- Chapters 8 and 9 may be read later. They are needed for attention, convolutions and questions of speed.
- Chapters 16 and 17 belong together, as do 18 and 19, and 21 and 22.
- Chapter 20 may be skipped if you prefer ordinary columns. Return to it when a grouped result has an index with two levels.
- Chapters 23 to 25 become useful when a program is too slow or a table too large.
- Change the examples. The editor below each chapter shares its variables with all blocks on the page.

## Environment

`numpy`, `pandas`, `pyarrow`, `polars`, `numexpr`, `numba`, `matplotlib`, `seaborn`, `plotly`, `scipy` and `statsmodels`,
which also supplies the real datasets, so nothing has to be downloaded. `docker compose up` starts the kernel on port 8000.

## Reference anchors

Each chapter lists its own references. The following guides and books accompany the whole course.

- NumPy, [The absolute basics for beginners](https://numpy.org/doc/stable/user/absolute_beginners.html). Free.
- pandas, [10 minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html). Free.
- W. McKinney, [*Python for Data Analysis*](https://wesmckinney.com/book/), 3rd ed. Free online.
- J. VanderPlas, [*Python Data Science Handbook*](https://jakevdp.github.io/PythonDataScienceHandbook/). Free online.
- C. O. Wilke, [*Fundamentals of Data Visualization*](https://clauswilke.com/dataviz/). Free online.
