#!/usr/bin/env python3

import sys

from solve import solve


def main():
    """Read and solve a polynomial equation."""
    try:
        args = sys.argv[1:]
        bonus = False
        if args.count("--bonus") > 1:
            raise ValueError("Duplicate --bonus option")
        if "--bonus" in args:
            bonus = True
            args.remove("--bonus")
        if len(args) == 0:
            text = input("What is the equation to solve?\n")
        elif len(args) == 1:
            text = args[0]
        else:
            raise ValueError("Too many arguments")
        solve(text, bonus)
    except (ValueError, TypeError, ArithmeticError) as e:
        print(f"Error: {e}")
        sys.exit(1)
    except (KeyboardInterrupt, EOFError):
        print("\nProgram interrupted.")
        sys.exit(1)


if __name__ == "__main__":
    main()
