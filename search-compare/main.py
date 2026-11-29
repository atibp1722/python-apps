# import program libraries
import random
import time
import matplotlib.pyplot as plt

# linear search function
def linearSearch(array, target):
    comparison = 0
    time_start = time.perf_counter()
    # search elements ont by one
    # exit when match found
    for v in array:
        comparison += 1
        if  (v == target):
            break
    # calculate time taken
    time_taken = time.perf_counter() - time_start
    # track no. of comparisons made, time taken
    return comparison, time_taken

# binary search function
# requires already sorted array
def binarySearch(array, target):
    # search boundaries
    low, high = 0, len(array)-1
    comparison = 0
    time_start = time.perf_counter()
    # keep on calculating middle value
    # middle value tells search to look for element in high or low area
    while (low <= high):
        middle = (low + high) // 2
        comparison += 1
        # target is middle value
        if (array[middle] == target):
            break
        # target is in high area
        elif (array[middle] < target):
            low = middle + 1
        # target is in low area
        else:
            high = middle - 1
    time_taken = time.perf_counter() - time_start
    return comparison, time_taken

sample_array_size = [25, 50, 75, 100, 125, 150, 175, 200, 225, 250]
# average comparisons made
linearSearch_avg =[]
binarySearch_avg = []
# average time taken
linearSearch_time = []
binarySearch_time = []

for n in sample_array_size:
    # create array
    array = list(range(n))
    # random targets for the search functions
    target = random.sample(array, min(n, 200))
    # linear and binary search for target
    linear = [linearSearch(array, t) for t in target]
    binary = [binarySearch(array, t) for t in target]
    # average comparions made
    linearSearch_avg.append(sum(comp for comp, _ in linear) / len(target))
    binarySearch_avg.append(sum(comp for comp, _ in binary) / len(target))
    # average time taken
    linearSearch_time.append(sum(taken * 1e6 for _, taken in linear) / len(target))
    binarySearch_time.append(sum(taken * 1e6 for _, taken in binary) / len(target))

# plot comparisons made by search functions
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 5))
ax1.plot(sample_array_size, linearSearch_avg, marker="x", label="Linear Search")
ax1.plot(sample_array_size, binarySearch_avg, marker="x", label="Binary Search")
ax1.set_xlabel("Array Size")
ax1.set_ylabel("Comparison")
ax1.set_title("Linear vs Binary Search Comparisions Made")
ax1.legend()
ax1.grid(True)
# plot compartime taken by search functions
ax2.plot(sample_array_size, linearSearch_time, marker="o", label="Linear Search")
ax2.plot(sample_array_size, binarySearch_time, marker="o", label="Binary Search")
ax2.set_xlabel("Array Size")
ax2.set_ylabel("Comparison")
ax2.set_title("Linear vs Binary Search Time Taken")
ax2.legend()
ax2.grid(True)
# show plots
plt.tight_layout()
plt.show()