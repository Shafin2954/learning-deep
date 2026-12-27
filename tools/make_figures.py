#!/usr/bin/env python3
"""Run a chapter and save every matplotlib figure it shows as a PNG the site can display.

    python3 tools/make_figures.py courses/<slug>/NN-chapter.mdx

- Blocks run top to bottom in one namespace, like tools/fill_outputs.py; plt.show() saves instead.
- Images go to web/public/figures/<slug>/<NN>-<k>.png (k counts figures down the page).
- An image line is placed after the block's ```output (or after the code if it has none).
  Lines written by an earlier run are replaced, so running it twice is safe.
"""
import contextlib
import io
import os
import re
import sys
from pathlib import Path

os.environ["MPLBACKEND"] = "Agg"
os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.path.insert(0, str(Path(__file__).resolve().parent))

import matplotlib.pyplot as plt  # noqa: E402

from fill_outputs import parse  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def describe(fig):
    titles = [ax.get_title() for ax in fig.axes if ax.get_title()]
    if fig._suptitle is not None:
        titles.insert(0, fig._suptitle.get_text())
    return re.sub(r"[\[\]\n$]", " ", "; ".join(titles)) or "Figure"


def main():
    path = Path(sys.argv[1]).resolve()
    course, num = path.parent.name, path.name.split("-")[0]
    old = re.compile(rf"^!\[.*\]\(/figures/{course}/{num}-\d+\.png\)$")
    kept = []
    for line in path.read_text(encoding="utf-8").split("\n"):
        if old.match(line):
            if kept and kept[-1] == "":
                kept.pop()
            continue
        kept.append(line)
    lines, blocks = kept, parse(kept)
    out_dir = ROOT / "web/public/figures" / course
    ns, count, inserts, current = {"__name__": "__main__"}, 0, [], []

    def show(*_, **__):
        nonlocal count
        for n in plt.get_fignums():
            fig = plt.figure(n)
            count += 1
            out_dir.mkdir(parents=True, exist_ok=True)
            fig.savefig(out_dir / f"{num}-{count}.png", dpi=110, bbox_inches="tight", facecolor="white")
            current.append(f"![{describe(fig)}](/figures/{course}/{num}-{count}.png)")
        plt.close("all")

    plt.show = show
    for i, (kind, s, e) in enumerate(blocks):
        if kind != "python":
            continue
        current.clear()
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile("\n".join(lines[s + 1:e]), f"{path.name}:{s + 1}", "exec"), ns)
        plt.close("all")
        if current:
            has_output = i + 1 < len(blocks) and blocks[i + 1][0] == "output"
            inserts.append((blocks[i + 1][2] if has_output else e, list(current)))
    for end, images in reversed(inserts):
        lines[end + 1:end + 1] = [x for img in images for x in ("", img)]
    path.write_text("\n".join(lines), encoding="utf-8")
    print(f"{count} figures for {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
