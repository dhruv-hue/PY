
# def fibonacci(n):
#     a, b = 0, 1
#     for i in range(n):
#         print(a, end=' ')
#         a, b = b, a + b

# n = int(input("Enter the number of Fibonacci numbers to generate: "))
# fibonacci(n)

# def febo(n):
#     if n==0:
#         return 0
#     elif n==1:
#         return 1
#     else:
#         return febo(n-1)+febo(n-2)

# n= int(input("enter number of fibo... series :"))
# for i in range(n):
#     print(febo(i))

def febo(n, memo={}):
    if n in memo:
        return memo[n]
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        memo[n] = febo(n-1, memo) + febo(n-2, memo)
        return memo[n]

n = int(input("Enter the number of Fibonacci numbers to generate: "))
for i in range(n):
    print(febo(i))