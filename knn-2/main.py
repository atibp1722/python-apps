import numpy as np
from collections import Counter

# function to calculate eucledian distance
def euclidianDistance(x1, x2):
    # distance between two points
    # formula: sqrt(sum(x1 - x2)) ^ 2
    distance = np.sqrt(np.sum((x1- x2) ** 2))
    return distance

# class for KNN
class KNN:
    # initialize constructor with default number of neighbors
    def __init__(self, k=3):
        self.k = k
    # method for training
    def fit(self, X, y):
        # X is features
        self.X_train = X
        # y is labels
        self.y_train = y
    # method to predict class labels for multiple samples
    def predict(self, X):
        # call predict for each instance
        predictions = [self.singlePredict(x) for x in X]
        return predictions
    # emthod to predict labels for individual sample
    def singlePredict(self, x):
        # measue distance to x from every sample
        distance_cmp = [euclidianDistance(x, x_train) for x_train in self.X_train]
        # nearest distance sorting
        k_index = np.argsort(distance_cmp)[:self.k]
        # label of nearest neighbors
        k_nearest_labels = [self.y_train[i] for i in k_index]
        # count most common labels
        most_common = Counter(k_nearest_labels).most_common()
        # return the most common
        return most_common[0][0]