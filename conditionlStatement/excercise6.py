"""If- elif ladder:
take the input of temperature in celsius
Below 0°C → "Freezing Cold
0°C to 10°C → "Very Cold
10°C to 20°C → "Cold
20°C to 30°C → "Pleasant
30°C to 40°C → "Hot
Above 40°C → "Very Hot "
"""

temp = float(input("Please, enter the temperature in celsius:"))
if temp < 0:
    print("Freazing cold")
elif (temp<=0) and (temp <=10):
    print("Very Cold")
elif (temp >10) and (temp <=20):
     print("Cold")
elif(temp>20) and (temp <=30):
    print("pleasant")
elif(temp>30) and (temp <=40):
    print("Hot")
elif temp>40:
    print("Very Hot")



