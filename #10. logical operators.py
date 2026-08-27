# logical operators = evaluate multiple conditions (or, and, not)
#                     or = at least one condition must be True
#                     and = both conditions must be True
#                     not = inverts the condition (not False, not True)

temp = 20
is_raining = True

if temp > 35 or temp < 0 or is_raining:
    print("The outdoor event is canceled")
else:
    print("The outdoor event is still scheduled")

tempe = 20
is_sunny = False

if tempe >= 28 and is_sunny:
    print("It is HOT outside 😓")
    print("It is SUNNY ☀️")
elif tempe <= 0 and is_sunny:
    print("It is cold outside 🥶 ")
    print("It is SUNNY ☀️")
elif 28 > tempe > 0 and is_sunny:
    print("It is warm outside")
    print("It is SUNNY ☀️")

if tempe >= 28 and not is_sunny:
    print("It is HOT outside 😓")
    print("It is CLOUDY 💭")
elif tempe <= 0 and not is_sunny:
    print("It is cold outside 🥶 ")
    print("It is CLOUDY 💭")
elif 28 > tempe > 0 and not is_sunny:
    print("It is warm outside")
    print("It is CLOUDY 💭")






