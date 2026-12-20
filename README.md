# Even-Square Sum — First to Pass

[![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/shincanx/even-square-sum-first-to-pass-e1/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/shincanx/even-square-sum-first-to-pass-e1/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Entry for the [make.fun](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
bounty "First-to-Pass Even-Square Sum".

`main.py` (Python 3.13, standard library only) reads the single test file
`/input/<id>.in` — or `$MAKEFUN_INPUT_DIR/<id>.in` when that variable is set —
containing one line of space-separated decimal integers (1 to 500,000 of
them, each up to 1,000 digits, possibly negative). It writes the sum of the
squares of the even integers only (odd integers are ignored) as one decimal
integer plus a line feed to `/output/<id>.out` (or
`$MAKEFUN_OUTPUT_DIR/<id>.out`).

Parity is decided from each token's last digit byte before any `int()`
conversion, so huge odd integers are skipped without paying to parse them;
even integers are parsed with Python's arbitrary-precision `int` and squared
exactly.

## Run

```sh
mkdir -p /tmp/in /tmp/out
printf '1 2 3 4\n' > /tmp/in/t.in
MAKEFUN_INPUT_DIR=/tmp/in MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/t.out   # 20
```

## License

MIT — see [LICENSE](LICENSE).
