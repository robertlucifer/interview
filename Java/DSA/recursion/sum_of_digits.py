def sum_of_digits(n):
    if n == 0:
        return 0
    return n%10 + sum_of_digits(n//10)


print(f"Sum of the digits are", sum_of_digits(234))
    