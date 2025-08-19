import time

def num_paths(m, n):

    '''the fibonacci sequence below starts
    a recursion to move the object'''
    if m == 1 or n == 1:
        return 1

    '''the only way to go is either down or to the right thus
    subtracting 1 from either m or n'''
    return num_paths(m-1, n) + num_paths(m,n-1)

def num_paths_memo(m, n):

    '''using memo creates a dictionary
    to store previous solutions'''
    memo = {}

    ''' this section remains the same from the 
    non-memorization section'''
    if m ==1 or n ==1:
        return 1

    ''' this section looks for already computed (m,n),
    and, if there, inserts it into the memo dictionary'''
    if (m,n) in memo:
        return memo[(m,n)]

    '''if not applicable above, the recursion sequence begins 
    and logs all previously computed (m,n) into the memo dictionary'''
    memo[(m,n)] = num_paths_memo(m-1, n) + num_paths_memo(m, n-1)
    return memo[(m,n)]



#driver code - you do not need to make any changes after this line.
#However, submit a screenshot of the output to report the execution time/elapsed time.
start_time = time.time()
print(num_paths(15,14))
end_time = time.time()

start_time_memo = time.time()
print(num_paths_memo(15,14))
end_time_memo = time.time()

print(f"Elapsed time (no memoization): {end_time - start_time} seconds")
print(f"Elapsed time (memoization): {end_time_memo - start_time_memo} seconds")