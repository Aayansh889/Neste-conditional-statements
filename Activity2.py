uc=int(input("Enter units consumed:"))
if uc<50:
    print("C=", (uc*2.6)+25)
elif 50<uc<100:
    print("C=",(uc*3.25)+35)
elif 100<uc<200:
    print("C=",(uc*5.26)+45)
else:
    print("C=",(uc*8.45)+75)