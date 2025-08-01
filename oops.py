class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def greet(self):
        return f"Hello, my name is {self.name}, and I am {self.age} years old!"
p1 = person("Alice", 30)
print(p1.greet())


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age    
    def greet(self):
        return f"Hi, I'm {self.name}."
    def is_adult(self):
        return self.age >= 18
class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)  # call parent constructor
        self.student_id = student_id
    def display_id(self):
        return f"My ID is {self.student_id}"
    
s1 = Student("Bob", 20, "S1234")
print(s1.greet())        # From Person class
print(s1.is_adult())     # From Person class
print(s1.display_id())   # From Student classs


class Temperature:
    def __init__(self, fahrenheit):
        self.fahrenheit = fahrenheit

    @classmethod
    def from_celsius(cls, celsius):
        fahrenheit = (celsius * 9/5) + 32
        return cls(fahrenheit)

    @staticmethod
    def is_freezing(celsius):
        return celsius < 0

    
# Convert 0°C to Fahrenheit
t1 = Temperature.from_celsius(0)
print("Fahrenheit:", t1.fahrenheit) 

# Check if -5°C is freezing
print("Is -5°C freezing?", Temperature.is_freezing(-5))  

# Check if 20°C is freezing
print("Is 20°C freezing?", Temperature.is_freezing(20)) 

class Book:
    TYPES = ("Hardcocer", "papaerback")

    def __init__(self, name, book_type, weight):
        self.name = name
        self.book_type = book_type
        self.weight = weight

    def __repr__(self):
        return f"< Book {self.name}, {self.book_type}, weighing {self.weight}g>"

    @classmethod
    def hardcover(cls, name, page_weight):
        return Book(name, Book.TYPES[0], page_weight+100)
        
    @classmethod
    def paperback(cls, name, page_weight):
        return Book(name, Book.TYPES[1], page_weight)

book = Book.hardcover("Harry Potter", 1500)
light = Book.paperback("Whimpy Kid", 500)

print(book)
print(light)



        
        

