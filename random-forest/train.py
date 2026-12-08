# libraries for dataset and dataset split
from sklearn import datasets
from sklearn.model_selection import train_test_split
from random import random
import numpy as np
# import random forest class
from main import RandomForest

# load dataset
data = datasets.load_breast_cancer()
# feature and target value
X = data.data
y = data.target

# split dataset 80-20 
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# simple method for model accuracy
def accuracy(y_true, y_pred):
    accuracy = np.sum(y_true == y_pred) / len(y_test)
    return accuracy

# crate object of random forest class
rf = RandomForest()
# call method to train and make predictions
rf.fit(X_train, y_train)
predictions = rf.predict(X_test)

# show model accuracy
acc = accuracy(y_test, predictions)
print(f"Model Accuracy: {acc:.3%}")