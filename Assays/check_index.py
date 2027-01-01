"""Check the repository's relative Markdown links and assay coverage offline."""
from collections import Counter
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
ASSAYS = ROOT / "Assays"
INDEX = ASSAYS / "README.md"
GAUSS = ASSAYS / "Gauss.md"


def headings(text):
    # Anchors linked here use unique plain headings.
    for heading in re.findall(r"^#{1,6} (.+)$", text, re.MULTILINE):
        yield re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-")


def main():
    docs = {p.resolve(): p.read_text(encoding="utf-8") for p in
            [ROOT / "README.md", ROOT / "BACKLOG.md", *ASSAYS.rglob("*.md")]
            if "results" not in p.relative_to(ROOT).parts}
    links = {p: set() for p in docs}
    errors = []
    for path, text in docs.items():
        for href in re.findall(r"\[[^\]\n]*\]\(([^)\n]+)\)", text):
            if href.startswith(("http://", "https://")):
                continue
            relative, _, fragment = href.partition("#")
            target = (path.parent / relative).resolve() if relative else path
            if target.is_dir():
                target /= "README.md"
            if not target.is_relative_to(ROOT) or not target.is_file():
                errors.append(f"{path.name} has a missing or out-of-tree target {href}")
            elif fragment and fragment not in set(headings(docs.get(target, ""))):
                errors.append(f"{path.name} has an unresolved section {href}")
            links[path].add(target)

    reached, pending = set(), [INDEX]
    while pending:
        path = pending.pop()
        if path not in reached:
            reached.add(path)
            pending.extend(links.get(path, ()))
    expected = set(docs) | set(ASSAYS.rglob("*.lean")) | set(ASSAYS.rglob("*.py"))
    for missing in sorted(expected - reached):
        errors.append(f"No link from the assay index to {missing.relative_to(ROOT)}")

    ids = re.findall(r"^### G(\d+)$", docs[GAUSS], re.MULTILINE)
    if ids[:65] != [f"{i:02d}" for i in range(1, 66)] or len(set(ids)) != len(ids):
        errors.append("Check the historical sequence G01 through G65")
    statuses = Counter(re.findall(r"^(Tested|Partial|Open) · ", docs[GAUSS], re.MULTILINE)[:65])
    if statuses != Counter(Tested=37, Partial=17, Open=11):
        errors.append(f"Check the historical status counts {statuses}")
    if "## Outward fold" not in docs[GAUSS]:
        errors.append("Missing the separate outward fold question")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Checked {len(docs)} documents, {len(ids)} Gauss entries and the outward fold.")
    print("Every document, Lean source and Python script is reachable.")


if __name__ == "__main__":
    main()
