import numpy as np

A = np.arange(10, 51)

even_nums = A[A % 2 == 0]

div5_gt25 = A[(A % 5 == 0) & (A > 25)]

A_adjusted = A[:40]     
A_matrix = A_adjusted.reshape(5, 8)

second_row = A_matrix[1]
last_column = A_matrix[:, -1] 

mean_val = np.mean(A_matrix)
median_val = np.median(A_matrix)
std_val = np.std(A_matrix)

print("Original Array A:\n", A)
print("\nEven numbers:\n", even_nums)
print("\nNumbers divisible by 5 and > 25:\n", div5_gt25)
