print("Select a Ride: ")
print("Option 1: Bike ")
print("Option 2: Car ")

choice=int(input("Enter your choice: "))

if choice==1:
    print("You have selected bike")
    print("Select which bike:")
    print("Option 1: Scooty")
    print("Option 2: Motorcycle")
    choice2=int(input("Enter your choice: "))
    if choice2==1:
        print("You have selected Scooty, \n Cost=$15")
    elif choice2==2:
        print("You have selected Motorcycle, \n Cost=$20")
    else:
        print("Not an option")
elif choice==2:
    print("You have selected Car")
    print("Select which Car")
    print("Option 1: Terrano")
    print("Option 2: Hycross")
    choice3=int(input("Enter your choice: "))
    if choice3==1:
        print("You have selected Terrano, \n Cost=$25")
    elif choice3==2:
        print("You have selected Hycross, \n Cost=$30")
    else:
        print("Not an option")
else:
    print("Not an option")