def inverse_2x2(matrix: list[list[float]]) -> list[list[float]] | None:
    import numpy as np
    try:
        return np.linalg.inv(np.array(matrix))
    except Exception as e:
        return None
