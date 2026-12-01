# siimple model dataset
training_data= [
    ["Sunny", 33, "Swim"],
    ["Sunny", 28, "Swim"],
    ["Rainy", 21, "Read"],
    ["Cloudy", 10, "Read"],
    ["Rainy", 15, "Read"],
    ["Cloudy", 12, "Hike"],
    ["Windy", 19, "Read"],
    ["Rainy", 13, "Read"],
    ["Snowy", -2, "Ski"],
    ["Sunny", 18, "Hike"]
]
# column headings for dataset
header = ["weather", "temperature", "activity"]

# function to return uique row values
def uniqueValues(rows, col):
    return set([row[col] for row in rows])

# function to count class labels
def classCounts(rows):
    counts = {}
    # loop every row
    for row in rows:
        label = row[-1]
        # check whether label assigned
        if (label not in counts):
            counts[label] = 0
        # increment label count
        counts[label] += 1
    return counts

# function to check whether value numeric or float
def isNumeric(value):
    return isinstance(value, int) or isinstance(value, float)

# class for single decision tree 
class Question:
    # initialize constructor 
    def __init__(self, column, value):
        # column index
        self.column = column
        # value to match with
        self.value = value
    # method to check row match
    def match(self, example):
        # get column value
        val = example[self.column]
        if (isNumeric(val)):
            # numeric feature need comparison operator
            return val >= self.value
        else:
            # categorical check exact match 
            return val == self.value
    # method for string representation
    def __repr__(self):
        condition = "=="
        if (isNumeric(self.value)):
            condition = ">="
        return "Is %s %s %s?" % (header[self.column], condition, str(self.value))

