class student:
    pass
s1 = student()
s2 = student()
s3 = student()

s1.name = 'Rani'
s2.name = 'kalyani'
s3.name = 'vardhan'

print(s1.name)
print(s2.name)
print(s3.name)

#can we create no.of objects with the same class or not? yes
'''
#purpose of oops:
1. Code Resuability
2. Security
3. Easy to maintain
4. Code Extend

#Types of Variables: are 3 types
1. Instance Variable -->Variables(inside the object)
2. Local Variable -->Variables(inside the method)
3. Class Variable -->Variables(inside the class)
'''
class Employee:
    x = "Sai"
    def display(self):
        name = "Saranya"
        print(name)
emp1 = Employee()
emp1.name = "krishna"
print(emp1.x)
print(emp1.name)
emp1.display()

