import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.datasets import fetch_openml
from sklearn.metrics import (accuracy_score, f1_score, precision_recall_curve,
                             precision_score, recall_score, roc_auc_score,
                             roc_curve)
from sklearn.model_selection import (KFold, cross_val_predict, cross_val_score,
                                     train_test_split)
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer, StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.multioutput import MultiOutputClassifier


# load data
mnist = fetch_openml(name="mnist_784")

X = mnist['data']
y = mnist['target']

# train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# entering noise to the data
np.random.seed(42)

noise = np.random.randint(-100, 100, size=X_train.shape)
X_train_mod = X_train + noise

noise = np.random.randint(-100, 100, size=X_test.shape)
X_test_mod = X_test + noise

y_train_mod = X_train
y_test_mod = X_test

# # training a KNN model
# knn_clf = KNeighborsClassifier()
# knn_clf.fit(X_train_mod, y_train_mod)

# training Naive Bayes model
nb_clf = MultiOutputClassifier(
    estimator=GaussianNB(),
    n_jobs=-1
)
nb_clf.fit(X_train_mod[:100], y_train_mod[:100])
