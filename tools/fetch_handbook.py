"""Downloads the technique notes from the Tech Interview Handbook (MIT licensed, https://github.com/yangshun/tech-interview-handbook) into
00_theory/handbook/<topic>.md, which the dashboard shows on the practice page of the matching DSA file (the mapping is HANDBOOK in dashboard/config.py).

    python tools/fetch_handbook.py        # re-run any time to refresh; only the "Techniques" sections are kept (graph: "Graph search algorithms")

Stdlib only. It reads the handbook's markdown source straight from GitHub, so there is no HTML scraping to break when the site's layout changes.
"""
import datetime
import html
import re
import urllib.request
from pathlib import Path

RAW = "https://raw.githubusercontent.com/yangshun/tech-interview-handbook/main/"
SITE = "https://www.techinterviewhandbook.org/algorithms/"
OUT = Path(__file__).resolve().parent.parent / "00_theory" / "handbook"
TOPICS = {            # file name on the site -> (title, heading of the section to keep)
    "array": ("Array", "Techniques"), "string": ("String", "Techniques"), "interval": ("Interval", "Techniques"),
    "linked-list": ("Linked list", "Techniques"), "sorting-searching": ("Sorting and searching", "Techniques"),
    "recursion": ("Recursion", "Techniques"), "tree": ("Tree", "Techniques"), "trie": ("Trie", "Techniques"), "heap": ("Heap", "Techniques"),
    "graph": ("Graph", "Graph search algorithms"), "dynamic-programming": ("Dynamic programming", "Techniques"),
    "binary": ("Binary and bit manipulation", "Techniques"), "matrix": ("Matrix", "Techniques"),
}


def write(path, text):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def get(path):
    with urllib.request.urlopen(RAW + path, timeout=20) as r:
        return r.read().decode("utf-8")


def section(md, heading):
    m = re.search(rf"^## {re.escape(heading)}\s*\n(.*?)(?=^## |\Z)", md, re.S | re.M)
    return m.group(1).strip() if m else None


def clean(text):
    """Docusaurus markdown -> plain GFM: <code> and <sup> tags become markdown, relative page links become absolute."""
    code = lambda m: "`" + html.unescape(m.group(1)).replace("|", "\\|") + "`"
    text = re.sub(r"<code>(.*?)</code>", code, text)
    text = re.sub(r"<sup>(\d+)</sup>", r"^\1", text)
    text = re.sub(r"<sup>(.*?)</sup>", r"\1", text)
    return re.sub(r"\]\(\./([\w-]+)\.md(#[\w-]+)?\)", lambda m: f"]({SITE}{m.group(1)}/{m.group(2) or ''})", text)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    write(OUT / "LICENSE.txt", get("LICENSE"))
    today = datetime.date.today().isoformat()
    for topic, (title, heading) in TOPICS.items():
        body = section(get(f"apps/website/contents/algorithms/{topic}.md"), heading)
        if not body:
            print(f"{topic}: no '{heading}' section, skipped")
            continue
        note = (f"> From the [Tech Interview Handbook]({SITE}{topic}/) by Yangshun Tay and contributors (MIT License, see LICENSE.txt). "
                f"Imported {today} by tools/fetch_handbook.py. The full page also has corner cases and practice questions.")
        write(OUT / f"{topic}.md", f"# {title}: {heading.lower()}\n\n{note}\n\n{clean(body)}\n")
        print(f"{topic}: {len(body)} chars")


if __name__ == "__main__":
    main()
