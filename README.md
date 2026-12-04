# UFP0007-M01123966

# Option B – Lab Equipment Loans

# Project Overview

For my UKFP Python project, I chose Option B – Lab Equipment Loans.

The aim of this project is to create a simple system that allows students to borrow and return lab equipment. It will also keep track of how much equipment is available.

# Project Development

# Stage 1 – Project Setup

- Created a private GitHub repository.
- Added a README file.
- Created the main.py Python file.
- Started planning how the loan system should work.

# Stage 2 – Planning the Program

- Decided what equipment the system should include.
- Planned a menu for the user.
- Decided to include options to view, borrow and return equipment.
- Planned to use object-oriented programming.
- Created three classes:
  - Equipment (parent class).
  - Laptop (child class).
  - ArduinoKit (child class).

# Stage 3 – First Version

- Created a system to store equipment and quantities.
- Added a function to display available equipment.
- Added an extension that shows what equipment has been borrowed.
- Used classes to organise equipment information.
# Stage 4 – Creating the Classes

- Created three classes to organise the equipment:

- Equipment: The parent class. It stores the equipment name, quantity and available amount.

- Laptop: A child class that inherits from Equipment and stores the laptop brand.

- ArduinoKit: A child class that inherits from Equipment and stores the kit type.

- The child classes use inheritance to share information and functions from the parent class.

# Stage 5 – Borrowing Equipment

- Added a function to borrow equipment.

- Asked students to enter their names.

- Checked if equipment was available.

- Reduced the available quantity when equipment was borrowed.

- Added borrowed equipment to the loans list.

# Stage 6 – Testing and Debugging
- Testing for any bugs and errors
test1	Borrow a laptop,quantity decreases from 10 to 9	Pass
Test 2	Enter invalid equipment,displays"Equipment not found"	Pass
Test 3	Borrow equipment that is out of stock,display a not in stock message pass
Test 4	Display borrowed equipment,shows the student's name and the borrowed item pass