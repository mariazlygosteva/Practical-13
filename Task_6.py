def length(message: str) -> str:
    if len(message) < 160:
        return message
    else:
        return message[:160]

x = input()
print(length(x))