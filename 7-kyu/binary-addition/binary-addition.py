def add_binary(a,b):
    num=a+b
    if num==0:
        return str(0)
    
    binary=""
    while num>0:
        reminder=num%2
        binary=str(reminder)+binary
        num=num//2
    return binary