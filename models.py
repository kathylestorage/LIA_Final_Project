# models.py
# @author: Melanie Pasternak

import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.metrics import mean_absolute_error, r2_score

def prepare_xy(x_values, y_values):

    """Changes the two lists into NumPy arrays for scikit-learn.
    x_values = temperatures, y_values = pH values.
    """
    # scikit-learn expects X as a 2D array...one row per measurement, one column
    # Lesson 10
    X = np.array(x_values).reshape(-1,1)

    # y can stay 1D: just a list of the values we want to predict
    y = np.array(y_values)

    return X, y
