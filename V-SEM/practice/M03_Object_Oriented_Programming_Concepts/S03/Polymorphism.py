'''
Polymorphism:
poly --> Many
morphism --> Forms
polymorphism --> Many Forms
same Method name can act as differently

Java --> polymorphism --> Method overriding and Method overloading
pyhton --> polymorphism --> Method overriding , duck typing

Method overriding:
same method name can behave differently in different classes

class vehicle:
    def sound(self):
        print("vehicle give sound")
class Bike:
    def sound(self):
        print("Bike give sound")
class car:
    def sound(self):
        print("car give sound")
        
b = Bike()
b.sound()
c = car()
c.sound()

for obj in [Bike(),car()]:
    obj.sound()

#Method overloading --> same method name with different Arguments
class cal:
    def sum(self,a,b,c):
        print(a+b)
class circle:
    def sum1(self,r):
        print(2*3.14 * r * r)
obj1 = circle(5)
obj2 = circle(10)
a = cal(10,20)
d = cal(10,20,30)

#duck typing --> if it is required for an object to use method, it tells us to use to object without the type object

class Dog:
    def sound(self):
        print("Bow-Bow")
class cat:
    def sound(self):
        print("Meo-Meow")
def make_sound(animal):     #animal-->object for method make_sound()
    animal.sound()
make_sound(Dog())
make_sound(cat())
'''

#Inheritance:
class animal:
    def sound(self):
        print("animal makes sound")
class Dog(animal):
    def sound(self):
        print("Bow-Bow")
class cat(animal):
    def sound(self):
        print("Meow-Meow")
        super().sound()
for obj in[Dog(),cat()]:
    obj.sound()

