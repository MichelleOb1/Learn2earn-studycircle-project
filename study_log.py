# Day 18: Module 3 Checkpoint - In-Memory Study Log

sessions = []
choice = ""

while choice != "exit":
    print("\n--- Study Log Menu ---")
    print("Type 'Add' to log study minutes")
    print("Type 'List' to view all sessions")
    print("Type 'Total' to view total minutes")
    print("Type 'Exit' to quit")

    choice = input("Enter command: ").strip().lower()

    if choice == "add":
        raw_minutes = input("Enter study duration in minutes: ").strip()
        if raw_minutes.isdigit() and int(raw_minutes) > 0:
            sessions.append(int(raw_minutes))
            print(f"-> Added {raw_minutes} minutes.")
        else:
            print("-> Invalid duration. Please enter a positive whole number.")

    elif choice == "list":
        if len(sessions) == 0:
            print("-> No study sessions logged yet.")
        else:
            print("-> Logged Sessions:")
            for index, minutes in enumerate(sessions, start=1):
                print(f"   {index}. {minutes} mins")

    elif choice == "total":
        print(f"-> Total Study Minutes: {sum(sessions)}")

    elif choice == "exit":
        print("-> Exiting Study Log. Goodbye!")

    else:
        print("-> Unknown command. Please choose Add, List, Total, or Exit.")
