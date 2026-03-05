#factorial of a number using recursion
'''
def factorial(n):
    if n==0:
        result = 1
    else:
        result = n*factorial(n-1)
    return result
print("Factorial of 4 is:", factorial(4))
print("Factorial of 5 is:", factorial(5))
print("Factorial of 1 is:", factorial(1))'''

#even or odd

def even_odd(num):
    if num % 2 == 0:
        return f"{num} is an even number"
    else:
        return f"{num} is an odd number"
num = int(input("Enter a number: "))
print(even_odd(num))
