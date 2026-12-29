"""Run with python route_cli.py --help."""
import argparse
import csv
from dataclasses import asdict
import sys
from sweep import compare


def main():
    parser = argparse.ArgumentParser(description="Compare PCB routing widths by layer and copper thickness.")
    parser.add_argument("--amps", type=float, default=2)
    parser.add_argument("--rise-c", type=float, default=10)
    parser.add_argument("--length-mm", type=float, default=50)
    parser.add_argument("--limit-mv", type=float, default=25)
    parser.add_argument("--pitch-mm", type=float, default=.05)
    parser.add_argument("--copper-um", type=float, nargs="+", default=[17, 35, 70])
    args = parser.parse_args()
    try:
        rows = [asdict(r) for r in compare(args.amps, args.rise_c, args.length_mm,
                                           args.limit_mv, args.pitch_mm, args.copper_um)]
    except (ValueError, ArithmeticError) as exc:
        parser.error(str(exc))
    writer = csv.DictWriter(sys.stdout, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)


if __name__ == "__main__":
    main()
