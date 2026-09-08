# A simple terminal-based Expense Tracker '
# This program tracks expenses using a Python List and a main loop 

# Create empty list to store all expenses
expenses = []

def show_menu():
  print("\n--- EXPENSE TRACKER MENU ---")
  print("1. Add an Expense")
  print("2. View All Expenses")
  print("3. Add All Expenses")
  print("4. Exit Program")

# Start and infinite loop that keeps running until the user chooses to exit
while True:
  show_menu()

  # Get the users choice
  choice = input("\nChoose an option (1-4): ")

  #Option 1: Add a new expense 
  if choice == "1":
    name = input("Enter expense name (e.g.,Groceries): ")
    amount = float(input("Enter amount spent ($): "))

    #Save the expense details as a small dictionary pair
    expense_item = {"name": name, "amount": amount}
    expenses.append(expense_item)
    print(f"Success! Added {name} : ${amount:.2f}")
  
  # Option 2: View all stored expenses 
  elif choice == "2":
    if len(expenses) == 0:
      print("\nYour expense list is empty!")
    else:
      print("\n---CURRENT EXPENSES ---")
      for item in expenses:
        print(f" - {item['name']}: ${item['amount']:.2f}")

  # Option 3: Calculate and show the sum of all expenses 
  elif choice == "3":
    total = 0
    for item in expenses:
      total = total + item['amount']
    print(f"\nTotal Money Spent: $ {total:.2f}")

  # Option 4: Stop the loop and close the program 
  elif choice == "4":
    print("\nThank you for using the Expense Tracker! Goodbye.")
    break

  # Handle incorrect menu choices smoothly
  else:
    print("Invalid choice. Please pick a number from 1 to 4.")
