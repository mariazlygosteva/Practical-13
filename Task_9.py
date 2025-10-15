def seconds(date_time: str) -> int | None:
    date_part, time_part = date_time.split()
    month, day, year = map(int, date_part.split('/'))
    hour, minute, second = map(int, time_part.split(':'))

    days_in_month = [31, 29 if (year % 4 == 0 and (year % 100 != 0 or year % 400 == 0
        )) else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

    if not (1 <= month <= 12 and 1 <= day <= days_in_month[
        month - 1] and year >= 0 and 0 <= hour <= 23 and 0 <= minute <= 59 and 0 <= second <= 59):
        return None

    total_days = sum(days_in_month[:month - 1]) + day - 1
    return total_days * 86400 + hour * 3600 + minute * 60 + second

date_time_input = input()
result = seconds(date_time_input)
print(result)