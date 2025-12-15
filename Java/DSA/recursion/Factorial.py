def Factorial(n):
    if n == 1 or n ==0:
        return 1
    return n*Factorial(n-1)

print(f"The factorial of 4 is",{Factorial(4)})
