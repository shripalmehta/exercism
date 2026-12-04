def classify(number):
    
    if (number <= 0):
        raise ValueError("input should be greater than zero")

    sum = 0
    for i in range(1, int(number/2)+1):
        if (number%i == 0):
            sum += i
        
    return "abundant" if (sum > number) else ("perfect" if (sum == number) else "deficient")

