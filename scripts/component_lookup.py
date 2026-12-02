"""Look up one publisher's component evidence in the installed skill."""
import argparse
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "references" / "system-components"
SYSTEMS = Path(os.environ.get("UI_SYSTEM_GUIDE_SOURCES", ROOT / "assets" / "systems"))


def load_rows(path):
    with path.open(encoding="utf-8") as stream:
        for line in stream:
            yield json.loads(line)


def excerpt(directory, reference, before, after):
    filename, _, line = reference.rpartition(":")
    path = (directory / filename).resolve()
    if not path.is_relative_to(directory.resolve()):
        raise ValueError("Source outside the selected system")
    if not path.is_file():
        return f"Source location: {reference}. Consult the matching publisher release or configure UI_SYSTEM_GUIDE_SOURCES."
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    position = max(int(line) - 1, 0)
    start = max(position - before, 0)
    return "\n".join(f"{i+1}: {lines[i][:1800]}" for i in range(start, min(position + after, len(lines))))


def recipe(row, source_dir):
    print(f"{row['name']} | {row['entry']} | {row['version']}")
    if row.get("kind"):
        print("تصنيف السجل:", row["kind"])
    if "export" in row:
        print("التصدير:", row["export"])
    if row.get("selector"):
        print("محدّد القالب:", row["selector"])
    if row.get("signature"):
        print("توقيع الدالة:", row["signature"])
    for key, label in (("parts", "أعضاء التكوين"), ("slots", "فتحات المحتوى"), ("events", "الأحداث")):
        if row.get(key):
            print(label, " | ".join(row[key]))
    groups = ((False, "مصرّح بها دون علامة اختيارية"), (True, "اختيارية في التعريف"), (None, "حقول موثقة؛ تحقق من شرطها في المصدر"))
    for flag, label in groups:
        names = [p["name"] for p in row["props"] if p.get("optional") is flag]
        if names:
            print(label, ", ".join(names))
    print("تعريف الناشر:", source_dir / row["source"].rsplit(":", 1)[0], "سطر", row["source"].rsplit(":", 1)[-1])
    if row.get("contract"):
        print("عقد الخصائص:", row["contract"])
    if row.get("implementation"):
        print("تنفيذ الحزمة:", row["implementation"])
    examples = row.get("examples", [])
    if examples:
        sample = examples[0]
        print("تركيب من ملفات الناشر:", source_dir / sample["file"])
        print(excerpt(source_dir, f"{sample['file']}:{sample['line']}", 4, 19))
    else:
        print("لم يُربط مثال مباشر بهذا المدخل. افحص التعريف التالي والتكوينات المجاورة في الحزمة.")
        print(excerpt(source_dir, row["source"], 2, 12))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--system", choices=sorted(d.name for d in INDEX.iterdir() if d.is_dir()))
    parser.add_argument("--component", help="Public name, element tag, or part of an import path")
    parser.add_argument("--entry", help="Exact package or import path, for ambiguous names")
    parser.add_argument("--detail", action="store_true", help="Print properties, parts and source locations")
    parser.add_argument("--source", action="store_true", help="Read the local declaration")
    parser.add_argument("--recipe", action="store_true", help="Show the assembly evidence and the publisher's usage in context")
    parser.add_argument("--example", type=int, choices=(1, 2, 3), help="Read a matched publisher example")
    parser.add_argument("--exports", action="store_true", help="Search the broader TypeScript export inventory")
    args = parser.parse_args()
    if not args.system:
        for group in json.loads((INDEX / "coverage.json").read_text(encoding="utf-8")):
            print(group["system"], group["records"], "records")
        return
    directory = INDEX / args.system
    source_dir = SYSTEMS / args.system
    index = directory / ("exports.jsonl" if args.exports else "records.jsonl")
    if not index.exists():
        parser.exit(1, "Use the component records for this framework's native declarations.\n")
    rows = list(load_rows(index))
    if args.entry:
        rows = [r for r in rows if r["entry"] == args.entry]
    if args.component:
        query = args.component.casefold()
        exact = [r for r in rows if query == r["name"].casefold()]
        rows = exact or [r for r in rows if query in (r["name"]+" "+r["entry"]+" "+r.get("selector","")).casefold()]
    if not rows:
        parser.exit(1, "No match. Inspect the system guide for the package entry and native names.\n")
    if args.recipe and args.exports:
        parser.error("--recipe applies to component records")
    detailed = args.detail or args.source or args.example or args.recipe
    if detailed and not args.component:
        parser.error("Supply --component for a detail lookup")
    if detailed and len(rows) > 15:
        parser.exit(2, "Several exports match. List them first, then use --entry and an exact component name.\n")
    for r in rows:
        if not detailed:
            print(r["entry"], r["name"], r.get("source",r.get("at","")), sep=" | ")
            continue
        if args.recipe:
            recipe(r, source_dir)
        else:
            print(json.dumps(r, ensure_ascii=False, indent=2))
        if args.source and (ref := r.get("source") or r.get("at")):
            print(excerpt(source_dir, ref, 3, 26))
        if args.example:
            examples = r.get("examples", [])
            if len(examples) < args.example:
                print("No matched example at this index. Inspect the declaration and publisher's corpus.")
                continue
            example = examples[args.example-1]
            ref = f"{example['file']}:{example['line']}"
            print("Publisher example:", source_dir / example["file"])
            print(excerpt(source_dir, ref, 7, 32))


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
