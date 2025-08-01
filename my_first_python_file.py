# name = "Sameed"
# age = 24
# print(f"I am {name} and I am {age} years old")

# name = "Sameed"
# age = 24
# print(f"I am {name} and I am {age} years old")

# print(" this is my name {}".format(name))


def print_my_name(name: str):
    """This function prints individual names
    :param name: name the human
    """
    message = f"This is your name {name}"
    return message

# print(print_my_name(name="Sameed"))
# print(print_my_name(name="King"))
# print(print_my_name(name="Don"))


my_roommates = ["Sameed", "Afnan", "Imran", "King"]
my_classmates = ["a", "b", "c"]


def get_all_student_names(students_list: list):
    """This function prints all the students name
    from the student list
    :param students_list: list of the students to print 
    the name"""

    for name in students_list:
        message = f"This is your name {name}"
        print(message)
    return "succesfully printed names"

print(get_all_student_names(my_roommates))

# I want an code, where it can be used for all my class operations
# something like getting students name, getting subjects name, getting marks


first_class = ["english", "telugu", "hindi"]
second_class = ["english", "telugu", "hindi", "maths"]
third_class = ["english", "telugu", "hindi", "science"]