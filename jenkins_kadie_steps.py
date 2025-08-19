def feet_to_steps(user_feet):
    return(int)(user_feet / 2.5)

if __name__ == '__main__':
    feet = float(input('Please enter the distance travelled in feet: '))
    steps = feet_to_steps(feet)
    print(steps, 'steps')