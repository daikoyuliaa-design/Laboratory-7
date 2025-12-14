def insertion_sort_asc(column):
    n = len(column)
    i = 1

    while i < n:
        key = column[i]
        j = i - 1

        while j >= 0 and column[j] > key:
            column[j + 1] = column[j]
            j -= 1

        column[j + 1] = key
        i += 1

    return column

def sort_columns(matrix):
    rows = len(matrix)
    cols = len(matrix[0])

    col = 0
    while col < cols:
        column = []
        row = 0

        while row < rows:
            column.append(matrix[row][col])
            row += 1

        insertion_sort_asc(column)
        row = 0
        while row < rows:
            matrix[row][col] = column[row]
            row += 1

        col += 1

    return matrix

def compute_fi(matrix):
    rows = len(matrix)
    fi_values = []

    row = 0
    while row < rows:
        product = 1
        has_elements = False

        col = 0
        while col < len(matrix[0]):
            if col < row:
                product *= matrix[row][col]
                has_elements = True
            col += 1

        if not has_elements:
            product = 0

        fi_values.append(product)
        row += 1

    return fi_values


A = [
    [6, 34, 12, 70, -1],
    [-7, 97, 80, 99, -99],
    [1, 6, -3, 2, -8],
    [3, 33, -1, 0, -78],
    [-3, -5, -8, -56, -23]
]

sorted_matrix = sort_columns([row[:] for row in A])
fi_values = compute_fi(sorted_matrix)

F = 0
i = 0
while i < len(fi_values):
    F += fi_values[i]
    i += 1

print("Відсортована матриця:")
i = 0
while i < len(sorted_matrix):
    print(sorted_matrix[i])
    i += 1

print("\nf_i:", fi_values)
print("F =", F)
