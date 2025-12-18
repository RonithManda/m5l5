from abc import ABC, abstractmethod
class ABsclass(ABC):
    def print(self,x):
        print("passed value:",x)

        @abstractmethod
        def task(self):
            print("we are inside absclass task")
class test_class(ABsclass):
    def task(self):
        print("we are inside test class task")
obj=test_class()
obj.task()
obj.print(100)