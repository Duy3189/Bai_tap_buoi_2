import numpy as ny
# tạo ra một mảng 2 chiều
a = ny.array([[4,5,6,7],[1,9,3,5]])
#max()
print(a.max())
#max(0) --> so theo cột
print(a.max(0))
#max(1) --> so theo hàng
print(a.max(1))