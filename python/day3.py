# Task:1 *Temperature Data Logger*

# * Ask the user to enter temperature readings for a week (7 days).
# * Store them in a list.

# *Write a function analyze_temperature(data) that:*

# * Calculates average, highest, and lowest temperature.
# * Prints days with temperature above average.
# * Saves all readings and results to temperature_log.txt.

# *Add exception handling to:*

# * Handle non-numeric input.
# * Handle file write errors.
# ----------------------------------------------------------------------------------

# temperature = []

# def analyze_temperature(data):
#     for i in range(0,7):
#         try:
#             temp = float(input(f" The temperature of {i+1} day :"))
#             temperature.append(temp)
#         except ValueError:
#             print("Invalid input! Please enter a numeric value.")
#             return

#     average_temperature = sum(temperature)/len(temperature)
#     print(f"Average Temperature: {average_temperature}")
#     print("Highest temperature:", max(temperature))
#     print("Lowest temperature:", min(temperature))

#     print("Days with temperature above average:")
#     for temp in temperature:
#         if temp > average_temperature:
#             print(f"Day {i+1}: {temp}")

#     try:
#         with open("temperature_log.txt", "w") as file:
#             for temp in temperature:
#                 file.write(f"Day {i+1}: {temp}\n")
#             file.write(f"Average Temperature: {average_temperature}\n")
#             file.write(f"Highest Temperature: {max(temperature)}\n")
#             file.write(f"Lowest Temperature: {min(temperature)}\n")
#     except IOError:
#         print("File write error occurred.")
# analyze_temperature(temperature)







# Task2: *Simple ATM Program*

# Start with a default balance (for example ₹10,000).
# *Show a menu with 4 options:*
# 1. Deposit Money  
# 2. Withdraw Money  
# 3. Check Balance  
# 4. Exit
# Use a while loop so the menu runs again until the user chooses Exit.

# *Use functions for each task:*
# * deposit(balance)
# * withdraw(balance)
# * check_balance(balance)

# *If the user tries to withdraw more money than they have, show a message:*
# * "Not enough balance!"
# Use try-except to handle errors if the user enters letters instead of numbers.

# balance = 10000
# def deposit(b):
#     try:
#         amount = float(input("Enter amount to deposit: "))
#         b += amount
#         print(f"{amount} deposited. New balance: ₹{b}")
#         return b
#     except ValueError:
#         print("Invalid input! Please enter a number.")
# def withdraw(balance):
#     amount = float(input("Enter amount to withdraw: "))
#     if amount > balance:
#         print("Not enough balance!")
#     else:
#         balance -= amount
#         print(f"{amount} withdrawn. New balance: ₹{balance}")
#     return balance
# def check_balance(balance):
#     print(f"Current balance: ₹{balance}")
#     balance = 10000
# while True:
#     print("\nATM Menu:")
#     print("1. Deposit Money")
#     print("2. Withdraw Money")
#     print("3. Check Balance")
#     print("4. Exit")
#     choice = input("Choose an option (1-4): ")
#     if choice == '1':
#         balance = deposit(balance)
#     elif choice == '2':
#         balance = withdraw(balance)
#     elif choice == '3': 
#         check_balance(balance)
#     elif choice == '4':
#         print("Exiting ATM. Thank you!")
#         break
#     else:
#         print("Invalid choice! Please select a valid option.")
            
        
        # ----------------------------------------------------------------------------------

# Task3: *Product Inventory Manager*

# Create an empty list called products.
# *Ask the user to choose from the following menu:*
# 1. Add new product  
# 2. Update product quantity  
# 3. Show all products  
# 4. Save products to file  
# 5. Exit
# *When adding a product:*
# * Ask for product name, price, and quantity.
# *Store each product as a dictionary, for example:*
# {"name": "Pen", "price": 10, "quantity": 100}
# * Add it to the list.

# *When updating quantity:*
# * Ask for the product name and new quantity.
# * Find the product in the list and update it.

# *When showing all products:*
# * Print each product in a neat format.
# * Save all products to a file named inventory.txt.
# * Handle invalid inputs (like text instead of numbers) with try-except.
# products = []
# def add_product():
#     try:
#         name = input("Enter product name: ")
#         price = float(input("Enter product price: "))
#         quantity = int(input("Enter product quantity: "))
#         product = {"name": name, "price": price, "quantity": quantity}
#         products.append(product)
#         print(f"Product {name} added successfully.")
#     except ValueError:
#         print("Invalid input! Price must be a number and quantity must be an integer.")
# def update_quantity():
#     name = input("Enter product name to update: ")
#     for product in products:
#         if product["name"] == name:
#             try:
#                 new_quantity = int(input("Enter new quantity: "))
#                 product["quantity"] = new_quantity
#                 print(f"Quantity for {name} updated to {new_quantity}.")
#             except ValueError:
#                 print("Invalid input! Quantity must be an integer.")
#             break
#     else:
#         print(f"Product {name} not found.")
# def show_products():
#     if not products:
#             print("No products in inventory.")
#     else:
#         for product in products:
#             print(f"Name: {product['name']}, Price: ₹{product['price']}, Quantity: {product['quantity']}")

# def save_file():
#     try:
#         with open("inventory.txt", "w") as file:
#             for product in products:
#                 file.write(f"product name:{product['name']},{product['price']},{product['quantity']}\n")
#         print("Products saved to inventory.txt.")
#     except IOError:
#         print("Error saving to file.")
# while True: 
#     print("\nProduct Inventory Menu:")
#     print("1. Add new product")
#     print("2. Update product quantity")
#     print("3. Show all products")
#     print("4. Save products to file")
#     print("5. Exit")
#     choice = input("Choose an option (1-5): ")
#     if choice == '1':
#         add_product()
#     elif choice == '2':
#         update_quantity()
#     elif choice == '3':
#         show_products()    
#     elif choice == '4':
#         save_file()        
#     elif choice == '5':
#         print("Exiting Inventory Manager. Goodbye!")
#         break
#     else:
#         print("Invalid choice! Please select a valid option.")

# *Task 4: Student Grade Tracker*
# * Create an empty list called students.
# * Show a menu to the user:

# 1. Add new student
# 2. Update student grade
# 3. Show all students
# 4. Save students to file
# 5. Exit
# When adding a student:
# Ask for student name and grade (out of 100).
# Store each student as a dictionary, for example:
# {"name": "Alice", "grade": 85}


# Add it to the students list.
# When updating a student grade:
# Ask for the student’s name.
# Ask for the new grade.
# Find that student and update their grade.
# When showing all students:
# Print all students neatly (like: Name: Alice | Grade: 85).
# Also save all data to a file named grades.txt.

# Handle errors:
# If user enters text instead of numbers, handle it using try-except.
# If student not found during update, show “Student not found.”

students =[]
def add_student():
    try:
        name = input("Enter student name: ")
        grade = int(input("Enter student grade (out of 100): "))
        student = {"name": name, "grade": grade}
        students.append(student)
        print(f"Student {name}'s detail added succesfully")
    except ValueError:
        print("Invalid input!")
def update_student_grade():
    Name = input("Enter Student name:")
    for s in students:
        if s["name"]== Name:
            try:
                new_grade = int(input("Enter new grade"))
                s["grade"] = new_grade
                print(f"new grade {new_grade} updated successfully")
            except ValueError:
                print("please choose the numerical value")
    else:
        print("Student name is not found")
def show_details():
    if not students:
        print("There is no details")
    else:
        for s in students:
            print(f"Name:{s["name"]}, grade:{s["grade"]}")
def save_file():
    try:
        with open("grades.txt", "w") as file:
            for s in students:
                file.write(f"Name:{s["name"]}, grade:{s["grade"]} \n")
    except IOError:
        print("Invalid")

while True: 
    print("\n Student Grade Tracker:")
    print("1. Add new student")
    print("2. Update student grade")
    print("3. Show all students")
    print("4. Save students to file")
    print("5. Exit")
    choice = input("Choose an option (1-5): ")
    if choice == '1':
       add_student()
    elif choice == '2':
        update_student_grade()
    elif choice == '3':
       show_details()
    elif choice == '4':
        save_file()   
    elif choice == '5':
        print("Exiting Student grade tracker. Goodbye!")
        break
    else:
        print("Invalid choice! Please select a valid option.")
