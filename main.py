from equipment import Equipment
from Laptop import Laptop
from Arduino import ArduinoKit


equipment = {
    "Laptop": Laptop("Laptop", 10, "Dell"),
    "Arduino Kit": ArduinoKit("Arduino Kit", 12, "Basic"),
    "Keyboard": Equipment("Keyboard", 8),
    "Mouse": Equipment("Mouse", 15),
    "Monitor": Equipment("Monitor", 10),
    "Headphones": Equipment("Headphones", 12)
}

loans = []


def show_equipment():
    print("\nAvailable Computer Lab Equipment")
    for item in equipment:
        equipment[item].show_equipment()


def show_loans():
    print("\nBorrowed Equipment")
    for loan in loans:
        print(f"{loan['student']} - {loan['item']}")

    if len(loans) == 0:
        print("No equipment borrowed")


def borrow_equipment():
    show_equipment()
    student = input("\nEnter your name: ").strip()
    item_name = input("Enter equipment name to borrow: ").strip()

    if not student or not item_name:
        print("Name and equipment name cannot be empty.")
        return

    matched_key = next((key for key in equipment if key.lower() == item_name.lower()), None)
    if matched_key is None:
        print("Equipment not found.")
        return

    if equipment[matched_key].borrow():
        loans.append({"student": student, "item": matched_key})
        print(f"{student} has borrowed {matched_key}.")
    else:
        print(f"Sorry, {matched_key} is currently out of stock.")


def return_equipment():
    student = input("\nEnter your name: ").strip()
    item_name = input("Enter equipment name to return: ").strip()

    for index, loan in enumerate(loans):
        if loan["student"].lower() == student.lower() and loan["item"].lower() == item_name.lower():
            if equipment[loan["item"]].return_item():
                loans.pop(index)
                print(f"{student} has returned {loan['item']}.")
                return

    print("No matching borrowed record found for that student and item.")


def menu():
    while True:
        print("\n--- Lab Equipment Loan System ---")
        print("1. View available equipment")
        print("2. View borrowed equipment")
        print("3. Borrow equipment")
        print("4. Return equipment")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            show_equipment()
        elif choice == "2":
            show_loans()
        elif choice == "3":
            borrow_equipment()
        elif choice == "4":
            return_equipment()
        elif choice == "5":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    menu()