# Sessions 
# Bookings
# Exit

def session_eligibility():
    pass

def membership_criteria():
    pass

def exit():
    pass

balance = 0
is_running = True

while is_running:
    print("\n Membership Session Portal \n")
    
    print("1. Check session eligibility")
    print("2. View membership criteria")
    print("3. Exit")

    choice = input("Please select an option in the menu (1-3): ")
            
    if choice == '1':
        session_eligibility()

    elif choice == '2':
        membership_criteria()

    elif choice == '3':
        is_running = False

    else:
        print("Invalid option. Please enter an option 1-3.")

print("Thank-you. Exiting the portal!")