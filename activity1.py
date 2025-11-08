from abc import ABC, abstractmethod
class abs(ABC):
    def print(self,x):
        print("passed value: ", x)
    @abstractmethod
    def task(self):
        print("were in absclass task.")

class test_class(abs):
    def task(self):
        print("inside test_class.")
    


test_obj = test_class()
test_obj.task()
test_obj.print(100)