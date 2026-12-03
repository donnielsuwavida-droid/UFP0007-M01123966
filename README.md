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

# Stage 6 – Returning Equipment

- Added a function to return equipment.

- Asked students to enter their names.

- Checked if the student had borrowed the equipment.

- Increased the available quantity when equipment was returned.

- Removed the returned equipment from the loans list.

# How to Run the Program

- Open the project in Visual Studio Code.

- Open the main.py file.

- Run the program using Python.

- Follow the instructions displayed in the terminal.