from parser import get_reduced_form

from maths import (
    get_degree,
    get_discriminant,
    sqrt,
    is_rational_sqrt,
    get_real_roots
)

from print import (
    print_reduced_form,
    print_canonical_form,
    print_factorized_form,
    print_steps,
    format_number,
    format_solution_fraction
)


def solve(val: str, bonus: bool = False):
    """Solve the polynomial equation."""
    reduced_form = get_reduced_form(val)
    degree = get_degree(reduced_form)
    print_reduced_form(reduced_form)
    if any(reduced_form.values()):
        print(f"Polynomial degree: {degree}")
    if degree == 0:
        solve_degree_0(reduced_form)
    elif degree == 1:
        solve_degree_1(reduced_form, bonus)
    elif degree == 2:
        solve_degree_2(reduced_form, bonus)
    else:
        print("The polynomial degree is strictly greater "
              "than 2, I can't solve.")


def solve_degree_0(reduced_form: dict):
    """Solve a degree 0 polynomial equation."""
    constant = reduced_form.get(0, 0)
    if constant == 0:
        print("Any real number is a solution.")
    else:
        print("No solution.")


def solve_degree_1(reduced_form: dict, bonus: bool = False):
    """Solve a degree 1 polynomial equation."""
    a = reduced_form.get(1, 0)
    b = reduced_form.get(0, 0)
    solution = -b / a
    print("The solution is:")
    print(format_number(solution))
    if bonus:
        steps = [
            f"{format_number(a)} * X + ({format_number(b)}) = 0",
            f"{format_number(a)} * X = {format_number(-b)}",
            f"X = {format_number(-b)} / {format_number(a)}",
            f"X = {format_number(solution)}"
        ]
        print_steps(steps)
        print("Fractional solution:")
        print(format_solution_fraction(-b, a))


def solve_degree_2(reduced_form: dict, bonus: bool = False):
    """Solve a degree 2 polynomial equation."""
    a = reduced_form.get(2, 0)
    b = reduced_form.get(1, 0)
    c = reduced_form.get(0, 0)
    discriminant = get_discriminant(a, b, c)
    steps = [
        f"a = {format_number(a)}, "
        f"b = {format_number(b)}, "
        f"c = {format_number(c)}",
        "Delta = b^2 - 4 * a * c",
        f"Delta = ({format_number(b)})^2 - "
        f"4 * ({format_number(a)}) * ({format_number(c)})",
        f"Delta = {format_number(discriminant)}"
    ]
    if discriminant > 0:
        solution1, solution2 = get_real_roots(
            a, b, c, discriminant
        )
        print("Discriminant is strictly positive, "
              "the two solutions are:")
        print(format_number(solution1))
        print(format_number(solution2))
        steps.extend([
            "X1 = (-b + sqrt(Delta)) / (2 * a)",
            "X2 = (-b - sqrt(Delta)) / (2 * a)",
            f"X1 = {format_number(solution1)}",
            f"X2 = {format_number(solution2)}"
        ])
    elif discriminant == 0:
        solution = -b / (2 * a)
        print("Discriminant is zero, the solution is:")
        print(format_number(solution))
        steps.extend([
            "X = -b / (2 * a)",
            f"X = {format_number(-b)} / {format_number(2 * a)}",
            f"X = {format_number(solution)}"
        ])
    else:
        real_part = -b / (2 * a)
        imaginary_part = sqrt(-discriminant) / abs(2 * a)
        real = format_number(real_part)
        imaginary = format_number(imaginary_part)
        print("Discriminant is strictly negative, "
              "the two complex solutions are:")
        print(f"{real} + {imaginary}i")
        print(f"{real} - {imaginary}i")
        steps.extend([
            "X1 = (-b + i * sqrt(-Delta)) / (2 * a)",
            "X2 = (-b - i * sqrt(-Delta)) / (2 * a)",
            f"Real part = {real}",
            f"Imaginary magnitude = {imaginary}"
        ])
    if bonus:
        print_steps(steps)
        print_canonical_form(a, b, c)
        print_factorized_form(a, b, c)
        print_quadratic_fractions(a, b, discriminant)


def print_quadratic_fractions(a: float, b: float,
                              discriminant: float):
    """Print rational quadratic solutions as fractions."""
    if discriminant == 0:
        print("Fractional solution:")
        print(format_solution_fraction(-b, 2 * a))
    elif discriminant > 0:
        if is_rational_sqrt(discriminant):
            root = sqrt(discriminant)
            print("Fractional solutions:")
            print(format_solution_fraction(-b + root, 2 * a))
            print(format_solution_fraction(-b - root, 2 * a))
    else:
        if is_rational_sqrt(-discriminant):
            real = format_solution_fraction(-b, 2 * a)

            imaginary = format_solution_fraction(
                sqrt(-discriminant), abs(2 * a)
            )
            print("Fractional complex solutions:")
            print(f"{real} + ({imaginary})i")
            print(f"{real} - ({imaginary})i")
