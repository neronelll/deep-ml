import numpy as np
def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:
    x,y = np.array(X),np.array(y)
    theta=[round(x,4) for x in np.linalg.inv(x.T@x)@x.T@y]
    return theta