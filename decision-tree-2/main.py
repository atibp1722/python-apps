# program libraries
import numpy as np
from collections import Counter

# class for single node
class Node:
    # initialize constructor with parameters
    def __init__(self, feature=None, threshold=None, left=None, right=None, *, value=None):
        # data splitting feature
        self.feature = feature
        # threshold for choosing feature
        self.threshold = threshold
        # left and right nodes based on threshold (< or >)
        self.left = left
        self.right = right
        # predicted value
        self.value = value
    # method for leaf node if it has predicted value
    def isLeafNode(self):
        return self.value is not None

# class for decision tree   
class DecisionTree:
    # initialize constructor with hyper params
    def __init__(self, min_samples_split=2, max_depth=100, n_features=None):
        # min split value
        self.min_samples_split = min_samples_split
        # max depth to go to
        self.max_depth = max_depth
        # features per split
        self.n_features = n_features
        self.root = None
    # method to fit into model
    def fit(self, X, y):
        # use all features if feature not
        self.n_features = X.shape[1] if not self.features else min(X.shape[1], self.n_features)
        # build decision tree
        self.root = self.growTree(X, y)
    # method to build tree
    def growTree(self, X, y, depth=0):
        # samples and features for model training
        n_samples, n_feats = X.shape
        # no. of labels per class
        n_labels = len(np.unique(y))
        # when node has predicted value or max depth exceeded or min no. of splits cannot be made
        if (depth >= self.max_depth or n_labels == 1 or n_samples < self.min_samples_split):
            leaf_value = self.mostCommonLabel(y)
            # return leaf node
            return Node(value=leaf_value)
        # randomly pick features
        feature_index = np.random.choice(n_feats, self.n_features, replace=False)
        # best features and thresholds
        best_feature, best_threshold = self.bestSplit(X, y, feature_index)
        # divide into left and right sub trees
        left_index = self.split(X[:, best_feature], best_threshold)
        right_index = self.split(X[:, best_feature], best_threshold)
        # grow the left and right sub trees
        left = self.growTree(X[left_index, :], y[left_index], depth + 1) 
        right = self.growTree(X[right_index, :], y[right_index], depth + 1)
        return Node(best_feature, best_threshold, left, right)
    # method for best split
    def bestSplit(self, X, y, feature_index):
        # highest gain value
        best_gain = 0
        # index and threshold for split
        split_index = None
        split_threshold = None
        # iterate all features
        for feat_idx in feature_index:
            X_column = X[:, feat_idx]
            # unique threshold values
            thresholds = np.unique(X_column)
            # iterate all threshold value
            for thr in thresholds:
                # calculcate information gain if value high than best gain
                gain = self.informationGain(y, X_column, thr)
                if (gain > best_gain):
                    best_gain = gain
                    split_index = feat_idx
                    split_threshold = thr
        return split_index, split_threshold
