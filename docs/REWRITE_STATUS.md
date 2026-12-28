# Rewrite status (handoff file)

Keep this file current so any session can pick up where the last one stopped.

## Quality bar

A chapter is at the bar when it:

- follows CLAUDE.md, including rule 12 (the plain-language layer);
- has an `output` block with real stdout after every `python` block, Solution blocks included;
- reproduces under `python tools/fill_outputs.py FILE --check` (tiny differences from thread timing are fine).

Depth target: the best reference for the topic (CS229/231n/224n/285, d2l.ai, ESL/ISLR, Bishop, Murphy
PML 1-2, Sutton & Barto, BDA3, Kleppmann, original papers).

## Status per course (2026-12-28)

| Course | Runs with real outputs | Plain-language layer |
|---|---|---|
| python-for-data-work | yes | yes |
| math-optimization (18 chapters; ch. 1-4 in the low-load format) | yes | yes |
| probability-statistics | yes | yes |
| data-wrangling-eda | yes | yes |
| classical-ml | yes | yes |
| eval-tuning | yes | yes |
| time-series-forecasting | yes | yes |
| competition-ml | yes | yes |
| deep-learning-foundations | yes | yes |
| cnns-computer-vision | yes | yes |
| sequence-transformers | yes | yes |
| generative-models | yes | yes |
| modern-architectures | yes | yes |
| nlp-llms | yes | yes |
| reinforcement-learning | yes | yes |
| graph-ml | yes | yes |
| recommender-systems | yes | yes (ch. 7-11: lighter, added around the existing text) |
| bayesian-ml | yes | yes |
| system-design | yes | yes |
| mlops | yes | yes |

The fast-track courses (`foundations-for-llm`, `bengali-llm`, `tabular-kaggle`) are frozen. A rewrite of the
first two exists on the branch `ccr-b10808ff-y3iti6` and is deliberately not merged.

## Low-load rewrite of math-optimization (in progress)

The format is CLAUDE.md rule 13. The old ch. 1 became ch. 1-4 and everything after it moved up by three. Next is
ch. 5 (matrices), then in order. For each: split if it covers two topics, write the new files, run
`tools/renumber_course.py`, draw the figures, fill the outputs, and check every reference link. When all are done, rewrite
the capstone's chapter references, INDEX.md, PLAN.md, README.md and the count in `web/app/page.tsx` once more.

## What is left

1. More figures: only python 12, classical-ml 3-4 and data-wrangling 4-13 have rendered plots so far.
2. The plain-language layer in bayesian-ml, system-design, mlops and recommender-systems 7-11 was added around the
   existing text (openers, analogies, equations in words, recaps, hints). The paragraphs in between are still dense.

## Tools

See "Authoring tools" in CLAUDE.md. `tools/make_figures.py FILE` renders a chapter's matplotlib figures to
`web/public/figures/` and links them.
