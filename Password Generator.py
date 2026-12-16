import time
import random

length = int(input("Enter Password Length: "))
print()
for i in length:
    character = random.choice("Num", "Lower", "Upper", "Other")

    if character == "Num":
        random.choice("0", "1", "2", "3", "4", "5", "6", "7", "8", "9")