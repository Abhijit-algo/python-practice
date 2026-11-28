matrix = [list(range(1, 4)), list(range(4, 7)), list(range(7, 10))]

flat_list = [num for row in matrix for num in row]
print(flat_list)
