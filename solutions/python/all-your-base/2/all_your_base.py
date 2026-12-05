def rebase(input_base, digits, output_base):
    if input_base < 2:
        raise ValueError("input base must be >= 2")

    if output_base < 2:
        raise ValueError("output base must be >= 2")

    if any(digit < 0 or digit >= input_base for digit in digits):
        raise ValueError("all digits must satisfy 0 <= d < input base")

    # Convert input digits to decimal
    value = 0
    for digit in digits:
        value = value * input_base + digit

    # Zero is represented as [0]
    if value == 0:
        return [0]

    # Convert decimal to output base
    result = []
    while value > 0:
        result.append(value % output_base)
        value //= output_base

    return result[::-1]