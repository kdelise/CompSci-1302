file = open('words.txt', 'r')
words = file.read().splitlines()
print('Number of words read:', len(words))

def binary_search(arr, target):
  low = 0
  high = len(arr) -1
  iterations = 0

  while low <= high:
    mid = (low+high)//2
    iterations += 1
    if target == arr[mid]:
      print(f'Target = {target}, Found at index = {mid}, Number of iteration = {iterations}')
      return
    elif target < arr[mid]:
      high = mid -1
    else:
      low = mid + 1
  print(f'Target = {target}, Found at index = -1, Number of iteration = {iterations}')
  return -1


target = input("enter search key: ").lower()

while target != 'exit':
  binary_search(words, target)
  target = input("enter search key: ").lower()