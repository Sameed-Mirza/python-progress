friends = ["Rob", "Bob"]
abroad = ["Rob", "Bob"]
print(friends == abroad)

# if statements in boolean

day_of_week = input("What day of the week is today?").lower()

if day_of_week == "monday":
    print("Have a grat start to your week.")
elif day_of_week == "tuesday":
    print("Tuesdays always sucks!!")
else:
    print("Getting closer to the weekend :)")

# in keyword in boolean, python

movies_watched = ["The Matrix", " Avengers", "John Wick"]
user_movies = input("Enter the movies that you have watched recently?")

if user_movies in movies_watched:
    print(f"I have watched {user_movies} too!!")
else:
    print("I havent watched that yet.")


number = 17
user_input = input("Enter 'y' if you want to play!")

if user_input == "y":
    user_number = int(input("Guess our number?"))
    if user_number == number:
        print("You guessed correctly!")
    else:
        print("Your number is wrong") 
   



