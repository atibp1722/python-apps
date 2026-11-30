import time

def bubble_sort(data, drawData, timeTick):
    # iterate to compare 2 values with each other
    n = len(data)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            # when value greater than one being compared with
            # value not in correct position
            if data[j] > data[j+1]:
                # swap place of value to put value in correct order
                data[j], data[j+1] = data[j+1], data[j]
                # green bars sorted red vars unsorted
                drawData(data, ["green" if x==j or x == j+1 else "red" for x in range(n)])
                time.sleep(timeTick)
    drawData(data, ["green" for _ in range(n)])