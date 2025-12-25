# question : Accept name and age from the user. Check if the user is a valid voter or not.Ex- “hello shery you are a valid voter

name = input("Enter you name:")
age = int(input("Enter your age:"))

if age>=18:
    print(f"Congratulations {name} you are a valid voter")

else:
    print(f"Sorry {name}, you are not a valid voter")
