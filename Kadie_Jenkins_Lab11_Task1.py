numbers = {5, 8, 0, 10, 9, 6, 3}

def numbergame():
  try:
    guess = input('Please guess a number from the dictionary: ')
    if guess.lower() == 'quit':
      return()
    guess = int(guess) + 'text'
    if numbers[guess]:
      print('Correct!')
    if guess not in numbers:
      (print('Nope. Try again.'))
      numbergame()
  except(ValueError):
    print("Please enter a number")
    numbergame()
  except KeyError:
    print('KeyError occured')
    numbergame()
  except AttributeError:
    numbers.append(guess)
    print('AttributeError. Please try again')
    numbergame()
  except (TypeError):
    print('TypeError. Please try again')
    numbergame()
  except RecursionError:
    print('Too many recursive calls. Please try again')
    numbergame()
  else:
    numbergame()

numbergame()