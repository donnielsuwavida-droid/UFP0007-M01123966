
# Equipment dictionary
equipment = {
    "Laptop": 10,
    "Arduino Kit": 12,
    "Keyboard": 8,
    "Mouse": 15,
    "Monitor": 10,
    "Headphones": 12
}

# List for borrowed equipment
loans = []


# Show available equipment
def show_equipment():
    print("\nAvailable Computer Lab Equipment")

    for item in equipment:
        print(item, "-", equipment[item], "available")


# Show borrowed equipment
def show_loans():
    print("\nBorrowed Equipment")

    for loan in loans:
        print(loan)

    if len(loans) == 0:
        print("No equipment borrowed")


# Test the functions
show_equipment()
show_loans()
