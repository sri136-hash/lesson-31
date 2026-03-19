from abc import ABC,abstractmethod

class Abstract(ABC):
    def display(self,a):
        print(a)
    @abstractmethod
    def abdtractmethod(self):
        print("You are inside the abstractmethod!!!")

class child(Abstract):
    def abdtractmethod(self):
        print("You are inside the child class!!!")

obj=child()
obj.abdtractmethod()
obj.display(10)