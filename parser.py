def check_arg(val: str):
    """Check the argument for validity."""
    if not isinstance(val, str):
        raise TypeError("Argument must be a string")
    if not val.strip():
        raise ValueError("Argument cannot be empty")
    if val.count('=') != 1:
        raise ValueError("Equation must contain exactly one '=' sign")

    allowed = "0123456789X^*+-=. \t"
    if any(char not in allowed for char in val):
        raise ValueError("Equation contains invalid characters")

    left, right = val.split('=')
    if not left.strip() or not right.strip():
        raise ValueError("Both sides must contain a polynomial")


def remove_spaces(val: str) -> str:
    """Remove spaces while preserving the validity of numbers."""
    result = ""
    i = 0

    while i < len(val):
        if val[i] in ' \t':
            while i < len(val) and val[i] in ' \t':
                i += 1

            if result and i < len(val):
                if result[-1] in "0123456789." and val[i] in "0123456789.":
                    raise ValueError("Invalid whitespace inside a number")
        else:
            result += val[i]
            i += 1

    return result


def split_terms(side: str) -> list:
    """Split a polynomial into signed terms."""
    terms = []
    current = ""

    for char in side:
        if char in '+-':
            if current in ('+', '-'):
                raise ValueError("Consecutive operators")

            if current:
                terms.append(current)

            current = char
        else:
            current += char

    if not current or current in ('+', '-'):
        raise ValueError("Missing term")

    terms.append(current)

    return terms


def check_term(term: str):
    """Check the validity of a polynomial term."""
    if not term:
        raise ValueError("Term cannot be empty")
    if term.count('X') > 1:
        raise ValueError("Term cannot contain more than one 'X'")

    i = 0
    length = len(term)
    digits = 0
    dots = 0

    # Optional sign.
    if term[i] in '+-':
        i += 1

    # Coefficient.
    while i < length and (term[i].isdigit() or term[i] == '.'):
        if term[i] == '.':
            dots += 1
            if dots > 1:
                raise ValueError("Invalid decimal coefficient")
        else:
            digits += 1
        i += 1

    if dots > 0 and digits == 0:
        raise ValueError("Invalid coefficient")

    # Optional multiplication.
    if i < length and term[i] == '*':
        if digits == 0:
            raise ValueError("Missing coefficient before '*'")
        i += 1
        if i == length or term[i] != 'X':
            raise ValueError("Expected 'X' after '*'")

    # Variable and optional exponent.
    if i < length and term[i] == 'X':
        i += 1

        if i < length and term[i] == '^':
            i += 1

            if i == length or not term[i].isdigit():
                raise ValueError("Missing or invalid exponent")

            while i < length and term[i].isdigit():
                i += 1

    elif digits == 0:
        raise ValueError("Missing coefficient or variable")

    # Check for remaining characters.
    if i != length:
        raise ValueError(
            f"Invalid character '{term[i]}' in term '{term}'"
        )


def parse_term(term: str) -> tuple:
    """Parse a term and return its coefficient and degree."""
    check_term(term)

    term = term.replace('*', '')

    if 'X' not in term:
        coefficient = term
        degree = 0
    elif '^' in term:
        coefficient, degree = term.split('X^')
        degree = int(degree)
    else:
        coefficient = term.split('X')[0]
        degree = 1

    if coefficient in ('', '+', '-'):
        coefficient += '1'

    coefficient = float(coefficient)

    if coefficient in (float('inf'), float('-inf')):
        raise ValueError("Coefficient is too large")

    return coefficient, degree


def get_reduced_form(val: str) -> dict:
    """Get the reduced form of the polynomial equation."""
    check_arg(val)
    val = remove_spaces(val)
    left, right = val.split('=')
    polynomial = {}
    for side, sign in [(left, 1), (right, -1)]:
        terms = split_terms(side)
        for term in terms:
            coefficient, degree = parse_term(term)
            previous = polynomial.get(degree, 0)
            current = coefficient * sign
            result = previous + current
            if result in (float('inf'), float('-inf')):
                raise ValueError("Coefficient is too large after reduction")
            tolerance = 1e-14 * max(abs(previous), abs(current))
            if abs(result) <= tolerance:
                result = 0.0
            polynomial[degree] = result
    return polynomial

