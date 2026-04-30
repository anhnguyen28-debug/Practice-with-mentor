def tinh_diem_cua_hoc_sinh(so_mon_hoc):
    
    tong_he_so = 0
    tong_diem_he_so = 0

    for mon_hoc in range(1, so_mon_hoc + 1):
        diem = float(input(f"Điểm môn học {mon_hoc}: "))
        he_so = float(input(f"Hệ số môn học {mon_hoc}: "))

        tong_he_so += he_so
        tong_diem_he_so += diem * he_so

    diem_trung_binh = tong_diem_he_so / tong_he_so
    print("Số môn học:", so_mon_hoc)
    print("Tổng số hệ số:", tong_he_so)
    print(f"Điểm trung bình của {so_mon_hoc} môn học: {diem_trung_binh:.2f}",)

