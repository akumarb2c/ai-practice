class Dog:                              # parent class
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        print(f"{self.name} says Woof!")

    def info(self):
        print(f"{self.name} is {self.age} years old")


class RobotDog(Dog):                    # child class: inherits from Dog
    def __init__(self, name, age, battery):
        super().__init__(name, age)     # let Dog set name and age
        self.battery = battery          # add something new

    def bark(self):                     # replace the parent's version
        print(f"{self.name} says Beep-Woof!")

    def charge(self):                   # a method only RobotDog has
        self.battery = 100
        print(f"{self.name} is fully charged")


dog = Dog("Rex", 3)
robot = RobotDog("Bolt", 1, 40)

dog.bark()        # Rex says Woof!
dog.info()        # Rex is 3 years old
robot.bark()      # Bolt says Beep-Woof!
robot.info()      # Bolt is 1 years old   (inherited from Dog)
robot.charge()    # Bolt is fully charged