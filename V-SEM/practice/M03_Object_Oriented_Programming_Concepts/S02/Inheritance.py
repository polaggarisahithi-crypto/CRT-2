'''
Inheritance: A class can inherit the properties or behaviours from another class.
1.parent class/Main class/Super class/Base class:
2.child class/Sub class/Derived class:

Types:
1.Single
2.Multi -level
3.Multiple
4.Hierarichical
5.Hybrid

1.Single Inheritance: One parent class and one child class
syntax:
class parent:
        |
        |
class child(parent):

class A:
    def display(self):
        print("This is a parent class")
class B(A):
    def display2(self):
        print("This is a child class")
b = B()
b.display2()

#2.Multi-level inheritance:
syntax:
grand parents
   |
   |
parents
   |
   |
child

class A:
    def display(self):
        print("This is a GrandParent class")
class B(A):
    def display2(self):
        print("This is a Parent class")
class c(B):
    def display3(self):
        print("This is a child class")
c = c()
c.display()
c.display2()
c.display3()

3.Hierarchical Inheritance:
syntax:
one parent:
   |
   |
Two or more child classes
'''
class Father:
    def land(self):
        print("Father property")
class Bro(Father):
    def pro(self):
        print("Bro property")
class Sis(Father):
    def pro1(self):
        print("Sis property")
class Bro2(Father):
    def pro3(self):
        print(" Bro3 property")
b = Bro2()
b.pro3()
