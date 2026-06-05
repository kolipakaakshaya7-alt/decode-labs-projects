total = 0

print("=== Expense Tracker ===")
print("Enter amounts. Type 'quit' to stop.\n")

while True:
    entry = input("Enter expense: ")
    
    if entry == 'quit':
        break
    
    try:
        expense = int(entry)
        total += expense
        print(f"Added! Running Total: ₹{total}")
    except ValueError:
        print("Invalid! Enter a number only.")

print(f"\n💰 Final Total Spent: ₹{total}")