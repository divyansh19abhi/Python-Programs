a = [10, 20, 5, 40, 30]

largest = second = None

for n in a:
    if largest is None or n > largest:
        second = largest
        largest = n
    elif n != largest and (second is None or n > second):
        second = n

print("Second largest:", second)