import argparse
import json
from pathlib import Path
from typing import Iterable, Set


def load_json(path: Path):
    text = path.read_text(encoding="utf-8")
    if text.lstrip().startswith("["):
        return json.loads(text)
    items = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        items.append(json.loads(line))
    return items


def main() -> None:
    parser = argparse.ArgumentParser(description="Build user-defined symbols list from glossary/dictionary JSON.")
    parser.add_argument("--input", required=True, help="Input JSON/JSONL file with 'word' fields.")
    parser.add_argument("--output", default="user_symbols.txt", help="Output symbols file.")
    parser.add_argument("--replace-space", action="store_true", help="Replace spaces with underscores.")
    parser.add_argument("--min-len", type=int, default=3, help="Minimum token length.")
    parser.add_argument("--max-count", type=int, default=0, help="Optional cap on number of tokens.")
    args = parser.parse_args()

    data = load_json(Path(args.input))
    symbols: Set[str] = set()
    for item in data:
        if not isinstance(item, dict):
            continue
        word = item.get("word") or item.get("term")
        if not isinstance(word, str):
            continue
        word = word.strip()
        if args.replace_space:
            word = word.replace(" ", "_")
        if len(word) < args.min_len:
            continue
        symbols.add(word)
        if args.max_count and len(symbols) >= args.max_count:
            break

    out_path = Path(args.output)
    out_path.write_text("\n".join(sorted(symbols)) + "\n", encoding="utf-8")
    print(f"Wrote {len(symbols)} symbols to {out_path}")


if __name__ == "__main__":
    main()
