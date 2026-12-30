from storage import load_events
from events import (
    create_event,
    view_events,
    view_upcoming_events,
    delete_event,
    view_stats
)

def display_menu():
    print("\n========= Chapter Event Manager ==========\n")
    print("1. Create event")
    print("2. View all events")
    print("3. View upcoming events")
    print("4. Delete event")
    print("5. View statistics")
    print("6. Exit")

def main():
    events = load_events()
    
    while True:
        display_menu()
        choice = input("\nEnter choice: ").strip()

        if choice == "1":
            create_event(events)
        elif choice == "2":
            view_events(events)
        elif choice == "3":
            view_upcoming_events(events)
        elif choice == "4":
            delete_event(events)
        elif choice == "5":
            view_stats(events)
        elif choice == "6":
            print("Thank you for using Chapter Event Manager!")
            break
        else:
            print("Invalid choice. Please enter 1-6.")

if __name__ == "__main__":
    main()