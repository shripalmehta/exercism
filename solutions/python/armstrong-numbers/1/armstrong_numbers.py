def is_armstrong_number(number):
    x = str(number)
    l = len(x)
    z = 0
    for i in x:
        z += int(i) ** l
    if z == number:
        return True
    else:
        return False

