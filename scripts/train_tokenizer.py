import argparse
from pathlib import Path
from typing import List

import sentencepiece as spm


def load_user_symbols(path: Path) -> List[str]:
    if not path or not path.exists():
        return []
    symbols = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        symbols.append(line)
    return symbols


def main(argv: List[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Train a SentencePiece tokenizer.")
    parser.add_argument("--input", default="corpus.txt", help="Corpus file.")
    parser.add_argument("--model-prefix", default="artifacts/yn", help="Output prefix.")
    parser.add_argument("--vocab-size", type=int, default=50000, help="Vocabulary size.")
    parser.add_argument("--model-type", default="bpe", help="Model type: bpe, unigram, word, char.")
    parser.add_argument("--character-coverage", type=float, default=1.0, help="Character coverage.")
    parser.add_argument("--user-symbols", default="", help="Optional file of user-defined symbols.")
    args = parser.parse_args(argv)

    model_prefix = Path(args.model_prefix)
    model_prefix.parent.mkdir(parents=True, exist_ok=True)

    user_symbols = load_user_symbols(Path(args.user_symbols)) if args.user_symbols else []

    spm.SentencePieceTrainer.Train(
        input=args.input,
        model_prefix=str(model_prefix),
        vocab_size=args.vocab_size,
        model_type=args.model_type,
        character_coverage=args.character_coverage,
        byte_fallback=True,
        user_defined_symbols=user_symbols,
        train_extremely_large_corpus=True,
    )

    print(f"Saved model: {model_prefix}.model")
    print(f"Saved vocab: {model_prefix}.vocab")


if __name__ == "__main__":
    main()
