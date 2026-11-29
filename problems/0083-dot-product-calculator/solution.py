import numpy as np

def calculate_dot_product(vec1, vec2):
    vec1,vec2 = np.array(vec1),np.array(vec2)
    return np.dot(vec1,vec2)