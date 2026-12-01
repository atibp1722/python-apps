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
    return isinstance(value, (int, float)) and not isinstance(value, bool)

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
    if (not rows):
        return 0.0
    # count label occurence in rows
    counts = classCounts(rows)
    impurity = 1.0
    total = float(len(rows))
    # loop over all labels
    for lbl in counts:
        # rows with label
        lbl_prob = counts[lbl] / total
        # penalize mixed groups
        # if all belong to one label then it has 0 impurity
        impurity -= lbl_prob ** 2
    return impurity

# function to calculate inforamtion gain
def infoGain(left, right, current_uncertainty):
    total = len(left) + len(right)
    if (total == 0):
        return 0.0
    p = len(left) / float(total)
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

# find best split after seraching all having best info gain score
def findBestSplit(rows):
    # current best gain
    best_gain = 0
    best_question = None
    current_uncertainty = gini(rows)
    n_features = len(rows[0]) - 1
    # loop over all features
    for col in range(n_features):
        values = set([row[col] for row in rows])
        # tes all unqiue values
        for val in values:
            question = Question(col, val)
            true_rows, false_rows = partition(rows, question)
            # split into matching and non-matching
            if (len(true_rows) == 0 or len(false_rows) == 0):
                continue
            # calculate gain 
            gain = infoGain(true_rows, false_rows, current_uncertainty)
            # update if match or exceed threshold
            if (gain > best_gain):
                best_gain, best_question = gain, question
    return best_gain, best_question

# class for leaf node
class Leaf:
    # initialize constructor with row labels
    def __init__(self, rows):
        self.predictions = classCounts(rows)

# class for splitting into true or false
class DecisionNode:
    # initialize constructor with true and false 
    def __init__(self, question, true_branch, false_branch):
        self.question = question
        self.true_branch = true_branch
        self.false_branch = false_branch

# function to build a decision tree
def buildDecisionTree(rows):
    # find best gain
    gain, question = findBestSplit(rows)
    # no impurity base case
    if (gain == 0):
        return Leaf(rows)
    true_rows, false_rows = partition(rows, question)
    # build true and false branch
    true_branch = buildDecisionTree(true_rows)
    false_branch = buildDecisionTree(false_rows)
    return DecisionNode(question, true_branch, false_branch)

# function to print tree 
def printDecisionTree(node, spacing=""):
    if (isinstance(node, Leaf)):
        print(spacing + "Predict: " + str(printLeaf(node.predictions)))
        return
    print(spacing + str(node.question))
    # label true and false branch
    print(spacing + "--> True:")
    printDecisionTree(node.true_branch, spacing + " ")
    print(spacing + "--> False:")
    printDecisionTree(node.false_branch, spacing + " ")

# function to follow true or false branch
def classify(row, node):
    if (isinstance(node, Leaf)):
        return node.predictions
    # follow true branch
    if (node.question.match(row)):
        return classify(row, node.true_branch)
    # follow false branch
    else:
        return classify(row, node.false_branch)

# function to print integer values for node
def printLeaf(counts):
    total = sum(counts.values()) * 1.0
    prob = {}
    # loop over to calculate percentage of each label
    for lbl in counts.keys():
        prob[lbl] = str(int(counts[lbl] / total * 100)) + "%"
    return prob

# train and show decision tree
bdt = buildDecisionTree(training_data)
printDecisionTree(bdt)

# test data for model
test_data = [
    ["Sunny", 28, "Read"],
    ["Cloudy", 30, "Swim"],
    ["Sunny", 33, "Swim"],
    ["Rainy", 8, "Read"],
    ["Cloudy", 26, "Hike"],
    ["Windy", 14, "Read"],
    ["Snowy", -12, "Ski"],
    ["Snowy", -1, "Read"]
]

# show actual and predicted values
for row in test_data:
    print("Actual: %s. Predicted: %s" % (row[-1], printLeaf(classify(row, bdt))))