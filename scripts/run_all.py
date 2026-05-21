import argparse
from pathlib import Path

from build_corpus import main as build_corpus_main
from train_tokenizer import main as train_tokenizer_main


def main() -> None:
    parser = argparse.ArgumentParser(description="Build corpus and train tokenizer with defaults.")
    parser.add_argument(
        "--books",
        default=r"C:\Users\hamza\Desktop\data\datasets\books",
        help="Books dataset folder.",
    )
    parser.add_argument(
        "--study-texts",
        default=r"C:\Users\hamza\Desktop\data\datasets\study_texts",
        help="Study texts dataset folder.",
    )
    parser.add_argument(
        "--practice-kits",
        default=r"C:\Users\hamza\Desktop\data\datasets\practice_kits",
        help="Practice kits dataset folder.",
    )
    parser.add_argument(
        "--corpus",
        default="corpus.txt",
        help="Corpus output file.",
    )
    parser.add_argument(
        "--model-prefix",
        default=r"artifacts\yn_50k",
        help="Tokenizer model output prefix.",
    )
    parser.add_argument(
        "--vocab-size",
        type=int,
        default=50000,
        help="Vocabulary size.",
    )
    parser.add_argument(
        "--model-type",
        default="bpe",
        help="Tokenizer model type.",
    )
    parser.add_argument(
        "--character-coverage",
        type=float,
        default=1.0,
        help="Character coverage.",
    )
    args = parser.parse_args()

    # Run build_corpus
    build_corpus_main(
        [
            "--folders",
            args.books,
            args.study_texts,
            args.practice_kits,
            "--output",
            args.corpus,
        ]
    )

    # Run train_tokenizer
    train_tokenizer_main(
        [
            "--input",
            args.corpus,
            "--model-prefix",
            args.model_prefix,
            "--vocab-size",
            str(args.vocab_size),
            "--model-type",
            args.model_type,
            "--character-coverage",
            str(args.character_coverage),
        ]
    )


if __name__ == "__main__":
    main()
