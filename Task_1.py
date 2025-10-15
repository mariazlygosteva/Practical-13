def text(x: str) -> None:
    v, c = 'аеёиоуыэюя', 'бвгджзйклмнпрстфхцчшщ'
    s = [sum(i in y for i in x.lower()) for y in (v, c)]
    print(s[0], s[1])
