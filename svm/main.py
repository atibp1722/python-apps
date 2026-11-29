# import program libraries
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn import datasets

class SVM:
    # constructor with hyper parameters
    def __init__(self, learning_rate=0.01, lambda_param=0.01, n_iters=1000):
        # learning rate of model
        self.learn_rate = learning_rate
        # control balance between high and low margins
        self.lambda_param = lambda_param
        # no. of iterations to run
        self.n_iters = n_iters
        # weights and bias not initialized
        self.w = None
        self.b = None
    # method to train the model
    def fit(self, X, y):
        # samples and features
        n_samples, n_features = X.shape
        # convert labels to (-1 or 1) based on negative and positive
        y = np.where(y <= 0, -1, 1)
        # initialize weight and bias
        self.w = np.zeros(n_features)
        self.b = 0
        # training loop
        for _ in range(self.n_iters):
            # iterate all samples and index
            for index, x_i in enumerate(X):
                # check where sample value lies
                condition = y[index] * (np.dot(x_i, self.w) - self.b) >= 1
                if (condition):
                    # regularization
                    self.w -= self.learn_rate * (2 * self.lambda_param * self.w)
                else:
                    # update weight and bias
                    self.w -= self.learn_rate * (2 * self.lambda_param - x_i * y[index])
                    self.b -= self.learn_rate * y[index]
    # method to make prediction on training daa
    def predict(self, X):
        # approx score for each sample
        approx = np.dot(X, self.w) - self.b
        return np.sign(approx)

if __name__ == "__main__":
    # create dataset
    X, y = datasets.make_blobs(n_samples=100, n_features=2, cluster_std=1.05, random_state=42)
    # map to (-1, 1)
    y = np.where(y == 0, -1, 1)
    # split data to train and test
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    # create object to initialize class
    svm = SVM()
    # train model
    svm.fit(X_train, y_train)
    # make prediction
    prediction = svm.predict(X_test)
    # calculate model accuracy
    def accuracy(y_true, y_pred):
        accuracy = np.sum(y_true == y_pred) / len(y_true)
        return accuracy
    print("Model Auucracy:", accuracy(y_test, prediction))
    # method to visualize 
    def visualizeSVM():
        # get hyperplane value
        def hyperplaneValue(x, w,b, offset):
            return (-w[0] * x + b + offset) / w[1]
        # create scatter plot grid
        fig = plt.figure()
        ax = fig.add_subplot(1, 1, 1)
        plt.scatter(X[:, 0], X[:, 1], marker="o", c=y)
        # find smallest and largest feature value in 1st feature column
        x0_1 = np.amin(X[:, 0])
        x0_2 = np.amax(X[:, 0])
        # y coordinate values
        x1_1 = hyperplaneValue(x0_1, svm.w, svm.b, 0)
        x1_2 = hyperplaneValue(x0_2, svm.w, svm.b, 0)
        x1_1m = hyperplaneValue(x0_1, svm.w, svm.b, -1)
        x1_2m = hyperplaneValue(x0_2, svm.w, svm.b, -1)
        x1_1p = hyperplaneValue(x0_1, svm.w, svm.b, 1)
        x1_2p = hyperplaneValue(x0_2, svm.w, svm.b, 1)
        # hyperplane plot
        ax.plot([x0_1, x0_2], [x1_1, x1_2], "y--")
        ax.plot([x0_1, x0_2], [x1_1m, x1_2m], "k")
        ax.plot([x0_1, x0_2], [x1_1p, x1_2p], "k")
        # find smallest and largest feature value in 2nd feature column
        x1_min = np.amin(X[:, 1])
        x1_max = np.amax(X[:, 1])
        ax.set_ylim([x1_min - 3, x1_max + 3])
        plt.show()
    
visualizeSVM()