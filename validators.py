from datetime import datetime

def get_integer(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Enter a valid integer.")


def get_nonempty_string(prompt):
    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("Input cannot be empty.")


def get_valid_date(prompt):
    while True:
        date_input = input(prompt)

        try:
            return datetime.strptime(date_input, "%m/%d/%Y").date()
        except ValueError:
            print("Invalid date. Please use MM/DD/YYYY.")

