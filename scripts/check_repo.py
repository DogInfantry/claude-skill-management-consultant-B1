"""Repo checks. Standard library only. Run: python scripts/check_repo.py

Structure: links and anchors resolve, every reference file is routed exactly once in
SKILL.md, long files have a contents list, the case index matches the case files,
and file counts in the root documents are current.

Math: every line in a ```calc block is recomputed.
  label: 1,200 × 45% × $30 = $16,200 per week   # note
  "="  the stated result must be the correct rounding of the calculation
  "≈"  the stated result must be within 3%
  Suffixes touch the number: 45% 20k 1.5M 2B 3L (lakh) 4cr (crore). Other words are ignored.
"""
import ast
import operator
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / "skill"
SCALE = {"%": 0.01, "k": 1e3, "M": 1e6, "B": 1e9, "L": 1e5, "cr": 1e7}
NUM = re.compile(r"(?<![\w.])(\d[\d,]*(?:\.\d+)?|\.\d+)(cr\b|[kMBL]\b|%)?")
OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
       ast.Div: operator.truediv, ast.Pow: operator.pow, ast.USub: operator.neg}


def evaluate(text):
    """Value of one side of an equation, plus the size of half a unit in its last digit."""
    ulp = []

    def number(m):
        digits, scale = m.group(1).replace(",", ""), SCALE.get(m.group(2), 1)
        ulp.append(0.5 * 10 ** -len(digits.partition(".")[2]) * scale)
        return f"({float(digits) * scale!r})"

    s = re.sub(r"[₹$€£]", "", text)
    s = NUM.sub(number, s)
    s = re.sub(r"(?<![\d.(])[A-Za-z][\w/²³'-]*", " ", s)
    for a, b in (("×", "*"), ("÷", "/"), ("−", "-"), ("^", "**")):
        s = s.replace(a, b)

    def walk(n):
        if isinstance(n, ast.Constant):
            return n.value
        if isinstance(n, ast.BinOp):
            return OPS[type(n.op)](walk(n.left), walk(n.right))
        if isinstance(n, ast.UnaryOp):
            return OPS[type(n.op)](walk(n.operand))
        raise ValueError(ast.dump(n))

    return walk(ast.parse(s.strip(), mode="eval").body), (ulp[-1] if ulp else 0)


def check_math(path, text=None):
    errors, count, inside = [], 0, False
    text = path.read_text(encoding="utf8") if text is None else text
    for i, raw in enumerate(text.splitlines(), 1):
        if raw.strip().startswith("```"):
            inside = raw.strip() == "```calc"
            continue
        line = raw.split("#")[0].strip()
        if not inside or not line:
            continue
        count += 1
        parts = re.split(r"\s([=≈])\s", line.rsplit(": ", 1)[-1])
        if len(parts) < 3:
            errors.append(f"{path.name}:{i}: no equation: {line}")
            continue
        try:
            left = evaluate(parts[0])[0]
            for op, text in zip(parts[1::2], parts[2::2]):
                right, half = evaluate(text)
                tolerance = abs(left) * 0.03 if op == "≈" else half * 1.001 + 1e-9
                if abs(left - right) > tolerance:
                    errors.append(f"{path.name}:{i}: {line}\n    computed {left:,.6g}, stated {right:,.6g}")
                left = right if op == "≈" else left
        except (ValueError, SyntaxError, KeyError, ZeroDivisionError) as e:
            errors.append(f"{path.name}:{i}: cannot read: {line} ({e})")
    return errors, count


def slug(heading):
    text = re.sub(r"[`*]", "", heading).strip().lower()
    return re.sub(r"\s", "-", re.sub(r"[^\w\s-]", "", text))


def prose(text):
    """Text without fenced blocks, so code samples are not read as headings or links."""
    return re.sub(r"^```.*?^```", "", text, flags=re.M | re.S)


def anchors(text):
    seen, out = {}, set()
    for h in re.findall(r"^#{1,6} (.+)$", prose(text), re.M):
        s = slug(h)
        out.add(f"{s}-{seen[s]}" if s in seen else s)
        seen[s] = seen.get(s, 0) + 1
    return out


def check_structure():
    errors = []
    refs = {p.name: p for p in (SKILL / "references").glob("*.md")}
    studies = {p.name for p in (SKILL / "case-studies").glob("*.md")}
    skill = (SKILL / "SKILL.md").read_text(encoding="utf8")
    routed = re.findall(r"^\| `references/([\w-]+\.md)`", skill, re.M)
    errors += [f"SKILL.md: {n} listed {routed.count(n)} times, expected once" for n in refs if routed.count(n) != 1]
    if skill.count("\n") > 500:
        errors.append("SKILL.md: over 500 lines")

    for path in [*SKILL.rglob("*.md"), *ROOT.glob("*.md")]:
        raw = path.read_text(encoding="utf8")
        text = prose(raw)
        for name in set(re.findall(r"`(?:references/|case-studies/)?([a-z0-9][\w-]*\.md)`", text)):
            if SKILL in path.parents and name not in refs and name not in studies:
                errors.append(f"{path.name}: `{name}` does not exist")
        for target in set(re.findall(r"\]\(([^)\s]+)\)", text)):
            if re.match(r"[a-z]+:", target):
                continue
            file, _, anchor = target.partition("#")
            other = (path.parent / file) if file else path
            if not other.exists():
                errors.append(f"{path.name}: link to {target} is broken")
            elif anchor and other.suffix == ".md" and anchor not in anchors(other.read_text(encoding="utf8")):
                errors.append(f"{path.name}: no heading for {target}")
        if path.name in refs and raw.count("\n") > 100 and not re.search(r"^## (Table of )?Contents", raw, re.M | re.I):
            errors.append(f"{path.name}: over 100 lines without a contents list")

    # code in the index -> file, and the headings that start a case there
    banks = {"M": ("case-bank-interview-classics", r"^## \d+\. "), "Q": ("practice-cases-quantified", r"^## Case \d+"),
             "W": ("case-bank-worked", r"^### [A-I]\d+\. "), "U": ("case-bank-unconventional", r"^## U\d+\. "),
             "N": ("india-guesstimates-and-cases", r"^### \d+\. "), "R": ("product-rca-casebank", r"^## \d+\. "),
             "S": ("product-sense-casebank", r"^## \d+\. "), "A": ("ai-assisted-case-interview", r"^### Run \d+\. ")}
    index = refs["case-practice-index.md"].read_text(encoding="utf8")
    for code, (name, pattern) in banks.items():
        cases = len(re.findall(pattern, refs[name + ".md"].read_text(encoding="utf8"), re.M))
        listed = len(set(re.findall(rf"^\|[^|]+\| {code} (\w+) \|", index, re.M)))
        if cases != listed:
            errors.append(f"case-practice-index.md: {listed} rows for {name}.md, which has {cases} cases")

    for name in ("README.md", "INSTALL.md", "Modelfile", "CITATION.cff", "llms.txt", ".claude-plugin/plugin.json"):
        for n in re.findall(r"\b(\d+)[ -](?:deep-knowledge )?reference (?:files|modules)", (ROOT / name).read_text(encoding="utf8"), re.I):
            if int(n) != len(refs):
                errors.append(f"{name}: says {n} reference files, there are {len(refs)}")
    return errors


def self_test():
    assert slug("Part A: Demand builds") == "part-a-demand-builds"
    assert abs(evaluate("1,200 × 45% × $30")[0] - 16200) < 1e-6
    assert abs(evaluate("(5L + 2cr) ÷ 10")[0] - 2050000) < 1e-6
    assert abs(evaluate("(70 ÷ 48)^(1 ÷ 4) − 1")[0] - 0.09891) < 1e-4
    assert abs(evaluate("18 h/day × 6 days")[0] - 108) < 1e-6
    bad = "```calc\na: 40 × 12 = 490\nb: 7 ÷ 3 = 2.4\nc: 100 ≈ 104\nd: no result\n```"
    good = "```calc\na: 40 × 12 = 480\nb: 7 ÷ 3 = 2.3\nc: 100 ≈ 102\n```"
    assert [len(check_math(ROOT, t)[0]) for t in (bad, good)] == [4, 0]


def main():
    self_test()
    errors, total = check_structure(), 0
    for path in sorted(SKILL.rglob("*.md")):
        found, count = check_math(path)
        errors += found
        total += count
    print("\n".join(errors) or "no errors")
    print(f"{total} calculations checked, {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
