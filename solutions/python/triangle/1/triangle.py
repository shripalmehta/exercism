def equilateral(sides):
    '''
    sides - list of float - length of each side.
    '''
    
    a, b, c = sides
    return a == b == c and (a + b > c)


def isosceles(sides):
    '''
    sides - list of float - length of each side.
    '''

    a, b, c = sides
    return (a == b or b == c or c == a) and (a + b > c) and (b + c > a) and (a + c > b)


def scalene(sides):
    '''
    sides - list of float - length of each side.
    '''

    a, b, c = sides
    return a != b != c and a != c != b and (a + b > c) and (b + c > a) and (a + c > b)

