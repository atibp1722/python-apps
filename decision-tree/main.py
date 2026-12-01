# siimple model dataset
training_data= [
    ["Sunny", 33, "Swim"],
    ["Sunny", 28, "Swim"],
    ["Rainy", 21, "Read"],
    ["Cloudy", 10, "Read"],
    ["Rainy", 25, "Read"],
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
        # return readable format
        return "Is %s %s %s?" % (header[self.column], condition, str(self.value))

# function to partition rows to list
def partition(rows, question):
    # rows returning true and false
    true_rows = []
    false_rows = []
    # loop over all rows
    for row in rows:
        # check condition satisfied or not
        if (question.match(row)):
            true_rows.append(row)
        else:
            false_rows.append(row)
    return true_rows, false_rows

# function to calculate gini impurity
# 0 means same label 
def gini(rows):
    # count label occurence in rows
    counts = classCounts(rows)
    impurity = 1
    # loop over all labels
    for lbl in counts:
        # rows with label
        lbl_prob = counts[lbl] / float(len(rows))
        # penalize mixed groups
        # if all belong to one label then it has 0 impurity
        impurity -= lbl_prob ** 2
    return impurity

# function to calculate inforamtion gain
def infoGain(left, right, current_uncertainty):
    p = float(len(left)) / (len(left) + len(right))
    # decrease impurity from left and right
    return current_uncertainty -(p * gini(left) + (1 - p) * gini(right))

# current impurity score
current_uncertainty = gini(training_data)
print(current_uncertainty)
# test on sunny
true_rows, false_rows = partition(training_data, Question(0, "Sunny"))
print("Info gain on sunny "+str(infoGain(true_rows, false_rows, current_uncertainty)))
# test on rainy
true_rows, false_rows = partition(training_data, Question(0, "Rainy"))
print("Info gain on rainy "+str(infoGain(true_rows, false_rows, current_uncertainty)))