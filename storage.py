import json

def load_events():
    try:
        with open("events.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def save_events(events):
    with open("events.json", "w") as file:
        return json.dump(events, file, indent=4)