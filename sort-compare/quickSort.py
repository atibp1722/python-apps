import time

# function to create parition in array
def partition(data, head, tail, drawData, timeTick):
    # value less than pivot
    # pivot element
    border = head
    pivot = data[tail]
    # iterate elements 
    for j in range(head, tail):
        # highlight current value before moving to next
        drawData(data, getColorArray(len(data), head, tail, border, border))
        # check whether value belong to left side of pivot element
        if (data[j] < pivot):
            # highlight the element
            drawData(data, getColorArray(len(data), head, tail, border, j, True))
            time.sleep(timeTick)
            # perform swapping
            data[border], data[j] = data[j], data[border]
            border += 1
        # highlight current element
        drawData(data, getColorArray(len(data), head, tail, border, j))
        time.sleep(timeTick)
    # final swapping highlight
    drawData(data, getColorArray(len(data), head, tail, border, j, True))
    time.sleep(timeTick)
    # place pivot element
    data[border], data[tail] = data[tail], data[border]
    return border

# quick sort function
def quick_sort(data, head, tail, drawData, timeTick):
    # base case
    if (head < tail):
        # performa parition to ge pivot element
        partition_index = partition(data, head, tail, drawData, timeTick)
        # quick sort on left sub-array
        quick_sort(data, head, partition_index-1, drawData, timeTick)
        # quick sort on right sub-array
        quick_sort(data, partition_index+1, tail, drawData, timeTick)

# afunction to ad colors to value bars
def getColorArray(dataLength, head, tail, border, currentIndex, isSwapping=False):
    colorArray = []
    for i in range(dataLength):
        # grey color to elements being sorted
        if (i >= head and i <= tail):
            colorArray.append("grey")
        else:
            colorArray.append("white")
        # pivot position
        if (i == tail):
            colorArray[i] = "blue"
        # partition element
        elif (i == border):
            colorArray[i] = "red"
        # element being visited
        elif (i == currentIndex):
            colorArray[i] = "yellow"
        # elements being swapped
        if (isSwapping):
            if (i == border or i == currentIndex):
                colorArray[i] = "green"
    return colorArray