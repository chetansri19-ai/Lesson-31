from abc import ABC, abstractmethod

class Absclass(ABC):
    def print(self, x):
        print(x)
    @abstractmethod
    def task(self):
        print("This is the abstract method in the base class")

class test_class(Absclass):
    def task(self):
        print("We are inside the test class")

test_obj=test_class()
test_obj.task()
test_obj.print(100)
