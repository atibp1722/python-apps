from tkinter import *
import time

# class for the visualizer
class TraversalVisualizer:
    # intialize constructor with object for canvas window
    def __init__(self, root):
        self.window = root
        self.make_canvas = Canvas(self.window, bg="chocolate", relief=RAISED, bd=7, width=500, height=500)
        self.make_canvas.pack()
        # node status paceholder
        self.status = None
        # store connections
        self.vertex_store = []
        # store node id
        self.total_circle = []
        # bfs queue
        self.queue_bfs = []
        # dfs stack
        self.stack_dfs = []
        # create display
        self.displayWindow()
        # draw nodes
        self.makeVertex()
    # method to dsiapy inforamtion on screen
    def displayWindow(self):
        # heading message
        heading = Label(self.make_canvas, text="Traversal Visualization", bg="chocolate", fg="yellow", font=("Arial", 22, "bold"))
        heading.place(x=50, y=10)
        # bfs traversal button
        bfs_btn = Button(self.window, text="BFS", font=("Arial", 16, "bold"), bg="black", fg="green", relief=RAISED, bd=8, command=self.bfsTraversal)
        bfs_btn.place(x=20, y=530)
        # dfs traversal button
        dfs_btn = Button(self.window, text="DFS", font=("Arial", 16, "bold"), bg="black", fg="green", relief=RAISED, bd=8, command=self.dfsTraversal)
        dfs_btn.place(x=400, y=530)
        # node status label
        self.status = Label(self.make_canvas, text="Not Visited", bg="chocolate", fg="brown", font=("Arial", 22, "bold"))
        self.status.place(x=50, y=450)
    # method to draw nodes
    def makeVertex(self):
        for i in range(15):
            self.total_circle.append(i)
        # create 15 circles as nodes
        self.total_circle[0] = self.make_canvas.create_oval(80, 250, 110, 280, width=3)
        self.total_circle[1] = self.make_canvas.create_oval(160, 180, 190, 210, width=3)
        self.total_circle[2] = self.make_canvas.create_oval(160, 320, 190, 350, width=3)
        self.total_circle[3] = self.make_canvas.create_oval(230, 130, 260, 160, width=3)
        self.total_circle[4] = self.make_canvas.create_oval(230, 230, 260, 260, width=3)
        self.total_circle[5] = self.make_canvas.create_oval(230, 270, 260, 300, width=3)
        self.total_circle[6] = self.make_canvas.create_oval(230, 370, 260, 400, width=3)
        self.total_circle[7] = self.make_canvas.create_oval(280, 80, 310, 110, width=3)
        self.total_circle[8] = self.make_canvas.create_oval(280, 180, 310, 210, width=3)
        self.total_circle[9] = self.make_canvas.create_oval(280, 250, 310, 280, width=3)
        self.total_circle[10] = self.make_canvas.create_oval(280, 320, 310, 350, width=3)
        self.total_circle[11] = self.make_canvas.create_oval(280, 420, 310, 450, width=3)
        self.total_circle[12] = self.make_canvas.create_oval(350, 130, 380, 160, width=3)
        self.total_circle[13] = self.make_canvas.create_oval(350, 220, 380, 250, width=3)
        self.total_circle[14] = self.make_canvas.create_oval(350, 360, 380, 390, width=3)
        # make connection between nodes
        # connect vertex upwards from 0 to 1
        self.makeConnectionUp(0, 1)
        # connect vertex downwards from 0 to 2
        self.makeConnectionDown(0, 2)
        self.connectConnector(0, 1, 2)
        # connect vertex 1, 3 and 4
        self.makeConnectionUp(1, 3)
        self.makeConnectionDown(1, 4)
        self.connectConnector(1, 3, 4)
        # connect vertex 2, 5 and 6
        self.makeConnectionUp(2, 5)
        self.makeConnectionDown(2, 6)
        self.connectConnector(2, 5, 6)
        # connect vertex 3, 7 and 8
        self.makeConnectionUp(3, 7)
        self.makeConnectionDown(3, 8)
        self.connectConnector(3, 7, 8)
        # connect vertex 4, 9
        self.makeConnectionDown(4, 9)
        self.connectConnector(4, None, 9)
        # connect vertex 5, 10
        self.makeConnectionDown(5, 10)
        self.connectConnector(5, None, 10)
        # connect vertex 6, 11
        self.makeConnectionDown(6, 11)
        self.connectConnector(6, None, 11)
        # connect vertex 8, 12
        self.makeConnectionUp(8, 12)
        self.connectConnector(8, 12, None)
        # connect vertex 9, 13
        self.makeConnectionUp(9, 13)
        self.connectConnector(9, 13, None)
        # connect vertex 10, 14
        self.makeConnectionDown(10, 14)
        self.connectConnector(10, None, 14)

        print(self.vertex_store)

    # method to make connection downward
    def makeConnectionDown(self, index1, index2):
        # get coordinates of the circle
        first_coord = self.make_canvas.coords(self.total_circle[index1])
        second_coord = self.make_canvas.coords(self.total_circle[index2])
        # horiontal center of 1st and 2nd circle
        line_startX = (first_coord[0] + first_coord[2]) / 2
        line_endX = (second_coord[0] + second_coord[2]) / 2
        # vertial center of 1st and 2nd circle
        line_startY = (first_coord[1] + first_coord[3]) / 2
        line_endY = (second_coord[1] + second_coord[3]) / 2
        # draw line 
        self.make_canvas.create_line(line_startX+10, line_startY-10, line_endX-10, line_endY+10, width=3)
    # method to make connection upward
    def makeConnectionUp(self, index1, index2):
        # get coordinates of the circle
        first_coord = self.make_canvas.coords(self.total_circle[index1])
        second_coord = self.make_canvas.coords(self.total_circle[index2])
        # horiontal center of 1st and 2nd circle
        line_startX = (first_coord[0] + first_coord[2]) / 2
        line_endX = (second_coord[0] + second_coord[2]) / 2
        # vertial center of 1st and 2nd circle
        line_startY = (first_coord[1] + first_coord[3]) / 2
        line_endY = (second_coord[1] + second_coord[3]) / 2
        self.make_canvas.create_line(line_startX+12, line_startY+5, line_endX-12, line_endY-5, width=3)
    # method to store connections
    def connectConnector(self, src, connector1, connector2):
        temp = []
        # add vertex to canvas index
        temp.append(self.total_circle[src])
        # check neighbor connections
        if (connector1 is not None):
            temp.append(self.total_circle[connector1])
        # append to avoid index error
        else:
            temp.append(None)
        if (connector2 is not None):
            temp.append(self.total_circle[connector2])
        # connection does not exist
        else:
            temp.append(None)
        self.vertex_store.append(temp)
    # method to implement binary search
    def binarySearch(self, start, end, find_src):
        while (start <= end):
            # get middle element index
            mid = int((start + end) / 2)
            # soruce is middle index
            if (self.vertex_store[mid][0] == find_src):
                return self.vertex_store[mid]
            # high value look at right sub-array
            elif (self.vertex_store[mid][0] < find_src):
                start = mid + 1
            # look at left sub-array
            else:
                end = mid - 1
        return -1
    # method for bfs traversal
    def bfsTraversal(self):
        try:
            # mark visited nodes
            self.status["text"] = "Red: Visited"
            self.queue_bfs.append(self.vertex_store[0][0])
            while self.queue_bfs:
                # index error raised
                # fix by subtracting 1 so it always returns a valid index
                temp = self.binarySearch(0, len(self.vertex_store)-1, self.queue_bfs[0])
                # check connection
                if (temp != -1):
                    # check whether neighbors exist for connection
                    if (temp[1]):
                        self.queue_bfs.append(temp[1])
                    if (temp[2]):
                        self.queue_bfs.append(temp[2])
                # dequeue from front of queue
                take_vertex = self.queue_bfs.pop(0)
                print(take_vertex)
                # fill the circle with red 
                self.make_canvas.itemconfig(take_vertex, fill="red")
                self.window.update()
                time.sleep(0.3)
            self.status["text"] = "All Nodes Visited"
        # catch any errors
        except:
            print("Sorry, an error occured.")
    # method for dfs traversal
    def dfsTraversal(self):
        try:
            # mark visited nodes
            self.status["text"] = "Blue: Visited"
            # push vertex to stack
            self.stack_dfs.append(self.vertex_store[0][0])
            while self.stack_dfs:
                # remove node from index[0]
                take_vertex = self.stack_dfs.pop()
                print(take_vertex)
                # fill circle with blue
                self.make_canvas.itemconfig(take_vertex, fill="blue")
                self.window.update()
                time.sleep(0.3)
                # index error raised
                # fix by subtracting 1 so it always returns a valid index
                temp = self.binarySearch(0, len(self.vertex_store)-1, take_vertex)
                # check connection
                if (temp != -1):
                    # check whether neighbors exist
                    if (temp[1]):
                        self.stack_dfs.append(temp[1])
                    if (temp[2]):
                        self.stack_dfs.append(temp[2])
            self.status["text"] = "All Nodes Visited"
        except:
            print("Sorry, an error occured")

if __name__ == "__main__":
    # root window
    window = Tk()
    window.title("Traversal Visualizer")
    # window dimensions
    window.geometry("500x600")
    window.maxsize(500, 600)
    window.minsize(500, 600)
    window.config(bg="orange")
    # initialize traversal with canvas and nodes
    TraversalVisualizer(window)
    window.mainloop()