# import program libraries
from tkinter import *
from tkinter import ttk
import random
# import sorting algorithms
from bubbleSort import bubble_sort
from mergeSort import merge_sort
from quickSort import quick_sort

# application initialize
root = Tk()
root.title("Sorting Algorithm Visualizer")
root.maxsize(900, 600)
root.config(bg="black")

# store current alogrithm
selected_algo = StringVar()
# list for data
data = []

# function to draw canvas
def drawData(data, colorArray):
    canvas.delete("all")
    if not data:
        root.update()
        return
    # vertical bars
    # pading
    offset = 30
    c_width = 600
    c_height = 300
    use_width = c_width - 2 * offset
    bar_width = use_width / len(data)
    spacing = min(4, bar_width * 0.2)
    # scaling values to (0, 1)
    max_val = max(data) or 1
    normalizedData = [i / max_val for i in data]
    for i, height in enumerate(normalizedData):
        # left, top, right and bottom coordinates
        x0 = offset + i * bar_width + spacing / 2
        y0 = c_height - height * 250
        x1 = offset + (i + 1) * bar_width - spacing / 2
        y1 = c_height
        # rectangle and its value
        canvas.create_rectangle(x0, y0, x1, y1, fill=colorArray[i])
        canvas.create_text(x0 + 2, y0, anchor=SW, text=str(data[i]))
    root.update_idletasks()

# function to generate data
def generate():
    global data
    # get min and max value
    min_val = int(minEntry.get())
    max_val = int(maxEntry.get())
    size = int(sizeEntry.get())
    # add random numbers
    data = []
    for _ in range(size):
        data.append(random.randrange(min_val, max_val + 1))
    # unsorted values
    drawData(data, ["red" for x in range(len(data))]) 

# function to chose algorithms that appear in menu
def startAlgorithm():
    global data
    if not data: 
        return
    if (algoMenu.get() == "Bubble Sort"):
        bubble_sort(data, drawData, speedScale.get())
    elif (algoMenu.get() == "Merge Sort"):
        merge_sort(data, drawData, speedScale.get())
    elif (algoMenu.get() == "Quick Sort"):
        quick_sort(data, 0, len(data)-1, drawData, speedScale.get())
    drawData(data, ["green" for x in range(len(data))])

# frame container
frameUI = Frame(root, width=600, height=200, bg="grey")
frameUI.grid(row=0, column=0, padx=10, pady=5)
# canvas area
canvas = Canvas(root, width=600, height=300, bg="white")
canvas.grid(row=1, column=0, padx=10, pady=5)
# label for algorithm menu 
Label(frameUI, text="Algorithm", bg="grey").grid(row=0, column=0, padx=5, pady=5, sticky=W)
algoMenu = ttk.Combobox(frameUI, textvariable=selected_algo, values=["Bubble Sort", "Merge Sort", "Quick Sort"])
algoMenu.grid(row=0, column=1, padx=5, pady=5)
# select first option in values list
algoMenu.current(0)
# slider for animation speed
speedScale = Scale(frameUI, from_=0.1, to=5.0, length=200, digits=2, resolution=0.2, orient=HORIZONTAL, label="Select Speed(s)")
speedScale.grid(row=0, column=2, padx=5, pady=5)
# action start button
Button(frameUI, text="Start", command=startAlgorithm, bg="green").grid(row=0, column=3, padx=5, pady=5)
# slider for array length
sizeEntry = Scale(frameUI, from_=3, to=25, resolution=1, orient=HORIZONTAL, label="Array Size")
sizeEntry.grid(row=1, column=0, padx=5, pady=5)
# slider for lower limit (0, 10)
minEntry = Scale(frameUI, from_=0, to=10, resolution=1, orient=HORIZONTAL, label="Min Value")
minEntry.grid(row=1, column=1, padx=5, pady=5)
# slider for upper limit (10, 100)
maxEntry = Scale(frameUI, from_=10, to=100, resolution=1, orient=HORIZONTAL, label="Max Value")
maxEntry.grid(row=1, column=2, padx=5, pady=5)
# create random number bars
Button(frameUI, text="Generate Values", command=generate, bg="white").grid(row=1, column=3, padx=5, pady=5)

root.mainloop()