# import class from main.py
from main import DecisionTree
# import library for dataset
from sklearn import datasets
# import for train and test split
from sklearn.model_selection import train_test_split
import numpy as np

# load the dataset
data = datasets.load_breast_cancer()
# data and target label
X = data.data
y = data.target

# split into 80-20 split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# create object and call method to fit training data
dTree = DecisionTree(max_depth=10)
dTree.fit(X_train, y_train)
# make prediction on test data
predictions = dTree.predict(X_test)

# method for model accuracy
def accuracy(y_test, y_pred):
    # predicted and test match / total no. of test
    return np.sum(y_test == y_pred) / len(y_test)
# show accuracy
acc = accuracy(y_test, predictions)
print(acc)