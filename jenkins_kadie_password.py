password = input('Please enter your password: ')
newpassword = ''

for char in password:
    if char == 'o':
        newpassword += '0'
    elif char == 'i':
        newpassword += '1'
    elif char == 'a':
        newpassword += '@'
    elif char == 'e':
        newpassword += '3'
    elif char == 'A':
        newpassword += '4'
    elif char == 'B':
        newpassword += '8'
    elif char == 's':
        newpassword += '$'
    else:
        newpassword += char
    
newpassword += '!'
print(f'Your new strong password is {newpassword}')