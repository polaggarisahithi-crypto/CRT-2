'''
Abstraction:it hides the internal implementation, shows the essential functions 

ex: 
external:

ATM
|
card
|
enter - pin
|
withdraw
|
cashdraw

Internal:
1.banc details
2.communication between ATM and bank server
3.PIN hides

#implement Abstraction in python:
1.python provides a module called --> abc
2.with abc module --> 
Abstract classes : Abstract classes are the class created by abc module
it contains of Abstract method
3.Abstract method : implementation which is hide is done in abstract method
'''
from abc import ABC, abstractmethod

#abc --> module
#ABC --> Abstract Base class
class vehicle(ABC):
    @abstractmethod          # without this line the code will execute
    def sound(self):
        print("vehicle gives sound")
class car(vehicle):
    def sound(self):
        print("car make sound")
v = vehicle()
v.sound()
c = car()
c.sound()

#write a python code using Abstraction for a payment (UPI & payment)?
from abc import ABC as kalyani, Abstractmethod
class payment(kalyani):
    @Abstractmethod
    def Trans(self,amount):
        pass
class UPI(payment):
    def Trans(self,amount):
        print("Trans of Rupees",amount,"Trought UPI")
        
