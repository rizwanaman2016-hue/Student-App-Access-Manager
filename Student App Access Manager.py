
print("by Rizwan")
print("====================================")
print("Student App Access Manager")
print("====================================")
print("Welcome to the Student App Access Manager.")
print("This application manages what students can access.")

CAMERA = 1
MICROPHONE = 2
STORAGE = 4

student_age = int(input("Enter the student's age: "))

if 1 <= student_age <= 3:
    approved_apps = ["abc learning"]
    
elif 4 <= student_age <= 6:
    approved_apps = ["abc learning", "drawing"]
    
elif 7 <= student_age <= 9:
    approved_apps = ["scratch", "khan academy kids", "minecraft"]
    
elif 10 <= student_age <= 12:
    approved_apps = ["code.org", "scratch", "minecraft"]
    
elif 13 <= student_age <= 15:
    approved_apps = ["coding apps", "research tools", "school apps"]
    
elif 16 <= student_age <= 17:
    approved_apps = ["coding apps", "research tools", "school apps", "social platforms"]
    
elif 18 <= student_age <= 100:
    approved_apps = ["all apps"]

else:
    approved_apps = []

print("\nApproved apps:", approved_apps)

requested = input("Enter the app you want to access: ").lower()

if requested in approved_apps or "all apps" in approved_apps:
    print("ACCESS GRANTED!")
    print("You can access", requested)
else:
    print("ACCESS DENIED!")
    print("This app is not approved for your age.")
input("Press Enter to exit...")