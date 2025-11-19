def factorial_recursive(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial_recursive(n-1)

n = int(input("Enter a number: "))
print("Factorial of", n, "is:", factorial_recursive(n))


# Iterative Method:


def factorial_iterative(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

n = int(input("Enter a number: "))
print("Factorial of", n, "is:", factorial_iterative(n))


