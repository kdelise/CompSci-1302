def is_power_of_two(n, power=0):
    if n == 1:
        return True, power
    elif n < 1 or n % 2 != 0:
        return False, None
    else:
        return is_power_of_two(n // 2, power + 1)

n = int(input("Enter an Integer: "))

is_power, power = is_power_of_two(n)
print(f'input: n = {n}')

if is_power:
    print(f'output: {is_power}')
    print(f'explanation: {n} is 2^{power}')
else:
    print(f'output: {is_power}')
    print(f'{n} is not a power of two')