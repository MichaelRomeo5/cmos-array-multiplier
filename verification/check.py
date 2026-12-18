"""Check unsigned 8-bit multiplication vectors or a serial word read MSB first."""
import argparse
import csv
from pathlib import Path


def check(x, y, word):
    if not (0 <= x <= 255 and 0 <= y <= 255):
        raise ValueError("Operands must be unsigned bytes (0–255).")
    if len(word) != 16 or set(word) - set("01"):
        raise ValueError("Supply exactly 16 binary digits, MSB first.")
    expected = f"{x * y:016b}"
    wrong = [str(15 - i) for i, (a, b) in enumerate(zip(expected, word)) if a != b]
    print(f"{x} × {y} = {x*y} | expected {expected} | supplied {word}")
    if wrong:
        print("FAIL — differing bit positions (LSB is 0):", ", ".join(wrong))
    return not wrong


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sample", nargs="*", help="X Y WORD, or omit for the CSV checks")
    args = parser.parse_args()
    try:
        if args.sample:
            if len(args.sample) != 3:
                parser.error("Provide X Y WORD together.")
            x, y, word = args.sample
            ok = check(int(x), int(y), word)
            if ok:
                print("PASS")
            return int(not ok)
        cases = set()
        with Path(__file__).with_name("vectors.csv").open(newline="") as file:
            for row in csv.DictReader(file):
                x, y = int(row["x"]), int(row["y"])
                if not check(x, y, row["expected_msb_first"]):
                    return 1
                if int(row["expected_decimal"]) != x * y:
                    raise ValueError(f"Incorrect decimal reference for {x} × {y}.")
                cases.add((x, y))
        if len(cases) != 8:
            raise ValueError("Expected eight distinct operand pairs.")
        print("PASS — all 8 arithmetic references agree. No circuit simulation was run.")
        return 0
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    raise SystemExit(main())
