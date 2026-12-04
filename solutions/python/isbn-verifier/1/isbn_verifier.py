def is_valid(isbn):
    """
    Checks if the given string is a valid ISBN-10.

    Args:
      isbn: The ISBN-10 to be validated.

    Returns:
      True if the ISBN-10 is valid, False otherwise.
    """

    # Remove hyphens if present
    isbn = isbn.replace("-", "")

    # Check if the ISBN is 10 characters long
    if len(isbn) != 10:
        return False

    # Check if the last character is a digit or 'X'
    if not (isbn[-1].isdigit() or isbn[-1] == 'X'):
        return False

    # Calculate the sum according to the ISBN-10 formula
    total = 0
    for i in range(10):
        digit = isbn[i]
        if digit == 'X':
            if i != 9:
                return False
            digit = 10
        elif not digit.isdigit():
            return False
        
        total += int(digit) * (10 - i)

    # Check if the sum is divisible by 11
    return total % 11 == 0

# # Example usage
# isbn1 = "3-598-21508-8"
# isbn2 = "3-598-21507-X"
# isbn3 = "3-598-21507-Y"  # Invalid check digit
# isbn4 = "3-598-2150"  # Invalid length

# print(f"{isbn1} is valid: {is_valid_isbn10(isbn1)}")
# print(f"{isbn2} is valid: {is_valid_isbn10(isbn2)}")
# print(f"{isbn3} is valid: {is_valid_isbn10(isbn3)}")
# print(f"{isbn4} is valid: {is_valid_isbn10(isbn4)}")