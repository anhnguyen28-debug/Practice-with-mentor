def tinh_luong(gio_lam, luong_moi_gio):
    if gio_lam <= 40:
        luong = gio_lam * luong_moi_gio
    else:
        gio_lam_them = gio_lam - 40
        luong = 40 * luong_moi_gio + gio_lam_them * luong_moi_gio * 1.5

    return luong