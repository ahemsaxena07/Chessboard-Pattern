import numpy as np
arr = np.zeros((8,8), dtype = np.int64)
print("Create an 8*8 zero array of int dtype\n")
print(arr,"\n")

arr[::2, 1::2] = 1
arr[1::2, ::2] = 1
print("Use slice indexing to set alternating squares to 1 (like a chessboard)\n")
print(arr,"\n")

four = arr[:4,:4]
print("Extract the top-left 4*4 subgrid using fancy indexing\n")
print(four,"\n")

idx = [0, 1, 2, 3, 4, 5, 6, 7]
diag = arr[idx, idx]
print("Task 3b main diagonal (fancy indexing):")
print(diag, "\n")

print("Set every square in row 3 to 9 in one line\n")
line = arr
line[2] = 9
print(line,"\n")

print("Use np.where to replace all 1s with 255 (greyscale white)\n")
last = np.where(arr == 1, 255, arr)
print(last)