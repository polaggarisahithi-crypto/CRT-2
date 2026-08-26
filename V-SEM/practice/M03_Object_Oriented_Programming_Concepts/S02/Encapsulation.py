'''
There are 4 pillars in it:
1.Encapsulation
2.Inheritance
3.Abstraction
4.Polymorphism

1.Encapsulation: Bundling of data and methods in a single unit/class.

Access Modifiers: Access variable inside the class
3 Types
1.public --> Anyone access in anywhere
2.protected --> Access in class and a child class(_)
3.private --> Access inside the class(__)

class A:
    name = "kalyani"
    _name = "Ram"
    __name = "Shyam"
    def display(self):
        self.__name = name
a = A()
print(a.name)
print(a._name)
print(a._A__name)
a.display()
'''
#user --> ATM --> Machine --> data(Account, Balance, Account)
#Hide --> Data of Bank's --> Methods--> (deposit(),withdraw(),check_balance())

#write a code using private variable of a BankAccount()
class BankAccount:
    def __init__(self,balance):
        self.__balance = balance
    def deposit(self,amount):
        if self.__balance > 0:
            self.__balance += amount
    def display2(self):
        print(self.__balance)
bank = BankAccount(1000)
bank.deposit(500)
bank.display2()
