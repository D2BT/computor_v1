def sqrt(value: float) -> float:
    """Compute the square root using Heron's method."""
    if not 0 <= value < float("inf"):
        raise ValueError("Invalid value for square root")
    if value == 0:
        return 0.0
    result = value if value >= 1 else 1.0
    while True:
        approximation = (result + value / result) / 2
        if abs(approximation - result) <= 1e-12 * approximation:
            return approximation
        result = approximation


def gcd(a: int, b: int) -> int:
    """Compute the greatest common divisor of two integers."""
    a = abs(a)
    b = abs(b)
    while b:
        a, b = b, a % b
    return a


def simplify_fraction(numerator: int, denominator: int) -> tuple:
    """Simplify a fraction to its irreducible form."""
    if denominator == 0:
        raise ValueError("Denominator cannot be zero")
    common_divisor = gcd(numerator, denominator)
    numerator //= common_divisor
    denominator //= common_divisor
    if denominator < 0:
        numerator = -numerator
        denominator = -denominator
    return numerator, denominator


def get_degree(polynomial: dict) -> int:
    """Return the highest degree with a non-zero coefficient."""
    degree = 0
    for power, coefficient in polynomial.items():
        if coefficient != 0 and power > degree:
            degree = power
    return degree


def get_discriminant(a: float, b: float, c: float) -> float:
    """Compute the discriminant of a quadratic equation."""
    first = b * b
    second = 4 * a * c
    discriminant = first - second
    if not float("-inf") < discriminant < float("inf"):
        raise ValueError("Discriminant is not finite")
    tolerance = 1e-14 * max(abs(first), abs(second))
    if abs(discriminant) <= tolerance:
        return 0.0
    return discriminant


def decimal_to_fraction(value: float) -> tuple:
    """Convert a decimal value into a simplified fraction."""
    text = f"{value:.15g}".lower()
    exponent = 0
    if 'e' in text:
        text, exponent = text.split('e')
        exponent = int(exponent)
    if '.' in text:
        integer, decimal = text.split('.')
        numerator = int(integer + decimal)
        exponent -= len(decimal)
    else:
        numerator = int(text)
    if exponent >= 0:
        return numerator * 10 ** exponent, 1
    return simplify_fraction(numerator, 10 ** (-exponent))


def is_rational_sqrt(value: float) -> bool:
    """Check whether a decimal has a rational square root."""
    if value < 0:
        return False
    numerator, denominator = decimal_to_fraction(value)
    root_num = round(sqrt(numerator))
    root_den = round(sqrt(denominator))
    return (
        root_num * root_num == numerator
        and root_den * root_den == denominator
    )


def get_real_roots(a: float, b: float, c: float,
                   discriminant: float) -> tuple:
    """Compute two real roots while limiting precision loss."""
    root = sqrt(discriminant)
    if b >= 0:
        q = (-b - root) / 2
        return c / q, q / a
    q = (-b + root) / 2
    return q / a, c / q
