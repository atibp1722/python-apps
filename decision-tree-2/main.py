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
    # method for information gain
    def informationGain(self, y, X_column, threshold):
        #entropy of root node
        root_entropy = self.entropy(y)
        # split left and right index by threshold
        left_index = self.split(X_column, threshold)
        right_index = self.split(X_column, threshold)
        # check and avoid empty sub trees
        if (len(left_index) == 0 or len(right_index) == 0):
            return 0
        # total samples in node
        smpl = len(y)
        # sample in left and right sub tree
        smpl_left = len(left_index)
        smpl_right = len(right_index)
        # entropy of left and right sub tree
        entropy_left = self.entropy(y[left_index])
        entropy_right = self.entropy(y[right_index])
        # average entropy of left and right sub trees
        child_entropy = (node_left / smpl) * entropy_left + (node_right / smpl) * entropy_right
        # entropy value after split
        info_gain = root_entropy - child_entropy
        return info_gain
    # method to split left and right index
    def split(self, X_column, split_threshold):
        # 1D left and right sub tree
        left_index = np.argwhere(X_column <= split_threshold).flatten()
        right_index = np.argwhere(X_column > split_threshold).flatten()
        return left_index, right_index
    # method to calculate entropy value
    def entropy(self, y):
        # no of non negative labels
        hist = np.bincount(y)
        # convert to probability score
        ps = hist/ len(y)
        return -np.sum([p * np.log(p) for p in ps if p > 0])
    # method for most commonly occuring label
    def mostCommonLabel(self, y):
        # count label frequency
        counter = Counter(y)
        # get having highest frequency count
        value = counter.most_common(1)[0][0]
        return value
    # method to make predictions
    def predict(self, X):
        return np.array([self.treeTraversal(x, self.root) for x in X])
    # method for tree traversal for predictions
    def treeTraversal(self, x, node):
        # node has predicted value
        if (node.isLeafNode()):
            return node.value
        # traverse left sub tree based on threshold
        if (x[node.feature] <= node.threshold):
            return self.treeTraversal(x, node.left)
        # traverse right sub tree
        return self.treeTraversal(x, node.right)