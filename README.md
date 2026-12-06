# Quantum One-Liner Sprint

Entry for the [Quantum One-Liner Sprint](https://make.fun/c/u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
competition on make.fun.

## What it does

`main.py` writes exactly one funny line — spoken by a quantum computer —
to `/output/entry.txt`:

> My therapist says I need to commit to one state, but every time I try, someone opens the box and ruins it.

The line is fixed and hand-written: no randomness, no clock, no network,
so every run produces byte-identical output (106 characters, well under
the 280-character limit).

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
