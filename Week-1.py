'''#(1.1)Kilograms to Pounds Conversion
kg=float(input("Enter weight in kilograms: "))
pounds=kg*2.2
print("Weight in pounds:", pounds)
print("This is the end of the program...")'''

'''#(1.2)Print numbers 8, 11,14,....89
for i in range(8, 90, 3):
    print(i)
print("This is the end of the program...")'''

'''#(1.3)Split a string into an array of characters
input_string = "Hello, World!"
char_array = list(input_string)
print(char_array)
print("This is the end of the program...")'''

'''#(1.4)Get the largest number form a list
numbers=[12,45,2,98,23,67,89]
largest=max(numbers)
print("Largest number in the list is:", largest)
print("This is the end of the program...")'''

'''#(1.5)Calculate the nth Fibonacci number
def fibonacci(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)
n = int(input("Enter the position of Fibonacci number: "))
print(f"The {n}th Fibonacci number is: {fibonacci(n)}")
print("This is the end of the program...")'''