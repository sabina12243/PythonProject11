seasons = ("Winter", "Spring", "Summer", "Autumn")
month = int(input("Enter a month number (1-12): "))
if month == 12 or month == 1 or month == 2:
    print("The season is:", seasons[0])
elif month == 3 or month == 4 or month == 5:
    print("The season is:", seasons[1])
elif month == 6 or month == 7 or month == 8:
    print("The season is:", seasons[2])
elif month == 9 or month == 10 or month == 11:
    print("The season is:", seasons[3])
else:
    print("That is not a valid month number.")