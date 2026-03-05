#write a python program to check if a number is prime or not?
'''
n=int(input("Enter a number: "))
count=0
for i in range(2, n):
    if n % i == 0:
        count += 1
if count == 0:
    print(f"{n} is a prime number")
else:
    print(f"{n} is not a prime number")
print("This is the end of the program...")'''

#write a program to display all prime numbers within an inteval
'''
start = int(input("Enter the start of the interval: "))
end = int(input("Enter the end of the interval: "))
print(f"Prime numbers between {start} and {end} are:")
for num in range(start, end + 1):
    if num > 1:
        for i in range(2, int(num**0.5) + 1):
            if (num % i) == 0:
                break
        else:
            print(num)
print("This is the end of the program...")'''

#Demonstrate the following operations in pythom with suitable examples.
#Arithemetic operations
'''
a=10
b=5
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Modulus:", a % b)
print("Exponentiation:", a ** b)
print("Floor Division:", a // b)'''

#write a program to print day name for a given day number
'''
def get_day_name(day_number):
    days = {
        1: "Monday",
        2: "Tuesday",
        3: "Wednesday",
        4: "Thursday",
        5: "Friday",
        6: "Saturday",
        7: "Sunday"
    }
    return days.get(day_number, "Invalid day number")
day_number = int(input("Enter a day number (1-7): "))
print(get_day_name(day_number))'''

#write a python program to check if a number is even or odd
'''
num= int(input("Enter a number: "))
if num % 2 == 0:
    print(f"{num} is an even number")
else:
    print(f"{num} is an odd number")
print("This is the end of the program...")'''

#creating tuples and concatenate them
