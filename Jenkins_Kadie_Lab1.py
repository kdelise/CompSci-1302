year = input("Insert a year: ")
year = int(year)
newyear = year/4
if newyear == int(newyear):
  print(str(year) + " - leap year")
else:
  print(str(year) + " - not a leap year")