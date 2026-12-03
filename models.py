# models.py
# @author: Melanie Pasternak

import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures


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


def calculate_mae(measured, predicted):
    """Calculates the Mean Absolute Error. The average size of the
    prediction error, ignoring if it's above or below."""
    # find the error for each point (measured - predicted)
    errors = []
    for i in range(len(measured)):
        errors.append(abs(measured[i] - predicted[i]))

    # add up the size of each error
    total_error = 0
    for error in errors:
        total_error += abs(error) # abs ignores signs

    # average error
    mae = total_error / len(errors)

    return mae


def linear_model(X,y):
    """Linear Regression model with polynomial features"""

    model = LinearRegression() # create the model

    # train it:
    model.fit(X, y)

    # predict y for every x
    y_predict = model.predict(X)

    slope = model.coef_[0]
    intercept = model.intercept_
    mae = calculate_mae(y, y_predict)
    return slope, intercept, y_predict, mae