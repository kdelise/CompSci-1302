class NegativeValueError(Exception):
    def steps_to_miles(self, value):
        self.value = value

def steps_to_miles(usersteps):
    if usersteps < 0:
        raise NegativeValueError("Exception: A negative step count was entered.")
    else:
        return usersteps / 2000.0

try:
    steps = int(input('Enter # of steps :> '))
    miles = steps_to_miles(steps)
    print(f'{miles:.2f} miles')
except ValueError:
    print('Exception: Non-Numeric Value Entered.')
except NegativeValueError as e:
    print(e)