class student:
    def __init__(self, x ,y, z):
        self.name = x
        self.rollno = y
        self.marks = z

        def display(self):
            print("Student Name:{}\nRoll No:{}\nMarks:{}".format(self.name, self.rollno, self.marks))
s1=student("Ritwik", 1, 100)
s1.display()
s2=student("Ravi", 2, 89)
s2.display()
s3=student("Aditya", 3, 100)
s3.display()
s4=student("Varun", 4, 100)
s4.display()
s5=student("Teja", 5, 100)
s5.display()