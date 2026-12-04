name = input("Member name :")
club = input("Club name   :")

member_number = 8

print("Member number:", member_number, "->type", type(member_number))

points = 9.5

print("Points       :", points, "->type", type(points))

Active = True

print("Active       :", Active, "->type", type(Active))

Badge_code = name[0:3] +club[-1:] + str(member_number)
print("Badge code   :", Badge_code)

print("======CLUB BADGE=======")

print("Member: ", name)
print("Club: ", club)
print("Code: ", Badge_code)
print("Points: ", points)
print("Active: ", Active)