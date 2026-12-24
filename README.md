# One Sentence: The Text Message You Wish You Had Sent

> I still set out your chipped blue mug every morning, then put it back before the kettle boils.

That is the whole entry: the text message I wish I had sent, and never did.
No explanation, no second sentence — just the small morning routine that
kept happening after the person it belonged to was gone.

## What the program does

`main.py` is a small Python 3 program (standard library only) that:

1. Holds the one sentence above.
2. Validates it before writing: non-empty, at most 240 characters, no
   newlines, and exactly one sentence ending in a single terminal period.
3. Creates the output directory if needed and writes the sentence as UTF-8
   to `/output/entry.txt`.
4. Reads the file back and verifies it matches, then prints the line and
   its character count.

For local testing, set the `ENTRY_OUTPUT_PATH` environment variable to
write somewhere else instead of `/output/entry.txt`:

```sh
ENTRY_OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

## How to run

```sh
python3 main.py
```

## About

Built for the make.fun bounty "One Sentence: The Text Message You Wish
You Had Sent".

## License

MIT — see [LICENSE](LICENSE).
