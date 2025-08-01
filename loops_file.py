number = 33

while True:
    user_input = input("Would you like to play? (Y/n)")

    if user_input == "n":
        break

    user_number = int(input("Guess our number: "))
    if user_number == number:
        print("you guessed correctly!") 
    elif abs(number - user_number) == 1:
        print("you were off by one.")
    else: 
        print("Sorry its wrong.")


friends = ["Rolf", "jen", "Bob", "Anne"]

for friend in friends:
    print(f"{friend} is my friend.")


grades = [36, 65, 98, 100, 100]
total = sum(grades)
amount = len(grades)

print (total/amount)


