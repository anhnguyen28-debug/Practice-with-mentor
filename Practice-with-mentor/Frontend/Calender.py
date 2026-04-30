def xem_lich(thang):
    if thang in [1,3,5,7,8,10,12]:
        return ("31 ngày")
    elif thang in [4,6,9,11]:
        return ("30 ngày")
    elif thang == 2:
        nam = int(input("Nhập năm (Kiểm tra xem năm có phải là năm nhuận không): "))
        if nam % 400 == 0 or (nam % 4 == 0 and nam % 100 != 0):
            return ("29 ngày")
        else:
            return ("28 ngày")