# A function that calculates the number of days between a given date and the current date.
from datetime import datetime


def get_days_from_today(date_str: str) -> int | None:
    try:
        specified_date = datetime.strptime(date_str, "%Y-%m-%d")
    except Exception as e:
        print(f"Error: {e}, please enter date in next format: YYYY-MM-DD")
        return None
    else:
        current_date = datetime.today()
        days_difference = current_date - specified_date
        return days_difference.days # Різниця між датами в днях


print(get_days_from_today("25-12-12"))
print(get_days_from_today("2026-12-12"))
print(get_days_from_today("2027-06-12")) 