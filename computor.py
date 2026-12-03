#!/usr/bin/env python3

import sys

from solve import solve


def print_help():
    """Print available options."""
    print("Usage: python3 computor.py [options] [equation]")
    print()
    print("Options:")
    print("  --bonus  Enable all bonuses")
    print("  --canon  Display canonical form")
    print("  --facto  Display factorized form")
    print("  --step   Display resolution steps")
    print("  --frac   Display irreducible fractions")
    print("  --help   Display this help")


def main():
    """Read and solve a polynomial equation."""
    try:
        args = sys.argv[1:]
        flags = set()
        equations = []

        available_flags = {
            "--bonus",
            "--canon",
            "--facto",
            "--step",
            "--frac",
            "--help"
        }

        for arg in args:
            if arg.startswith("--"):
                if arg not in available_flags:
                    raise ValueError(f"Unknown option: {arg}")
                flags.add(arg)
            else:
                equations.append(arg)

        if "--help" in flags:
            print_help()
            return

        if "--bonus" in flags:
            flags.update({
                "--canon",
                "--facto",
                "--step",
                "--frac"
            })

        if len(equations) == 0:
            text = input("What is the equation to solve?\n")
        elif len(equations) == 1:
            text = equations[0]
        else:
            raise ValueError("Too many arguments")

        solve(text, flags)

    except (ValueError, TypeError, ArithmeticError) as e:
        print(f"Error: {e}")
        sys.exit(1)

    except (KeyboardInterrupt, EOFError):
        print("\nProgram interrupted.")
        sys.exit(1)


if __name__ == "__main__":
    main()
