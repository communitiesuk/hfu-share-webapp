from datetime import date


def age_today(date_of_birth: date) -> int:
    # Ages are derived from today's date, so tests compute them, not hardcode.
    today = date.today()
    had_birthday = (today.month, today.day) >= (date_of_birth.month, date_of_birth.day)
    return today.year - date_of_birth.year - (0 if had_birthday else 1)
