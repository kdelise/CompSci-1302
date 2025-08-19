List = [1,2,3,4,4,2,2,2]

def most_frequent(List):
    return max(set(List), key = List.count)
print(most_frequent(List))

def longest_sequence(List):
    max_length = 1
    current = 1
    for i in range(1, len(List)):
        if List[i] == List[i-1]:
            current += 1
            max_length = max(max_length, current)
    return max_length
print(longest_sequence(List))