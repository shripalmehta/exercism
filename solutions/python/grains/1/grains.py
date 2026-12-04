def square(number):
    if 1 <= number <= 64:
        return 2 ** (number - 1) # 2^0 = 1, 2^1 = 2, 2^2 = 4, ...
    else:
        raise ValueError("square must be between 1 and 64")


def total():
    return sum([square(i) for i in range(1, 65)]) # starting from 1 up to 64.
