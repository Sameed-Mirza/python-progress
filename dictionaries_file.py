# person ={ "name": "Alice", "age": "33"}
# print(person["name"])
# print(person["age"])

#looping through dictionary
# student_attendance = {"Rolf":98, "Sam":85, "Bob":96, "Anne":100}

# for student in student_attendance:
#     print(f"{student}: {student_attendance[student]}")

    

# Count word occurrences 
# sentence = "apple banana apple orange banana apple"
# words = sentence.split()

# word_count = {}

# for word in words:
#     if word in word_count:
#         word_count[word] += 1
#     else:
#         word_count[word] = 1

# print(word_count)

#Reverse Dictionary 
# student_scores = {
#     "Ali": 90,
#     "Sara": 95,
#     "Tom": 80
# }

# reversed_scores = {}

# for name, score in student_scores.items():
#     reversed_scores[score] = name

# print(reversed_scores)

#Dictionary comprehensions

# users = [
#     (0, "Bob", "Password"),
#     (1, "Rolf", "Ab123"),
#     (2, "joe", "unksdnk234123"),
#     (3, "username", "1234")
# ]

# username_mapping = {user[1]: user for user in users}

# username_input = input("Enter your username: ")
# password_inout = input("Enter your password: ")

# _, username, password = username_mapping[username_input]

# if password_inout == password:
#     print("Your details are correct")
# else:
#     print("Your details are incorrect")

info = {"name": "Sameed", "age": "24"}
def greet(name,age):
    print(f"hello {name},you are {age} years old.")
greet(**info)    

    

