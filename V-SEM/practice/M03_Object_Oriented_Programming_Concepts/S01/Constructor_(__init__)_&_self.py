'''
__init__(): it is a special kind of a method acts like a constructor.
No need to create object

Syntax:
class student:
    def __init__():
        pass
self: it is a keyword --> Represent the current objects
syntax:
class student:
    def __init__(self,name):
        self.name = name
s1 = student("kalyani")
s1.name = "kalyani"
s2 = student("sneha")
s2.name = "sneha"

self --> s1
self --> s2

#JAVA -->student s1 = new student():

def add(a,b):
    return a+b
res = add(10, 20)
print(res)


class Addition:
    def add(self,a,b):
        return a+b
a = Addition()
print(a.add(10,20))

'''
#write a programe to count how many objects are created to a class?
class Student:
    count = 0
    def __init__(self,name):
        self.name = name
        Student.count += 1

s1 = Student("Ravi")
s2 = Student("Sneha")
s3 = Student("Kalyani")
s4 = Student("Anil")
s5 = Student("Priya")

print(Student.count)

#1603
#1845