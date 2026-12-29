A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]

# Matrix addition
add = [[0, 0], [0, 0]]

for i in range(2):
    for j in range(2):
        add[i][j] = A[i][j] + B[i][j]

print("Addition:", add)

# Matrix multiplication
mul = [[0, 0], [0, 0]]

for i in range(2):
    for j in range(2):
        for k in range(2):
            mul[i][j] += A[i][k] * B[k][j]

print("Multiplication:", mul)