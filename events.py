from datetime import datetime, date
from validators import get_integer, get_nonempty_string, get_valid_date
from storage import save_events
from tabulate import tabulate

def calculate_days_remaining(event_date, today):
    return (event_date - today).days

def get_event_status(days_remaining):
    if days_remaining > 0:
        return "Upcoming"
    elif days_remaining == 0:
        return "Today"
    else:
        return "Past Event"


def create_event(events):
    event = {
        "id": max((event["id"] for event in events), default=0) + 1,
        "name": get_nonempty_string("Enter event name: "),
        "date": get_valid_date("Enter event date (MM/DD/YYYY): ").isoformat(),
        "location": get_nonempty_string("Enter location: "),
        "created_at": datetime.now().isoformat(timespec="seconds")
    }

    events.append(event)
    save_events(events)

    print(f'\nEvent {event["id"]} created successfully!')

def view_events(events, title="All Events"):
    if not events:
        print("No events available.")
        return

    rows = []
    today = datetime.now().date()

    for event in events:
        event_date = date.fromisoformat(event["date"])
        days_remaining = calculate_days_remaining(event_date, today)
        status = get_event_status(days_remaining)

        row = {
            "ID": event["id"],
            "Event": event["name"],
            "Date": event_date.strftime("%b %d, %Y"),
            "Days Left": days_remaining,
            "Status": status
        }
        
        rows.append(row)
    
    print(f"\n========== {title} ==========")
    print(tabulate(rows, headers="keys", tablefmt="grid"))

def view_upcoming_events(events):
    upcoming_events = []
    today = datetime.now().date()

    for event in events:
        event_date = date.fromisoformat(event["date"])
        days_remaining = calculate_days_remaining(event_date, today)

        if days_remaining >= 0:
            upcoming_events.append(event)
    
    if not upcoming_events:
        print("No upcoming events.")
        return
    
    upcoming_events.sort(key=lambda event: event["date"])

    view_events(upcoming_events, "Upcoming Events")

def delete_event(events):
    if not events:
        print("No events available to delete.")
        return

    while True:
        target_id = get_integer("Enter event ID to delete: ")

        for event in events:
            if target_id == event["id"]:
                events.remove(event)
                save_events(events)
                print(f"Event #{target_id} deleted successfully!") 
                return
        
        print(f"Event #{target_id} does not exist. Please try again.")

def view_stats(events):
    total = len(events)
    upcoming_count = 0
    today_count = 0
    past_count = 0
    upcoming_events = []

    today = datetime.now().date()

    for event in events:
        event_date = date.fromisoformat(event["date"])
        days_remaining = calculate_days_remaining(event_date, today)

        if days_remaining > 0:
            upcoming_count += 1
        elif days_remaining == 0:
            today_count += 1
        else:
            past_count += 1

        if days_remaining >= 0:
            upcoming_events.append(event)
    upcoming_events.sort(key=lambda event: event["date"])  

    if upcoming_events:
        next_event = upcoming_events[0]
        next_date = date.fromisoformat(next_event["date"])
        formatted_date = next_date.strftime("%b %d, %Y")
        next_event_info = f"{next_event['name']} ({formatted_date})"
    else:
        next_event_info = "None scheduled"

    # Print statistics
    print("\n========== Event Statistics ==========")
    print(f"Total events: {total}")
    print(f"Upcoming events: {upcoming_count}")
    print(f"Today's events: {today_count}")
    print(f"Past events: {past_count}")
    print(f"Next event: {next_event_info}")
    