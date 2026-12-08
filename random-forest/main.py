# import decision tree
from DTree import DecisionTree
# import program libraries
import numpy as np
from collections import Counter

# class for random forest made from multiple decision trees
class RandomForest:
    # initialize constructor with hyper parameters 
    def __init__(self, n_trees=10, max_depth=10, min_samples_split=2, n_feature=None):
        # no. of decsion trees
        self.n_trees = n_trees
        # max depth to go to
        self.max_depth = max_depth
        # min features to split
        self.min_samples_split = min_samples_split
        # features for each split
        self.n_feature = n_feature
        self.trees = []
    # method to train random forest
    # X is feature, y is target
    def fit(self, X, y):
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
    def bootstrapSamples(self, X, y):
        n_samples = X.shape[0]
        index = np.random.choice(n_samples, n_samples, replace=True)
        return X[index], y[index]
