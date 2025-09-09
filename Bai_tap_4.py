import math
x=float(input("Nhâp giá trị của cos: "))
#dừng khi nhỏ hơn epsilon, càng nhỏ càng chính xác
epsilon = 1e-8
gia_tri=1
tong =1
n=1
while abs(gia_tri)>epsilon:
    gia_tri=-gia_tri*(x*x)/((2*n)*(2*n-1))
    n=n+1
    tong=tong+gia_tri
print(f"cos({x})={tong}")