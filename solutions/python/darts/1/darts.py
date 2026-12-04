def score(x, y):
    z = (x**2 + y**2)**(0.5)
    # inner circle = 10 points
    if z <= 1:
        return 10
    elif z <= 5:
        return 5
    elif z <= 10:
        return 1
    else:
        return 0