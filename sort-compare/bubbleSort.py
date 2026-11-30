import time

def bubble_sort(data, drawData, timeTick):
    # iterate to compare 2 values with each other
    for _ in range(len(data) - 1):
        for j in range(len(data) - 1):
            # when value greater than one being compared with
            # value not in correct position
            if data[j] > data[j+1]:
                # swap place of value to put value in correct order
                data[j+1], data[j+1] = data[j+1], data[j]
                # green bars sorted red vars unsorted
                drawData(data, ["green" if x==j or x == j+1 else "red" for x in range(len(data))])
                time.sleep(timeTick)
    drawData(data, ["green" for x in range(len(data))])