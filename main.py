"""Sum of squares of the even integers in the single input file.

The grader places one test at /input/<id>.in (MAKEFUN_INPUT_DIR may point
there) and reads the answer from /output/<id>.out (MAKEFUN_OUTPUT_DIR).
Input is one line of space-separated decimal integers, each up to 1,000
digits; odd integers are ignored. Parity is decided from the last digit
byte before any int() conversion, so huge odd tokens cost nothing.
"""

import os


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    if name is None:
        raise FileNotFoundError("no .in file in input directory")

    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()

    # ASCII '0' is 48 (even), so a token is even exactly when its last
    # byte is even; odd tokens never reach int(), however many digits
    # they carry. Local bindings keep the 500k-token loop tight.
    total = 0
    parse = int
    for tok in data.split():
        if not tok[-1] & 1:
            value = parse(tok)
            total += value * value

    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write(str(total) + "\n")


if __name__ == "__main__":
    main()
