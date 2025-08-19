def binarysearch(arr, low, high, target):
  if low > high:
    return -1 
  
  '''makes a new high for the first section'''
  mid1 = low + (high - low) //3
  
  '''makes a new low for the third section'''
  mid2 = high - (high - low) //3
  
  if arr[mid1] == target:
    return mid1
  if arr[mid2] == target:
    return mid2
  
  elif target < arr[mid1]:
    '''starts from low and stops at mid1'''
    return binarysearch(arr, low, mid1-1, target)
  
  elif target > arr[mid2]:
    '''starts from mid2 and stops at high'''
    return binarysearch(arr, mid2+1, high, target)
  
  else:
    '''looks between mid1 and mid2'''
    return binarysearch(arr, mid1+1, mid2-1, target)


arr = [1,4,5,6,7,8,9,11,17,202,231,333,339,443]
print(binarysearch(arr, 0, len(arr)-1, 11))
print(binarysearch(arr, 0, len(arr)-1, 111))