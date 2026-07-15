from abc import ABC, abstractmethod

# Abstract Class
class Person(ABC):

    @abstractmethod
    def display(self):
        pass


# Student Class (Inheritance)
class Student(Person):

    # Constructor
    def __init__(self, roll_no, name, age):
        self.__roll_no = roll_no
        self.__name = name
        self.__age = age

    # Getter Methods
    def get_roll_no(self):
        return self.__roll_no

    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age

    # Setter Methods
    def set_name(self, name):
        self.__name = name

    def set_age(self, age):
        self.__age = age

    # Method Overriding
    def display(self):
        print("\nStudent Information")
        print("Roll No:", self.__roll_no)
        print("Name:", self.__name)
        print("Age:", self.__age)