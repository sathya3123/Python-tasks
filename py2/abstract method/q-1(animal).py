from abc import ABC,abstractmethod
class animal(ABC):
    @abstractmethod
    def sound():
        pass
class lion(animal):
    def sound(self):
        print("lion roar")
class tiger(animal):
    
    def sound(self):
        print("tiger growl")
lion=lion()
tiger=tiger()
lion.sound()
tiger.sound()
