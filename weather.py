temperature = int(input("Enter today's temperature in Celsius: "))

if temperature < 20:
    outfit ="jacket"
    print("It is cold today.")
    print("Wear a", outfit)
else:
    outfit = "t-shirt"
    print("Wear a", outfit)

is_raining = input("Is it raining today? (yes/no): ")

if is_raining =="yes":
    print("Bring an umbrella!")

wind_speed = int(input("Enter the wind speed in km/hr: "))

if wind_speed > 30:
    needs_windbreaker = "yes"
    print("It is windy today .")
    print("\nWear a windbreaker over your", outfit)
else:
    needs_windbreaker ="no"
    print("It is calm today .")
    print("No windbreaker needed over your", outfit)
