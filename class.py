'''print("Program to find greatest of two numbers")
a=int(input("Enter a number: "))
b=int(input("Enter another number: "))
print(a+b)
if(a==b):
    print("a is equal to b")
elif(a>b):
    print("a is greater than b")
else:
    print("a is less than b")
print("This is the end of the program")





print("Program to find greatest of three numbers")
a=int(input("Enter a number: "))
b=int(input("Enter another number: "))
c=int(input("Enter another number: "))
if (a > b and a > c):
    print("a is the greatest")
elif (b > a and b > c):
    print("b is the greatest") 
elif (c > a and c > b):
    print("c is the greatest")
else:
    print("All numbers are equal")
print("This is the end of the program") 




print("Program to print Even numbers from 0 to 20")
for i in range(11):
    print(i*2)
print("Program to print Even numbers from 0 to 20")
for i in range(21):
    if(i%2==0):
        print(i)
print("prgram to print numbers from 10 to 0")
for i in range(10,0,-1):
    print(i)
input("Program to print each character of a string")
s=input("Enter a string: ")
for i in s:
    print(i)
print("Program to print each character of a string in reverse order")
p=input("Enter a string: ")
k=0
for ch in p:
    print("The cbharecter at position",k,"is",ch)
    k=k+1
print("Program Ended Here...!")'''

'''list=[10,20,30,40]
print(list)
print(type(list))'''

'''list=eval(input("Enter a list: "))
print(list)
print(type(list))'''

'''l=list(range(0,10,2))
print(l)
print(type(l))'''

'''s="learning python is very very easy"
l=s.split()
print(l)
print(type(l))'''

'''n=[10, 20, 30, 40]
print(n)
n[1]=777
print(n)'''






'''#creating a set
my_set = {1, 2, 3, 4, 5}
#adding an element to the set
my_set.add(6)
#removing an element from the set
my_set.remove(2)
#checking if an element is in the set   
print(3 in my_set)
#printing the set
print(my_set)
#creating a dictionary
student = {"name":"jhon", "age":20, "grade":"A"}
#accessing a value
print(student["name"])
#adding a new key-value pair
student["city"] = "Hydrabad"
#updating a value
student["age"] = 21
#removing a key-value pair
del student["grade"]
#checking if a key exists
print("name" in student)'''

'''a=int(input("Enter a number: "))
count=0
if(a==1):
    print("1 is neither prime nor composite")
else:
    for i in range(2,a):
        if(a%i==0):
            count+=1
    if(count==0):
        print(a,"is a prime number")
    else:
        print(a,"is not a prime number")'''








'''#write a python program to print the name for a given number
n=int(input("Enter a number: "))
if(n==1):
    print("Monday")
elif(n==2):
    print("Tuesday")
elif(n==3):
    print("Wednesday")
elif(n==4):
    print("Thursday")
elif(n==5):
    print("Friday")
elif(n==6): 
    print("Saturday")
elif(n==7):
    print("Sunday")'''





#create tuples and concaatenate them
'''t1=(10,20,30)
t2=(40,50,60)
t3=t1+t2
print(t3)
#accessing elements in a tuple
print(t3[0])  # first element
print(t3[1])  # second element
print(t3[-1]) # last element
#slicing a tuple
print(t3[1:4])  # elements from index 1 to 3
print(t3[:3])   # first three elements
print(t3[3:])   # elements from index 3 to the end
#length of a tuple
print(len(t3))  # length of the tuple
#counting elements in a tuple
print(t3.count(10))  # count of 10 in the tuple
#finding index of an element in a tuple
print(t3.index(20))  # index of the first occurrence of 20
#creating a tuple with one element
t4 = (100,)  # note the comma
print(t4)
#unpacking a tuple
a, b, c, d, e, f = t3
print(a, b, c, d, e, f)  # unpacked values
#nested tuples
nested_tuple = (1, 2, (3, 4), (5, 6))
print(nested_tuple)
# iterating through a tuple
for item in t3:
    print(item, end=' ')  # prints each item in the tuple
# checking if an element exists in a tuple
print(30 in t3)  # returns True if 30 is in the tuple, otherwise False
# converting a list to a tuple
my_list = [1, 2, 3, 4]
my_tuple = tuple(my_list)
print(my_tuple)  # prints the tuple converted from the list'''






#demenstrate the following operations in python with suitabel examples.
#arthematic operators 
'''a=10
b=5
print("Addition:", a + b)
print("Subtraction:", a - b) 
print("Multiplication:", a * b)
print("Division:", a / b)
print("Modulus:", a % b)
print("Exponentiation:", a ** b)
print("Floor Division:", a // b)
#comparison operators   
print("Equal:", a == b)'''

'''n=int(input("Enter a number: "))
if(n%2==0):
    print("EVEN")
else:
    print("ODD")'''

'''a=int(input("Enter a number: "))
if(a>=18):
    printf("HELLO VOTER")'''