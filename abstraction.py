from abc import ABC
class greet (ABC):
    def say_hello (self):
        pass
class English (greet):
    def say_hello(self):
        return "hello"
g = English()
print (g.say_hello())