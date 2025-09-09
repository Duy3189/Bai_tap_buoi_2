import math
#hàm phương trình bậc nhất
def pt1(he_so):
    a,b = he_so
    if a==0:
        if b==0:
            print("Phương trình vô số nghiệm")
        else:
            print("Phương trình vô nghiệm")
    else:
        print(f"Phương trình có nghiêm là x= {-b/a}")

#hàm phương trình bậc 2
def ptb2(he_so):
    a,b,c = he_so
    if (a==0):
        if (b==0):
            if(c==0):
                print("Phương trình vô số nghiệm")
            else:
                print("phương trình vô nghiệm")
        else:
            print(f"Phương trình có một nghiệm x= {-b/a}")
    else:
        denta=b*b-4*a*c
        if (denta==0):
            print(f"PT có nghiệm kép x1=x2= {-b/(2*a)}")
        elif (denta<0):
            print("Phương trình vô nghiêm")
        else:
            print(f"Phương trình có 2 nghiệm x1={(-b-math.sqrt(denta)/(2*a))}, x2={(-b-math.sqrt(denta)/(2*a))}")
#Nhập dữ liệu
a = list(map(int, input("Nhập hệ số: ").split()))
if len(a)==2:
    pt1(a)
else:
    ptb2(a)