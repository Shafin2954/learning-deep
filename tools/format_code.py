#!/usr/bin/env python3
"""Make the Python code of chapters readable: one statement per line, short lines.

    python tools/format_code.py FILE...            rewrite the statements that need it
    python tools/format_code.py --check FILE...    only report
    python tools/format_code.py --over 100 FILE... leave lines of up to 100 characters alone

A statement is touched when it has a line longer than LIMIT characters (or --over) or shares its line with another one.
It is formatted with `ruff format`; long strings are split, long trailing comments move above their line, and
short arguments are packed together. Everything else keeps its layout, such as matrices written in rows.
The syntax tree before and after must be equal, so the outputs stay valid. Needs Python 3.12 and ruff.
"""
import ast
import io
import re
import subprocess
import sys
import textwrap
import tokenize

LIMIT = 64
OVER = LIMIT
FENCE = re.compile(r"^```(python|)\n(.*?)^```[ \t]*$", re.M | re.S)


def ruff(src, width=LIMIT):
    cmd = ["ruff", "format", "--isolated", "--line-length", str(width), "--target-version", "py312",
           "--config", "format.quote-style='preserve'", "--config", "format.skip-magic-trailing-comma=true", "-"]
    r = subprocess.run(cmd, input=src, capture_output=True, text=True)
    if r.returncode:
        raise SyntaxError(r.stderr.strip())
    return re.sub(r"\n\n\n+", "\n\n", r.stdout)


def tokens(src):
    return list(tokenize.generate_tokens(io.StringIO(src).readline))


def pieces(body, is_f, room):
    """Cut the inside of a string after spaces that lie outside of replacement fields."""
    cuts, depth, i = [], 0, 0
    while i < len(body):
        c = body[i]
        if c == "\\":
            i += 2
            continue
        if is_f and body[i:i + 2] in ("{{", "}}") and depth == 0:
            i += 2
            continue
        depth += is_f and ((c == "{") - (c == "}"))
        if c == " " and depth == 0 and i + 1 < len(body) and body[i + 1] != " ":
            cuts.append(i + 1)
        i += 1
    out, start = [], 0
    while len(body) - start > room:
        ok = [c for c in cuts if start < c <= start + room] or [c for c in cuts if c > start][:1]
        if not ok:
            break
        out.append(body[start:ok[-1]])
        start = ok[-1]
    return out + [body[start:]]


def split_strings(src):
    lines = src.split("\n")
    spans, stack, depth = [], [], 0
    for t in tokens(src):
        if t.type == tokenize.OP and not stack:
            depth += (t.string in "([{") - (t.string in ")]}")
        if t.type == tokenize.FSTRING_START:
            stack.append(t)
        elif t.type == tokenize.FSTRING_END:
            a = stack.pop()
            if not stack:
                spans.append((a.start, t.end, depth))
        elif t.type == tokenize.STRING and not stack:
            spans.append((t.start, t.end, depth))
    for (r, a), (r2, b), depth in reversed(spans):
        line = lines[r - 1]
        if r != r2 or len(line) <= LIMIT:
            continue
        m = re.match(r"([A-Za-z]*)(\"\"\"|'''|\"|')", line[a:b])
        if len(m[2]) == 3 or (not depth and line.strip() == line[a:b]):
            continue
        indent = len(line) - len(line.lstrip())
        p = pieces(line[a + m.end():b - 1], "f" in m[1].lower(), LIMIT - indent - 8)
        if len(p) > 1:
            plain = m[1].lower() == "f"
            p = [(m[1] if not plain or re.search(r"[{}]", x) else "") + m[2] + x + m[2] for x in p]
            lines[r - 1] = line[:a] + " ".join(p) + line[b:]
    return "\n".join(lines)


def move_comments(src):
    lines = src.split("\n")
    for t in reversed([t for t in tokens(src) if t.type == tokenize.COMMENT]):
        r, c = t.start
        line = lines[r - 1]
        if len(line) <= LIMIT:
            continue
        indent = line[:len(line) - len(line.lstrip())]
        text = textwrap.wrap(t.string.lstrip("# "), LIMIT - len(indent) - 2)
        above = [f"{indent}# {x}" for x in text]
        code = line[:c].rstrip()
        lines[r - 1:r] = above + ([code] if code else [])
    return "\n".join(lines)


def pack(src):
    """Put short positional arguments or list items together instead of one on each line."""
    lines, out, i = src.split("\n"), [], 0
    while i < len(lines):
        line = lines[i]
        out.append(line)
        i += 1
        if not line.endswith(("(", "[")):
            continue
        pad = " " * (len(line) - len(line.lstrip()))
        j = i
        while j < len(lines) and lines[j].startswith(pad + "    ") and lines[j][len(pad) + 4] != " ":
            j += 1
        items = [x.strip() for x in lines[i:j]]
        if len(items) < 3 or j == len(lines) or lines[j][:len(pad) + 1] not in (pad + ")", pad + "]"):
            continue
        if any(not x.endswith(",") or x[0] in "[({" or re.match(r"[*\w]+=[^=]", x) for x in items):
            continue
        units = []
        for x in items:
            if units and re.fullmatch(r"f?[\"'][^\"']*[\"'],", units[-1]) and x[0] not in "\"'" and not x.startswith("f\"") \
                    and len(pad) + 5 + len(units[-1]) + len(x) <= LIMIT:
                units[-1] += " " + x
            else:
                units.append(x)
        row = ""
        for u in units:
            if row and len(pad) + 5 + len(row) + len(u) > LIMIT:
                out.append(pad + "    " + row)
                row = u
            else:
                row = f"{row} {u}".strip()
        out.append(pad + "    " + row.rstrip(","))
        i = j
    return "\n".join(out)


def needs(src):
    if any(len(line) > OVER for line in src.split("\n")):
        return True
    return any(t.type == tokenize.OP and t.string == ";" for t in tokens(src))


def tidy(src):
    out = ruff(move_comments(ruff(src, 320)))
    for _ in range(3):
        new = ruff(move_comments(split_strings(out)))
        if new == out:
            break
        out = new
    return pack(out.rstrip("\n"))


def format_block(src):
    tree, lines = ast.parse(src), src.split("\n")
    groups = []
    for n in tree.body:
        first = min([n.lineno] + [d.lineno for d in getattr(n, "decorator_list", [])])
        if groups and first <= groups[-1][1]:
            groups[-1][1] = n.end_lineno
        else:
            groups.append([first, n.end_lineno])
    for a, b in reversed(groups):
        part = "\n".join(lines[a - 1:b])
        if needs(part):
            new = tidy(part).split("\n")
            if re.search(r"^(def|class) ", "\n".join(new), re.M) and len(new) > 1:
                new = ([""] if a > 1 and lines[a - 2].strip() and lines[a - 2][0] != "#" else []) + new
                new += [""] if b < len(lines) and lines[b].strip() else []
            lines[a - 1:b] = new
    for i in reversed(range(len(lines))):
        if lines[i].startswith("#") and len(lines[i]) > OVER:
            lines[i:i + 1] = ["# " + x for x in textwrap.wrap(lines[i].lstrip("# "), LIMIT - 2)]
    out = "\n".join(lines)
    if ast.dump(ast.parse(out)) != ast.dump(tree):
        raise SyntaxError("the syntax tree changed")
    return out


def run(path, check):
    text = open(path, encoding="utf-8").read()
    bad, parts, last, state = 0, [], 0, None
    for m in re.finditer(r"^```([^\n]*)\n(.*?)^```[ \t]*$", text, re.M | re.S):
        if m[1].strip() not in ("python", ""):
            continue
        src = m[2]
        try:
            ast.parse(src)
            if not m[1].strip() and not re.search(r"^\s*(def|for|import|from|class|return|print)\b", src, re.M):
                continue
            if not needs(src):
                continue
            new = format_block(src)
        except (SyntaxError, tokenize.TokenError, IndentationError) as e:
            if m[1].strip():
                print(f"{path}: block skipped: {str(e).splitlines()[0]}")
            continue
        if new != src:
            bad += 1
            parts += [text[last:m.start(2)], new]
            last = m.end(2)
    if bad and not check:
        open(path, "w", encoding="utf-8").write("".join(parts) + text[last:])
    return bad


if __name__ == "__main__":
    args = sys.argv[1:]
    check = "--check" in args
    if "--over" in args:
        k = args.index("--over")
        OVER = int(args[k + 1])
        del args[k:k + 2]
    total = {f: run(f, check) for f in args if f != "--check"}
    for f, n in total.items():
        if n:
            print(f"{f}: {n} block(s) {'to format' if check else 'formatted'}")
    sys.exit(bool(check and any(total.values())))
