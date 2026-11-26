def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    import numpy as np
    try:
        a,b=np.array(a),np.array(b)
        return a@b
    except Exception as e:
        return -1