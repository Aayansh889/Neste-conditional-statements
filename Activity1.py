attendance=int(input("Enter your attendance: "))
medical=input(" Do you have medical certicificate,if yes then enter Y if no then enter N: ")

if attendance<75:
    if medical=="Y":
        print("You are allowed for Exam")
    else:
        print("Your permission is denied")
else:
    ("You are allowed for Exam")