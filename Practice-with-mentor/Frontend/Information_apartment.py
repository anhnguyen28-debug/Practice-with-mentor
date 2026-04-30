def xem_thong_tin_nhan_vien(so_nhan_vien):
    
    for i in range(so_nhan_vien):
        ho_ten = input("Nhập họ và tên: ").title()
        tach_ho_ten = ho_ten.split()
        ten = tach_ho_ten[-1]
        ho_va_ten_lot = ""
        for j in range(len(tach_ho_ten) - 1):
            ho_va_ten_lot += tach_ho_ten[j] + " "

        print("Họ và tên lót của nhân viên là:", ho_va_ten_lot)
        print("Tên của nhân viên là:", ten)
        print("Họ tên dầy đủ của nhân viên là:", ho_ten)
        