class Computer:
    def __init__(self,manufacturer,model,processor,ram,display_size):
        self.manufacturer = manufacturer
        self.model = model
        self.processor = processor
        self.ram = ram
        self.display_size = display_size

    def print_info(self):
        return f'Manufacturer: {self.manufacturer}, Model: {self.model}, Processor: {self.processor}, RAM: {self.ram}, Display: {self.display_size}'
class Laptop(Computer):
    def __init__(self,m,md,p,r,s,w,it):
        Computer.__init__(self,m,md,p,r,s)
        self.w = w
        self.it = it

    def print_info(self):
        return Computer.print_info(self) + f'Weight: {self.w}, Touch-screen: {self.it}'

class Desktop(Computer):
    def __init__(self, m,md,p,r,s,type):
        Computer.__init__(self,m,md,p,r,s)
        self.type = type

    def print_info(self):
        return Computer.print_info(self) + f'Type: {self.type}'


# driver code. No modification is necessary after this line.
computer1 = Laptop('Apple', 'MacBook Air', 'Apple M1', '16GB', '13.3"', '2.7 lbs', False)
computer2 = Laptop('HP', 'Envy', 'core i5', '8GB', '15.6"', '4lbs', True)
computer3 = Desktop('Dell', 'Inspiron', 'core i7', '32GB', '27"', 'All-in-One')
print(computer1.print_info())
print(computer2.print_info())
print(computer3.print_info())

