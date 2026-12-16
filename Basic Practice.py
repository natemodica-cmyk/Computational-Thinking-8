import time

reps = 0
b = 100000

for i in range(b):
    reps += 1
    print(f"{reps}")
    time.sleep(0.001)