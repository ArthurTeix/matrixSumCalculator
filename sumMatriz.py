matrix1 = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
matrix2 = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
sumMatrix = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]

print("\n========== ENTER VALUES FOR THE 1st MATRIX ==========")

for col1 in range(3):
    for row1 in range(3):
        value = int(input(f"Enter value [{col1+1}][{row1+1}]: "))

        while value > 9 or value == 0:
            value = int(input(f"ONLY VALUES BETWEEN 1 AND 9! Enter value [{col1+1}][{row1+1}]: "))

        matrix1[col1][row1] = value

print("\n========== ENTER VALUES FOR THE 2nd MATRIX ==========")

for col2 in range(3):
    for row2 in range(3):
        value = int(input(f"Enter value [{col2+1}][{row2+1}]: "))

        while value > 9 or value == 0:
            value = int(input(f"ONLY VALUES BETWEEN 1 AND 9! Enter value [{col2+1}][{row2+1}]: "))

        matrix2[col2][row2] = value

print("\n======== 1st MATRIX ========")

print(f'''
        [{matrix1[0][0]}] [{matrix1[0][1]}] [{matrix1[0][2]}]\n
        [{matrix1[1][0]}] [{matrix1[1][1]}] [{matrix1[1][2]}]\n
        [{matrix1[2][0]}] [{matrix1[2][1]}] [{matrix1[2][2]}]''')

print("\n======== 2nd MATRIX ========")

print(f'''
        [{matrix2[0][0]}] [{matrix2[0][1]}] [{matrix2[0][2]}]\n
        [{matrix2[1][0]}] [{matrix2[1][1]}] [{matrix2[1][2]}]\n
        [{matrix2[2][0]}] [{matrix2[2][1]}] [{matrix2[2][2]}]''')

print("\n==== SUM OF BOTH MATRICES ====")

for colSum in range(3):
    for rowSum in range(3):
        sumMatrix[colSum][rowSum] = matrix1[colSum][rowSum] + matrix2[colSum][rowSum]

print(f'''
        [{sumMatrix[0][0]}] [{sumMatrix[0][1]}] [{sumMatrix[0][2]}]\n
        [{sumMatrix[1][0]}] [{sumMatrix[1][1]}] [{sumMatrix[1][2]}]\n
        [{sumMatrix[2][0]}] [{sumMatrix[2][1]}] [{sumMatrix[2][2]}]''')
