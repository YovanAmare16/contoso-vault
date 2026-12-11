def count_letters(message: str) -> int:
    
    letters: int = 0

    for i in message:
        if "a" <= i <= "z" or "A" <= i <= "Z":
            letters += 1

    return letters

message: str = input("Message: ")
print(f"Letters: {count_letters(message)}")
