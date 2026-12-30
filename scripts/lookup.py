#!/usr/bin/env python3
"""Look up lessons in the belt workbooks from a plain-English request.

    python3 scripts/lookup.py "green belt sprint 4 lessons 3 and 4"
    python3 scripts/lookup.py --json "white S2 L7-8"
    python3 scripts/lookup.py --list "green belt sprint 4"   # or no request: every belt

Reads workbooks/*.html directly, so adding or replacing a workbook file is all it
takes to update the lessons. File names are <belt>.html or <belt>-v<N>.html.

Exit codes: 0 found, 2 request not understood or not in the workbook,
3 more than one workbook matches (ask which version).
"""
import argparse
import functools
import html
import json
import re
import sys
from pathlib import Path

WORKBOOKS = Path(__file__).resolve().parent.parent / "workbooks"
TYPES = {"proc": "do it", "conc": "explain it", "both": "do it and explain it"}
ALIASES = {"grey": "gray", "stem junior": "stem jr", "stemjr": "stem jr", "stem-jr": "stem jr"}
WORDS = {w: str(i) for i, w in enumerate(
    "one two three four five six seven eight nine".split(), 1)}


class LookupFailed(Exception):
    def __init__(self, message, code=2):
        super().__init__(message)
        self.code = code


def text(fragment):
    fragment = re.sub(r"<svg.*?</svg>|<!--.*?-->", "", fragment, flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", fragment))).strip()


def find(pattern, source, default=""):
    match = re.search(pattern, source, re.S)
    return match.group(1) if match else default


def workbooks():
    """{belt: {version or '': path}}"""
    found = {}
    for path in sorted(WORKBOOKS.glob("*.html")):
        belt, _, version = path.stem.partition("-v")
        found.setdefault(belt.replace("-", " "), {})[version] = path
    return found


def parse_skill(chunk):
    head, _, rest = chunk.partition('class="sk-gates"')
    details = [text(d) for d in re.findall(r'class="cmd"><span class="box"></span>(.*?)</div>', head, re.S)]
    if not details:  # labs: a list of steps, each beside its own checkbox
        after = head.partition('class="sk-xp"')[2].partition("</div>")[2]
        details = [t for t in (text(d) for d in re.findall(r"<span>(.*?)</span>", after, re.S)) if t]
    sub = text(find(r'class="sk-sub">(.*?)</div>', head))
    name = text(find(r'class="sk-name">(.*?)</div>', head))
    return {
        "name": name,
        "type": TYPES.get(find(r'class="sk-dot (\w+)"', head), ""),
        "detail": sub.partition("·")[2].strip(),
        "checklist": details,
        "lab": 'skill lab' in chunk[:40] or bool(re.match(r"(lab|class project|project)\b", name, re.I)),
    }


@functools.lru_cache(maxsize=None)
def parse_workbook(path):
    source = re.sub(r"[A-Za-z0-9+/=]{2000,}", "", path.read_text(encoding="utf-8"))
    sprints = {}
    for band in re.split(r'(?=class="band")', source)[1:]:
        number = re.search(r"Sprint (\d+)", text(find(r'class="no">(.*?)</div>', band)))
        if number:
            sprints[int(number.group(1))] = {
                "name": text(find(r"<h2[^>]*>(.*?)</h2>", band)),
                "build": text(find(r'class="buildline"[^>]*>(.*?)</div>', band)),
            }
    lessons = []
    for page in re.split(r'(?=class="l1head")', source)[1:]:
        label = text(find(r'class="no">(.*?)</span>', page))
        numbers = [int(n) for n in re.findall(r"\d+", label)]
        if len(numbers) < 2:
            continue
        note = find(r'class="footnote">(.*?)</div>', page)
        body = page.partition('class="notes"')[0].partition('class="footnote"')[0]
        chunks = re.split(r'(?=class="skill(?: lab)?")', body)
        tip = text(note.partition("Instructor:")[2])
        lessons.append({
            "sprint": numbers[0],
            "first": numbers[1],
            "last": numbers[-1],
            "label": label,
            "title": text(find(r'class="t">(.*?)</span>', page)),
            "intro": text(find(r'class="intro">(.*?)</p>', page)),
            "objectives": [parse_skill(c) for c in chunks[1:]],
            "instructor_note": tip,
        })
    return {"sprints": sprints, "lessons": lessons}


def expand(spec):
    numbers = []
    for start, end in re.findall(r"(\d+)(?:\s*(?:-|to|through|thru)\s*(\d+))?", spec):
        numbers += range(int(start), int(end or start) + 1)
    return numbers


def parse_request(request):
    query = " " + re.sub(r"[–—]", "-", request.lower()) + " "
    for word, digit in {**ALIASES, **WORDS}.items():
        query = re.sub(rf"\b{re.escape(word)}\b", digit, query)
    books = workbooks()
    belts = [b for b in books if re.search(rf"\b{b}\b", query)]
    if len(belts) != 1:
        problem = "Name one belt at a time" if belts else "No workbook for that belt"
        raise LookupFailed(f"{problem}. Available: {', '.join(b.title() for b in books)}.")
    version = find(r"\b(?:v|version )\s*(\d+)\b", query)
    query = re.sub(r"\b(?:v|version )\s*\d+\b", " ", query)
    query = re.sub(r"\bs\s*(\d+)\s*[-,:]?\s*(?=[lh]\s*\d)", r" sprint \1 ", query)
    query = re.sub(r"\bs(\d+)\b", r" sprint \1 ", query)
    parts = re.split(r"\bsprints?\b", query)[1:]
    wanted = []
    unit = r"\b(?:lessons?|hours?|hrs?|class(?:es)?|days?|[lh](?=\s*\d))"
    for part in parts:
        sprint = re.match(r"\s*#?(\d+)", part)
        if not sprint:
            continue
        # Drop trailing details such as "for 8 kids" or "60 minutes".
        tail = re.sub(r"\b\d+\s*(?:min|minute|kid|student|hour(?=s?\s+(?:long|class|deck)))\w*", " ", part[sprint.end():])
        numbers = []
        for spec in re.findall(unit + r"\s*#?((?:\d+|[\s,&+#-]|and\b|to\b|through\b|thru\b|" + unit + r")+)", tail):
            numbers += expand(spec)
        wanted.append((int(sprint.group(1)), sorted(set(numbers))))
    if len(wanted) == 1 and not wanted[0][1]:  # "lessons 3 and 4 of green belt sprint 4"
        before = re.split(r"\bsprints?\b", query)[0]
        for spec in re.findall(unit + r"\s*#?((?:\d+|[\s,&+#-]|and\b|to\b|" + unit + r")+)", before):
            wanted[0][1].extend(expand(spec))
    return belts[0], version, wanted


def choose(belt, version, wanted):
    options = workbooks()[belt]
    if version:
        if version not in options:
            raise LookupFailed(f"No {belt.title()} Belt v{version} workbook. Versions: "
                               + ", ".join(f"v{v}" for v in options if v))
        return version, parse_workbook(options[version])
    parsed = {v: parse_workbook(p) for v, p in options.items()}
    fits = {v: b for v, b in parsed.items() if all(s in b["sprints"] for s, _ in wanted)} or parsed
    if len(fits) == 1:
        return next(iter(fits.items()))
    lines = [f"{belt.title()} Belt has {len(fits)} workbooks with that sprint. Ask which one, then add it to the request:"]
    for v, book in fits.items():
        titles = [f"Sprint {s} ({book['sprints'][s]['name']})" + "".join(
            f"; {x['label'].partition('· ')[2]}: {x['title']}" for x in book["lessons"]
            if x["sprint"] == s and any(x["first"] <= n <= x["last"] for n in numbers))
            for s, numbers in wanted if s in book["sprints"]]
        lines.append(f"- v{v}: " + (" / ".join(titles) or f"{len(book['sprints'])} sprints"))
    raise LookupFailed("\n".join(lines), code=3)


def contents(belt, version, book, sprint=None):
    lines = [f"{belt.title()} Belt" + (f" v{version}" if version else "")]
    for number, info in book["sprints"].items():
        if sprint in (None, number):
            lines.append(f"Sprint {number}: {info['name']}")
            lines += [f"  {x['label'].partition('· ')[2]}: {x['title']}" for x in book["lessons"] if x["sprint"] == number]
    return "\n".join(lines)


def lookup(request):
    belt, version, wanted = parse_request(request)
    if not wanted:
        raise LookupFailed("Which sprint and lesson? Example: green belt sprint 4 lessons 3 and 4.")
    version, book = choose(belt, version, wanted)
    result, notices = [], []
    for sprint, numbers in wanted:
        if sprint not in book["sprints"]:
            raise LookupFailed(f"{belt.title()} Belt has no Sprint {sprint} (it has {len(book['sprints'])}).")
        if not numbers:
            raise LookupFailed(f"Which lesson in Sprint {sprint}?\n" + contents(belt, version, book, sprint))
        for number in numbers:
            match = next((x for x in book["lessons"] if x["sprint"] == sprint and x["first"] <= number <= x["last"]), None)
            if match is None:
                raise LookupFailed(f"Lesson {number} is not in Sprint {sprint}.\n" + contents(belt, version, book, sprint))
            if match not in result:
                result.append(match)
                extra = [n for n in range(match["first"], match["last"] + 1) if n not in numbers]
                if extra:
                    notices.append(f"{match['label']} is one combined lesson in the workbook, so it also covers "
                                   + ", ".join(map(str, extra)) + ".")
    return {
        "belt": belt.title() + " Belt" + (f" v{version}" if version else ""),
        "sprints": {s: book["sprints"][s] for s, _ in wanted},
        "lessons": result,
        "notices": notices,
    }


def as_markdown(data):
    lines = [f"# {data['belt']}"]
    for number, info in data["sprints"].items():
        lines += [f"Sprint {number}: {info['name']}", info["build"]]
    lines += [f"NOTE: {n}" for n in data["notices"]]
    for lesson in data["lessons"]:
        lines += ["", f"## {lesson['label']}: {lesson['title']}", lesson["intro"], "", "Objectives:"]
        for i, item in enumerate(lesson["objectives"], 1):
            lab = " [LAB]" if item["lab"] else ""
            detail = f" ({item['detail']})" if item["detail"] else ""
            lines.append(f"{i}.{lab} {item['name']}{detail} [{item['type']}]")
            lines += [f"   - {c}" for c in item["checklist"]]
        if lesson["instructor_note"]:
            lines += ["", f"Instructor note (never show to students): {lesson['instructor_note']}"]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Look up belt lessons.")
    parser.add_argument("request", nargs="*")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--list", action="store_true", help="list sprints and lessons")
    args = parser.parse_args()
    request = " ".join(args.request)
    try:
        if args.list or not request:
            belt, version, wanted = parse_request(request) if request else (None, "", [])
            for name, versions in workbooks().items():
                for v, path in versions.items():
                    if belt in (None, name) and version in ("", v):
                        print(contents(name, v, parse_workbook(path), wanted[0][0] if wanted else None) + "\n")
            return 0
        data = lookup(request)
    except LookupFailed as error:
        print(error)
        return error.code
    print(json.dumps(data, ensure_ascii=False, indent=1) if args.json else as_markdown(data))
    return 0


if __name__ == "__main__":
    sys.exit(main())
