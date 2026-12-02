name = input("Enter your real name, Agent:")
gadget = input("Enter your favourate gadget:")

agent_number = 5
speed_rating = 2.5
mission_count = 13
height_m = 2.75
is_active = True

print(type(name))
print(type(gadget))
print(type(agent_number))
print(type(speed_rating))
print(type(mission_count))
print(type(height_m))
print(type(is_active))

agent_number_text = str(agent_number)
mission_count_text = str(mission_count)
speed_rating_text = str(speed_rating)
status_text = str(is_active)

print(type(agent_number_text))
print(type(mission_count_text))
print(type(speed_rating_text))
print(type(status_text))

first_three = name[0:3]
last_letter = name[-1]
code_name =first_three + last_letter
print("First 3 letters of name:", first_three)
print("Last letter of name:", last_letter)
print("Secret Code Name:", code_name)

reversed_gadget = gadget[::-1]
print("Reversed Gadget Name:", reversed_gadget)

badge_line_1 = "AGENT " + code_name.upper()
badge_line_2 = "ID: " + agent_number_text + " | MISSIONS: " + mission_count_text
badge_line_3 = "SPEED: " + speed_rating_text + " | ACTIVE: " + status_text
badge_line_4 = "SECRET GADGET CODE: " + reversed_gadget.upper()

print("")
print("===== SECRET AGENT BADGE =====")
print(badge_line_1)
print(badge_line_2)
print(badge_line_3)
print(badge_line_4)
print("===============================")
