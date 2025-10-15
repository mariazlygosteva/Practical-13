def date(date_time_str: str) -> None:
    date_part, time_part = date_time_str.split()
    month, day, year = map(int, date_part.split('/'))
    hour, minute, second = map(int, time_part.split(':'))

    days_in_month = [31, 29 if (year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)) else 28,
                     31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

    if not (1 <= month <= 12 and 1 <= day <= days_in_month[month - 1] and
            0 <= year <= 9999 and 0 <= hour <= 23 and
            0 <= minute <= 59 and 0 <= second <= 59):
        return
    period = 'PM' if hour >= 12 else 'AM'
    hour_12 = hour % 12 or 12

    print(day, month, year % 100, hour_12, minute, second, period, sep='.')