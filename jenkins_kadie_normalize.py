numfloat = int(input('Please enter the number of floating-point values: '))
listfloat = []
largest = 0

for f in range(1, numfloat + 1):
    inputfloat = float(input('Please enter a floating-point value: '))
    if inputfloat > largest:
        largest = inputfloat
    listfloat.append(inputfloat)

print('Normalized Floating-Point Values:')

for value in listfloat:
    normalized = value / largest
    print(f'{normalized:.2f}')