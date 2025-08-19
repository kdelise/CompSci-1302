regularstring = input('Please enter your string: ')

while regularstring != 'Quit' and regularstring != 'quit' and regularstring != 'q':
    reversedstring = ''
    for i in range(len(regularstring)-1,-1,-1):
        reversedstring = reversedstring + regularstring[i]
    print(f'Reversed: {reversedstring}')
    regularstring = input('Please enter your string: ')
