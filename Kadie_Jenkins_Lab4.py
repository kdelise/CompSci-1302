class Age:
    def __init__(self, years, months, days):
        self.years = years
        self.months = months
        self.days = days
    def __str__(self):
        return f'{self.years} years {self.months} months {self.days} days'
    def __add__(self, other):
        if isinstance(other, Age):
            total_days = self.days + other.days
            extra_months_from_days = total_days // 30
            days = total_days % 30
            total_months = self.months + other.months + extra_months_from_days
            extra_years_from_months = total_months // 12
            months = total_months % 12
            years = self.years + other.years + extra_years_from_months

            return f'{years} years {months} months {days} days'

age1 =  Age(2, 3, 22)
age2 = Age(3,4,2)
age3 = Age(10,8,10)

print(age1+age2)
print(age1+age3)