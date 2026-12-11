def add_tax(fare: int) -> int:
    return fare + 100 

print("Total:", add_tax(900))


def add_tax1(fare: int) -> int:
    fare += 100

print("Total:", add_tax1(900))



def add_booking_fare(fare: int) -> int:
    total: int = fare + 150

    return total

fare = add_booking_fare(2400)
print("Total:", fare)