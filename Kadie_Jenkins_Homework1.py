"""Kadie Jenkins September 13, 2024
CSC1302 Homework 1"""

class Location:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __str__(self):
        return f'({self.x},{self.y})'

class Car:
    def __init__(self, name, location, cost):
        self.car_name = name
        self.location = location
        self.car_cost = cost
    def __str__(self):
        return f'[{self.car_name}, {self.location}, {self.car_cost:.2f}]'
    def move_to(self, new_x, new_y):
        self.location.x = new_x
        self.location.y = new_y

class Passenger:
    def __init__(self, name, location):
        self.passenger_name = name
        self.location = location
    def __str__(self):
        return f'[{self.passenger_name}, {self.location}]'
    def move_to(self, new_x, new_y):
        self.location.x = new_x
        self.location.y = new_y

class RideSharingApp:
    def __init__(self):
        self.cars = []
        self.passengers = []
    def add_car(self, car):
        self.cars.append(car)
    def add_passenger(self, passenger):
        self.passengers.append(passenger)
    def remove_car(self, car):
        self.cars.remove(car)
    def remove_passenger(self, passenger):
        self.passengers.remove(passenger)
    def find_cheapest_car(self):
        cheapest_car = min(self.cars, key=lambda car: car.car_cost)
        return f"Cheapest car available: {cheapest_car.car_name}, Cost per mile: {cheapest_car.car_cost:.2f}"
    def find_nearest_car(self, passenger):
        nearest_car = None
        min_distance = float('inf')  # Initialize with a very large value
        for car in self.cars:
            distance = ((car.location.x - passenger.location.x) ** 2 +
                        (car.location.y - passenger.location.y) ** 2) ** 0.5
            if distance < min_distance:
                min_distance = distance
                nearest_car = car
        return f"Nearest car for {passenger.passenger_name}: {nearest_car.car_name}, Distance: {min_distance:.2f}"


car1 = Car('car1', Location(2,1), 0.61)
car2 = Car('car2', Location(-4,1), 0.5)
pass1 = Passenger('pass1', Location(-2,3))
pass2 = Passenger('pass2', Location(0,0))

app = RideSharingApp()

app.add_car(car1)
app.add_car(car2)
app.add_passenger(pass1)
app.add_passenger(pass2)

print('Scenario 1')
print(app.find_cheapest_car())
print(app.find_nearest_car(pass1))
print(app.find_nearest_car(pass2))
print()

car1.move_to(0, -5)
pass1.move_to(0, 3)


print('Scenario 2')
print(app.find_cheapest_car())
print(app.find_nearest_car(pass1))
print(app.find_nearest_car(pass2))
print()

car3 = Car('car3', Location(0,2), 0.3)

app.add_car(car3)

print('Scenario 3')
print(app.find_cheapest_car())
print(app.find_nearest_car(pass1))
print(app.find_nearest_car(pass2))