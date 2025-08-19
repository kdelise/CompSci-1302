def recursive_digit_sum(n, history = None):
    if history is None:
        history = []

    if n == 0:
        return 0, history
    else:
        last_digit = n % 10
        sum_so_far, history = recursive_digit_sum(n // 10, history)
        history.append(str(last_digit))
        return sum_so_far + last_digit, history

if __name__ == "__main__":
    number = 345
    sum_result, digits = recursive_digit_sum(number)
    explanation = ' + '.join(digits)
    print(f'Explanation: {explanation} = {sum_result}')