from abc import ABC, abstractmethod
class animal(ABC):
    def move(self):
        pass
class human(animal):
    def move(self):
        print("humans walk and run")

class bird(animal):
    def move(self):
        print("birds fly")
a=human()
a.move()
b=bird()
b.move()