import argparse
import json
from pathlib import Path
from typing import Iterable, Iterator, List


def iter_jsonl_files(folders: Iterable[Path]) -> Iterator[Path]:
    for folder in folders:
        if not folder.exists():
            continue
        for path in folder.glob("*.jsonl"):
            yield path


def normalize_text(text: str) -> str:
    text = text.replace("\r", "\n").strip()
    text = " ".join(line.strip() for line in text.splitlines() if line.strip())
    return text


def iter_records(path: Path) -> Iterator[dict]:
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        try:
            yield json.loads(line)
        except Exception:
            continue


def collect_text(item: dict) -> List[str]:
    fields = []
    if "description" in item:
        fields.append(item.get("description", ""))
    if "instruction" in item:
        fields.append(item.get("instruction", ""))
    if "input" in item:
        fields.append(item.get("input", ""))
    if "output" in item:
        fields.append(item.get("output", ""))
    return [f for f in fields if isinstance(f, str) and f.strip()]


def main(argv: List[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Build a tokenizer corpus from JSONL datasets.")
    parser.add_argument(
        "--folders",
        nargs="+",
        required=True,
        help="Folders containing JSONL datasets.",
    )
    parser.add_argument(
        "--output",
        default="corpus.txt",
        help="Output corpus text file.",
    )
    parser.add_argument(
        "--max-lines",
        type=int,
        default=0,
        help="Optional limit for number of lines written.",
    )
    args = parser.parse_args(argv)

    folders = [Path(p) for p in args.folders]
    out_path = Path(args.output)

    total = 0
    with out_path.open("w", encoding="utf-8") as out:
        for path in iter_jsonl_files(folders):
            for item in iter_records(path):
                for text in collect_text(item):
                    normalized = normalize_text(text)
                    if not normalized:
                        continue
                    out.write(normalized + "\n")
                    total += 1
                    if args.max_lines and total >= args.max_lines:
                        break
                if args.max_lines and total >= args.max_lines:
                    break
            if args.max_lines and total >= args.max_lines:
                break

    print(f"Wrote {total} lines to {out_path}")


if __name__ == "__main__":
    main()
