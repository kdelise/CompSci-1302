class Number:
    def __init__(self, number):
        self.num = number
    def __str__(self):
        return str(self.num)
    def __add__(self, other):
        return Number(self.num + other.num)
    def __sub__(self, other):
        return Number(self.num - other.num)
    def __mul__(self, other):
        return Number(self.num * other.num)
    def __truediv__(self, other):
        return Number(self.num // other.num)
    
num1 = Number(25)
num2 = Number(5)

num3 = num1 + num2
print(num1, '+', num2, '=', num3)

num4 = num1 - num2
print(num1, '-', num2, '=', num4)

num5 =  num1 * num2
print(num1, '*', num2, '=', num5)

num6 = num1 / num2
print(num1, '/', num2, '=', num6)

num7 = (num3 + num4 * num6) / num5
print(f'({num3} + {num4} + {num6}) / {num5} = {num7}')