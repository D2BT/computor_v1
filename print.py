from maths import (
    simplify_fraction,
    get_discriminant,
    get_real_roots,
    decimal_to_fraction
)


def format_number(value: float) -> str:
    """Format a number for display."""
    if value == 0:
        return "0"
    return f"{value:.15g}"


def print_reduced_form(reduced_form: dict):
    """Print the reduced form of the polynomial equation."""
    terms = []
    for degree in sorted(reduced_form.keys()):
        coefficient = reduced_form[degree]
        if coefficient == 0:
            continue
        term = f"{format_number(abs(coefficient))} * X^{degree}"
        if not terms:
            if coefficient < 0:
                term = "-" + term
        elif coefficient < 0:
            term = " - " + term
        else:
            term = " + " + term
        terms.append(term)
    reduced_str = "".join(terms) if terms else "0 * X^0"
    print(f"Reduced form: {reduced_str} = 0")


def format_fraction(numerator: int, denominator: int) -> str:
    """Return a fraction in its irreducible form."""
    numerator, denominator = simplify_fraction(
        numerator, denominator
    )
    if denominator == 1:
        return str(numerator)
    return f"{numerator}/{denominator}"


def print_fraction(numerator: int, denominator: int):
    """Print a fraction in its irreducible form."""
    print(format_fraction(numerator, denominator))


def format_solution_fraction(numerator: float,
                             denominator: float) -> str:
    """Convert a solution into an irreducible fraction."""
    num, num_den = decimal_to_fraction(numerator)
    den, den_den = decimal_to_fraction(denominator)
    return format_fraction(num * den_den, den * num_den)


def print_canonical_form(a: float, b: float, c: float):
    """Print the canonical form of a quadratic equation."""
    if a == 0:
        return
    alpha = -b / (2 * a)
    beta = -get_discriminant(a, b, c) / (4 * a)
    sign_alpha = "-" if alpha >= 0 else "+"
    sign_beta = "+" if beta >= 0 else "-"
    print(
        f"Canonical form: {format_number(a)} * "
        f"(X {sign_alpha} {format_number(abs(alpha))})^2 "
        f"{sign_beta} {format_number(abs(beta))} = 0"
    )


def print_factorized_form(a: float, b: float, c: float):
    """Print the factorized form over real numbers."""
    if a == 0:
        return
    discriminant = get_discriminant(a, b, c)
    if discriminant < 0:
        print("No factorized form over real numbers.")
        return
    if discriminant == 0:
        root = -b / (2 * a)
        sign = "-" if root >= 0 else "+"
        print(
            f"Factorized form: {format_number(a)} * "
            f"(X {sign} {format_number(abs(root))})^2 = 0"
        )
    else:
        x1, x2 = get_real_roots(a, b, c, discriminant)
        sign1 = "-" if x1 >= 0 else "+"
        sign2 = "-" if x2 >= 0 else "+"
        print(
            f"Factorized form: {format_number(a)} * "
            f"(X {sign1} {format_number(abs(x1))}) * "
            f"(X {sign2} {format_number(abs(x2))}) = 0"
        )


def print_steps(steps: list):
    """Print the intermediate resolution steps."""
    print("Resolution steps:")
    for index, step in enumerate(steps, start=1):
        print(f"  {index}. {step}")
