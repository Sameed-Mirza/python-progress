def hello():
    print("Hello")

hello()

#function with parameter
def greet(name):
    print(f"Hello, {name}!")

greet("Sameed")

#function with default parameter
def greet(name="friend"):
    print(f"Hello, {name}!")

greet()
greet("Sameed")

#function with return value
def add(a, b):
    return a + b

result = add(4, 5)
print("Sum:", result)

#positional vs keyword arg
def student_info(name, grade):
    print(f"{name} scored {grade}")

student_info("Ali", 85) # Positional, "Ali" goes into name, 85 into grade.

student_info(grade=90, name="Sara") # Keyword we specify which value goes to which parameter.

# function with user input
def user_age_in_seconds():
    user_age = int(input("Enter your age:"))
    age_in_seconds = user_age * 365 * 24 * 60 * 60
    print(f"Your age in seconds is {age_in_seconds}.")

user_age_in_seconds()

#lambda functions
square = lambda x: x ** 2
print(square(5))

add = lambda a, b: a + b
print(add(3, 7))

#lambda inside a function
def make_multiplier(n):
    return lambda x: x * n

times3 = make_multiplier(3)
print(times3(5))

#lambda with map 
numbers = [1, 2, 3, 4]
squares = list(map(lambda x: x ** 2, numbers))
print(squares)


