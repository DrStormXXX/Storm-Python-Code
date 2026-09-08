import random 

while True:         #Loop
    choice = input("Roll the dice? (y/n): ").lower()    #Ask: roll the  dice?
    if choice == "y":       #If user enters y
        die1=random.randint(1,6)      #   Generate 2 random numbers
        die2=random.randint(1,6)
        print(f"{die1},{die2}")      #   Print them
    elif choice == "n":      #If user enters n
        print("Thank you")      #   Print thank you message
        break       #   Terminate
    else:
        print("Invalid choice")         #   Print invalid choice
 