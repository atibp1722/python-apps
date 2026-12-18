import numpy as np
# library to make plots
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
# library for dataset and train/test plit
from sklearn import datasets
from sklearn.model_selection import train_test_split
# import class
from main import KNN

# color palette
cmap = ListedColormap(["#fb2e01", "#03396c", "#028900"])

# load iris dataset
iris = datasets.load_iris()
# features
X = iris.data
# target
y = iris.target

# 80-20 split iris data for train and test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# create plot
plt.figure()
# plot features
plt.scatter(X[:, 2], X[:, 3], c=y, cmap=cmap, edgecolor="k", s=20)
plt.show()

# create object for KNN
knn = KNN(k=5)
# call method to train and make predictions
knn.fit(X_train, y_train)
predictions = knn.predict(X_test)
print(predictions)

# basic model accuracy
# correct predictions / total test size
modelAccuracy = np.sum(predictions == y_test) / len(y_test)
print(f"Model accuarcy: {modelAccuracy:.2f}")