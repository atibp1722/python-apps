# import decision tree
from DTree import DecisionTree
# import program libraries
import numpy as np
from collections import Counter

# class for random forest made from multiple decision trees
class RandomForest:
    # initialize constructor with hyper parameters 
    def __init__(self, n_trees=10, max_depth=10, min_samples_split=2, n_features=None):
        # no. of decsion trees
        self.n_trees = n_trees
        # max depth to go to
        self.max_depth = max_depth
        # min features to split
        self.min_samples_split = min_samples_split
        # features for each split
        self.n_features = n_features
        self.trees = []
    # method to train random forest
    # X is feature, y is target
    def fit(self, X, y):
        y = np.asarray(y)
        self.trees = []
        # iterate over each decision tree
        for _ in range(self.n_trees):
            # create new tree
            tree = DecisionTree(max_depth=self.max_depth, min_samples_split=self.min_samples_split, n_features=self.n_features)
            # create bootstrap sample
            X_sample, y_sample = self.bootstrapSamples(X, y)
            tree.fit(X_sample, y_sample)
            # save tree for random forest
            self.trees.append(tree)
    # method to create bootstrap samples
    def bootstrapSamples(self, X, y):
        # training row samples
        n_samples = X.shape[0]
        # row index at random with replacements
        index = np.random.choice(n_samples, n_samples, replace=True)
        return X[index], y[index]
    # method to identify most common labels
    def mostCommonLabels(self, y):
        counter = Counter(y)
        most_common = counter.most_common(1)[0][0]
        return most_common
    # method to predict labels
    def predict(self, X):
        # predictions from decsion trees
        predictions = np.array([tree.predict(X) for tree in self.trees])
        # swap axes so shape become list
        tree_pred = np.swapaxes(predictions, 0, 1)
        # get most common labels accross the trees
        predictions = np.array([self.mostCommonLabels(pred) for pred in tree_pred])
        return predictions