 # YN Tokenizer

Tokenizer training utilities for YN domain data. This repo is data-free; it reads datasets from external folders and writes artifacts locally.

## Setup

This project uses `uv`.

```bash
uv sync
```

## One Command (Recommended)

```bash
uv run python scripts/run_all.py
```

This uses the default dataset folders and trains a 50k BPE tokenizer.

## Optional: User Symbols

If you want glossary/dictionary terms to be treated as single tokens, generate a user symbols list from a glossary/dictionary JSON/JSONL file.

```bash
uv run python scripts/build_user_symbols.py --input "PATH\TO\glossary.json" --output user_symbols.txt --replace-space
```

Note: replacing spaces with underscores helps SentencePiece match multi-word terms.

## Manual Steps (if you want control)

Build corpus:
```bash
uv run python scripts/build_corpus.py --folders ^
  "C:\Users\hamza\Desktop\data\datasets\books" ^
  "C:\Users\hamza\Desktop\data\datasets\study_texts" ^
  "C:\Users\hamza\Desktop\data\datasets\practice_kits" ^
  --output corpus.txt
```

Train tokenizer:
```bash
uv run python scripts/train_tokenizer.py ^
  --input corpus.txt ^
  --model-prefix artifacts\yn_50k ^
  --vocab-size 50000 ^
  --model-type bpe ^
  --character-coverage 1.0 ^
  --user-symbols user_symbols.txt
```

Artifacts are written to `artifacts/`.

## Notes

- Tokenizer training is CPU-bound (GPU is not used).
- Keep tables in the corpus; they are preserved as-is.
