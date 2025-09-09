def quan_ly_diem_so():
    bang_diem={}
    #Số lượng sinh viên
    so_sv=int(input("Nhập số sinh viên: "))
    for i in range(1,so_sv+1):
        print(f"Sinh vien thu {i}: ")
        ma_sv = input("Nhập mã sinh viên: ")
        so_mon_hoc = int(input("Nhập số môn học: "))
        danh_sach_diem={}
        #Nhập điểm của từng sinh viên
        for i in range(so_mon_hoc):
            mon= input(f"Nhập tên môn học thứ {i+1}: ")
            diem=float(input(f"Nhâp điểm môn {mon}: "))
            danh_sach_diem[mon]=diem
        bang_diem[ma_sv]=danh_sach_diem
        #in ra kết quả
        # bang_Diem là dictionary có dạng cặp là (ma_sv,danh_Sach_diem)
        #items trả về từng căp trong danh sách
    for ma_sv, danh_sach_diem in bang_diem.items():
        list_mon_no=[]
        for mon, diem in danh_sach_diem.items():
            if diem<5:
                list_mon_no.append(mon)
        if len(list_mon_no)==0:
            print(f"Sinh vien {ma_sv} không nợ môn")
        else:
            print(f"Sinh viên {ma_sv} nợ :")
            for i in list_mon_no:
                print(f"- {i}")
quan_ly_diem_so()