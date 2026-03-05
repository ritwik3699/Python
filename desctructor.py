class Student:
    def __del__(self):
        print("Destructor called, Object deleted")
s= Student() #Object created.
del s #Destructor called immediately. 