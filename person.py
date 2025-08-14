class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def greet(self):
        if self.age >= 18:
            print(f'I am {self.name} and I am {self.age} old')
        else:
            print("")

individu1=Person("Peace",30)
individu2=Person("Desire",21)
individu3=Person("Frank",18)
individu4=Person("Queen",12)
individu5=Person("Exause",10)
individu6=Person("Rose",10)


individu1.greet()
individu2.greet()
individu3.greet()
individu4.greet()
individu5.greet()
individu6.greet()
















