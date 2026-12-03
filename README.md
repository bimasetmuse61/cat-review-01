# cat-review-01 — One-Star Review, Written by the Cat

An entry for the make.fun bounty [One-Star Review, Written by the Cat](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91): a deterministic Python program (standard library only, no network) that writes the funniest one-star review a house cat would leave for its owner's work-from-home setup to `/output/entry.txt`.

Entry text:

> One star. The chair is warm, the keyboard is mine, yet I am the one who gets moved. Outrageous service.

Run locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Two runs write byte-identical output (deterministic).
