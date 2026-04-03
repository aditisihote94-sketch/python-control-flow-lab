# Exercise 0: Example
def print_greeting():
    python_is_fun = True
    if python_is_fun:
        print("Python is fun!")

print_greeting()


# Exercise 1: Vowel or Consonant
def check_letter():
    letter = input("Enter a letter: ")

    if len(letter) != 1 or not letter.isalpha():
        print("Invalid input. Please enter a single alphabet letter.")
        return

    letter = letter.lower()

    if letter in ['a', 'e', 'i', 'o', 'u']:
        print(f"The letter {letter} is a vowel.")
    else:
        print(f"The letter {letter} is a consonant.")

check_letter()


# Exercise 2: Voting Eligibility
def check_voting_eligibility():
    try:
        age = int(input("Please enter your age: "))

        if age < 0:
            print("Invalid age. Age cannot be negative.")
        elif age >= 18:
            print("You are eligible to vote.")
        else:
            print("You are not eligible to vote yet.")

    except ValueError:
        print("Invalid input. Please enter a number.")

check_voting_eligibility()


# Exercise 3: Dog Years
def calculate_dog_years():
    try:
        age = int(input("Input a dog's age: "))

        if age < 0:
            print("Invalid age.")
        elif age <= 2:
            dog_years = age * 10
        else:
            dog_years = 20 + (age - 2) * 7

        print(f"The dog's age in dog years is {dog_years}.")

    except ValueError:
        print("Invalid input. Please enter a number.")

calculate_dog_years()


# Exercise 4: Weather Advice
def weather_advice():
    cold = input("Is it cold? (yes/no): ").lower()
    raining = input("Is it raining? (yes/no): ").lower()

    if cold == "yes" and raining == "yes":
        print("Wear a waterproof coat.")
    elif cold == "yes" and raining == "no":
        print("Wear a warm coat.")
    elif cold == "no" and raining == "yes":
        print("Carry an umbrella.")
    else:
        print("Wear light clothing.")

weather_advice()


# Exercise 5: Determine Season
def determine_season():
    month = input("Enter the month (Jan - Dec): ").capitalize()
    day = int(input("Enter the day: "))

    if (month == "Dec" and day >= 21) or (month in ["Jan", "Feb"]) or (month == "Mar" and day <= 19):
        season = "Winter"
    elif (month == "Mar" and day >= 20) or (month in ["Apr", "May"]) or (month == "Jun" and day <= 20):
        season = "Spring"
    elif (month == "Jun" and day >= 21) or (month in ["Jul", "Aug"]) or (month == "Sep" and day <= 21):
        season = "Summer"
    elif (month == "Sep" and day >= 22) or (month in ["Oct", "Nov"]) or (month == "Dec" and day <= 20):
        season = "Fall"
    else:
        print("Invalid date")
        return

    print(f"{month} {day} is in {season}.")

determine_season()