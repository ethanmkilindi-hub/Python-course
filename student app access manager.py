CAMERA = 1
MICROPHONE = 2
STORAGE = 4

approved_apps = ["coding app", "math app", "reading app", "science app"]
restricted_apps = ["gaming app", "shopping app", "social media app"]

requested_app = input("Enter the app you want to access: ").lower()

print("\n--- Identity Operator Check ---")
student_age = 11
if type(student_age) is int:
    print("The student age is stored as a number.")

if type(student_age) is not str:
    print("The student age is not stored as text.")

print("\n--- Membership Operator Check ---")

if requested_app  in approved_apps:
    print("<app> is an approved student app.")

if requested_app not in approved_apps:
    print("Access denied because the app is restricted.")

print("\n--- App Permission Settings ---")
student_permissions = CAMERA | MICROPHONE

if student_permissions & CAMERA != 0:
    print("Camera permission: Enabled")

if student_permissions & MICROPHONE is not 0:
    print("Microphone permission: Enabled")

if student_permissions & STORAGE != 0:
    print("Storage permission: Enabled")
else:
    print("Storage permission: Disabled")


print("\n--- Bit Shift Demonstration ---")
print("Camera bit:", bin(CAMERA))
print ("After left shift:", bin(CAMERA << 1))
print("Storage bit:", bin(STORAGE))
print("After right shift:", bin(STORAGE << 1))

print("\n--- Final Access Result ---")
if requested_app  in approved_apps  not in restricted_apps:
    print("Access granted to <app>")
else:
    print("Access denied to <app>")