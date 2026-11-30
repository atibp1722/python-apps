import time

# recursive function to sort array values
def merge_sort(data, drawData, timeTick):
    merge_sortAlgo(data, 0, len(data)-1, drawData, timeTick)

# function when array sorted
def merge_sortAlgo(data, left, right, drawData, timeTick):
    if (left < right):
        # middle element
        middle = (left + right) // 2
        # perform merge sort on left side
        merge_sortAlgo(data, left, middle, drawData, timeTick)
        # perform merge sort on right side
        merge_sortAlgo(data, middle+1, right, drawData, timeTick)
        merge(data, left, middle, right, drawData, timeTick)

# function to merge divided sub-arrays
def merge(data, left, middle, right, drawData, timeTick):
    drawData(data, getColorArray(len(data), left, middle, right))
    time.sleep(timeTick)
    # left and right sub-arrays
    left_part = data[left:middle+1]
    right_part = data[middle+1:right+1]
    left_index = right_index = 0
    for data_index in range(left, right+1):
        if (left_index < len(left_part) and right_index < len(right_part)):
            # values still to be sorted
            if (left_part[left_index] <= right_part[right_index]):
                data[data_index] = left_part[left_index]
                left_index += 1
            else:
                data[data_index] = right_part[right_index]
                right_index += 1
        # right sub-arrays sorted
        elif (left_index < len(left_part)):
            data[data_index] = left_part[left_index]
            left_index += 1
        # left sub-arrays sorted
        else:
            data[data_index] = right_part[right_index]
            right_index += 1
    drawData(data, ["green" if x >= left and x <= right else "white" for x in range(len(data))])
    time.sleep(timeTick)

# function to put various colors in the bars
def getColorArray(length, left, middle, right):
    colorArray = []
    # iterate all index
    for i in range(length):
        # check index is being merged
        if (i >= left and i <= right):
            # left sub-array elements merging
            if (i >= left and i <= middle):
                colorArray.append("yellow")
            # right sub-array elements merging
            else:
                colorArray.append("pink")
        # elements already merged
        else:
            colorArray.append("white")
    return colorArray