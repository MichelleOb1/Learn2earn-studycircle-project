# Day 16: While Loop Menu with Clean Exit

choice = ""
total_minutes = 0  # Starts at 0 and updates dynamically

while choice != "exit":
    print("\n--- Study Tracker Menu ---")
    print("1. Log a 30-minute study session")
    print("2. View total minutes")
    print("Type 'exit' to quit")

    choice = input("Enter your choice: ").strip().lower()

    if choice == "1":
        total_minutes += 30
        print("-> Great! 30-minute session logged.")
    elif choice == "2":
        print(f"-> You have studied {total_minutes} minutes so far.")
    elif choice == "exit":
        print("-> Goodbye! Exiting menu...")
    else:
        print("-> Invalid option. Please enter 1, 2, or 'exit'.")

