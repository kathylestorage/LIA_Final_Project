# models.py
# @author: Melanie Pasternak
# Linear and polynomial regression models for the ocean data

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
        errors.append(measured[i] - predicted[i])

    # add up the size of each error
    total_error = 0
    for error in errors:
        total_error += abs(error) # abs ignores signs

    # average error
    mae = total_error / len(errors)

    return mae


def linear_model(X,y):
    """Fits a straight line to the data and returns the slope,
    intercept, predictions and MAE and R².

    """

    model = LinearRegression() # create the model

    ## train it: find the best slope and intercept
    model.fit(X, y)

    # predict y for every x
    y_predict = model.predict(X)

    slope = model.coef_[0]
    intercept = model.intercept_
    mae = calculate_mae(y, y_predict)  # average error
    r2 = model.score(X, y)  # R²: fit score from 0 to 1
    return slope, intercept, y_predict, mae, r2


def poly_model(X, y, degree):
    """Fits a polynomial curve to the data and returns the
        predictions, MAE and R².
    """

    # add x², x³...columns to X
    poly = PolynomialFeatures(degree=degree)
    X_poly = poly.fit_transform(X)

    # create and train the model on the new columns
    model = LinearRegression()
    model.fit(X_poly, y)

    # predict y for every x (used to draw the curve)
    y_predict = model.predict(X_poly)

    mae = calculate_mae(y, y_predict) # average error of the curve
    r2 = model.score(X_poly, y) # R² of the curve
    return y_predict, mae, r2


def compare_models(slope, intercept, mae_linear, mae_poly, r2_linear, r2_poly):
    """Prints the linear equation, the MAE and R² of both models,
    then says which model fits the data better."""
    # print the results of both models
    print("Linear equation: y =", round(slope, 4), "x +", round(intercept, 4))
    print("Linear MAE:", round(mae_linear, 4), " R²:", round(r2_linear, 3))
    print("Polynomial MAE:", round(mae_poly, 4), " R²:", round(r2_poly, 3))

    # smaller MAE and bigger R² = better fit
    if mae_poly < mae_linear and r2_poly > r2_linear:
        print("The polynomial model fits the data better.")
    else:
        print("The linear model fits the data just as well.")