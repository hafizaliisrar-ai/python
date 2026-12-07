city = input("Enter your city name:")
temp = float(input("Enter the temperature in Celsius:"))

if temp >40:
    print("It's extremely hot in", city, "with a temperature of", temp, "°C.")

if temp > 30:
    print("It's hot in", city, "with a temperature of", temp, "°C.")
else:
    print("It's not hot in", city, "with a temperature of", temp, "°C.")


if temp >35:
    print("It's very hot in", city, "with a temperature of", temp, "°C.")
elif temp >25:
    print("It's warm in", city, "with a temperature of", temp, "°C.")
elif temp >15:
    print("It's mild in", city, "with a temperature of", temp, "°C.")
else:
    print("It's cold in", city, "with a temperature of", temp, "°C.")


import  datetime
import calendar

now = datetime.datetime.now()
print("City:", city)
print("Current Date and Time:" ,now)

print(calendar. calendar(now.year))
