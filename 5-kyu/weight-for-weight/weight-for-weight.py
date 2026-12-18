def order_weight(strng):
    numbers=strng.split()
    
    numbers.sort(key=lambda s:(sum(int(digit) for digit in s ),s))
    
    return ' '.join(numbers)