def add(a: int | float, b: int | float) -> int | float:
    """Return the sum of two numbers."""
    return a + b


def clamp(value: float, minimum: float, maximum: float) -> float:
    """Clamp value into [minimum, maximum]."""
    if minimum > maximum:
        raise ValueError("minimum must not be greater than maximum")
    return max(minimum, min(value, maximum))
