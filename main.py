from pyscript import display

registration = input("Are you done with the registration?")
if registration == "Yes":
    
    clearance = input("Did you have clearance from the clinic?")
    if clearance == "Yes":
        grade = int(input("What is your grade level?")) 

        if grade == 7:
            section = input("What is your section?")       
            if section == "Emerald":
                print("Welcome to Green Hornets!")
            elif section == "Ruby":
                print("Welcome to Yellow Tigers!")
            else:
                print("Please input a valid section")

        elif grade == 8:
            section = input("What is your section?")
            if section == "Emerald":
                print("Welcome to Red Bulldogs!")
            elif section == "Ruby":
                print("Welcome to Blue Hornets!")
            else:
                print("Please input a valid section")

        elif grade == 9:
            section = input("What is your section?")
            if section == "Emerald":
                print("Welcome to Red Bulldogs!")
            elif section == "Ruby":
                print("Welcome to Blue Hornets!")
            else:
                print("Please input a valid section")

        elif grade == 10:
            section = input("What is your section?")
            if section == "Emerald":
                print("Welcome to Green Hornets!")
            elif section == "Ruby":
                print("Welcome to Yellow Tigers!")
            else:
                print("Please input a valid section")

    else:
        print("Please secure a clinic clearance")

else:
    print("Please register first.")