import keyword

person_name=input("Enter your name:")
goal_name=input("Enter one skill you want to get better on:")
target_month=input("Enter the month you want to want to reach by:")

daily_minutes= 30

#HEADING
print("\nMY PERSONAL GOAL PLAN\n")

print("Name:", person_name)
print("Daily practice:", daily_minutes, "minutes")
print("Goal:", goal_name)
print("Target month:", target_month)

print("\nStatus:", end=" ")
print("Not started")
print("Reminder:", end="-")
print("Practise every day")

print("\nIn one sentence:")
print(person_name, "plans to work on", goal_name, "for", daily_minutes, "minutes every day until", target_month)

print("\nWords Python has reserved for itself")
print(keyword.kwlist)