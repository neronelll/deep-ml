def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    columns = len(matrix[0])
    rows = len(matrix)
    sums1=[sum(row)/columns for row in matrix]
    sums2=[]
    for i in range(columns):
        summ = 0
        for j in range (rows):
            summ += matrix[j][i]
        sums2.append(summ/rows)
    if mode=="row":
        means=sums1
    else:
        means=sums2
    return means