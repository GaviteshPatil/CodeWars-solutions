import math
def dig_pow(number, power):
    number_digit=int(math.log10(number))+1
    current_power=power+number_digit-1
    
    temp=number
    total=0
    while temp>0:
        digit=temp%10
        total+=(digit**current_power)
        current_power-=1
        temp//=10
    return total//number if total % number==0 else -1