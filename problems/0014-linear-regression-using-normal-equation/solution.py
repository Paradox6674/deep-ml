import numpy as np
def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:
    # Your code here, make sure to round
    X_arr = np.array(X)
    y_arr = np.array(y)
    X_T = X_arr.T
    XTX = X_T @ X_arr
    XTy = X_T @ y_arr
    theta = np.linalg.inv(XTX) @ XTy
    return np.round(theta, 4).tolist()
    return theta