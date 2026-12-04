def steps(number):
    '''
    Returns the count of steps required to reach 1 using The Collatz Conjecture
    '''

    if number < 1:
        raise ValueError("Only positive integers are allowed")
    
    # start the counter at 0
    count = 0
    # repeat until the number is 1
    while number != 1:
        # increment counter
        count += 1
        # check if number is divisible by 2
        if number % 2 == 0:
            # divide it by 2 if possible
            number /= 2
        else:
            # do: 3x + 1
            number = 3 * number + 1
    
    return count