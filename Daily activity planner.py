homework_time = int(input("Homework time in minutes:"))
int(homework_time)

if homework_time > 60:
    print("That is a long homework session")
    plan = "start homework now"
else:
    print("That is a short homework session")
    plan = "Finish homework quickly"

free_time = input("is there free time after homework session? (yes/no):")

if free_time == "yes":
    print("Reminder : Pick a hobby for your free time!")

print("")
print("===========DAILY ACTIVITY PLANNER============")
print("Homework minutes: ", homework_time)
print("Plan: ", plan)
print("Free time: ", free_time)