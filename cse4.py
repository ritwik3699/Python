class Car:
    def __init__(self,a,b,c,d):
        self.make=a
        self.model=b
        self.year=c
        self.color=d
        self.speed=0
#creating instances(objects) of a Car
car1=Car("Toyota","camry",2022,"Red")
car2=Car("Ford","Mustang",2023,"Black")
#car1=Car(1,2,3,4)
#car2=Car(10,20,30,40)
print(car1.make)
print(car2.make)
print(car1.model)
print(car2.color)