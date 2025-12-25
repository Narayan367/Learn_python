# question :  Accept an integer and check whether it is an even number or odd.

intNum = int(input("Enter a number here "))
if intNum % 2 == 0:
    print(f"The provided number = {intNum}, is a even number")
else:
    print(f"The provided number = {intNum}, is odd number")