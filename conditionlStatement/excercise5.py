#Accept a year and check if it a leap year or not

year = int(input("Enter any year to check whether or not it's a leap year:"))

if (year % 400 == 0) or ( year % 4 == 0 and year % 100 != 0):
    print(f"The provided year {year} is a leap year")


