PHI_DONG_GOI = 3000

mon = [
    {"ma": "M01", "ten": "Bánh mì", "gia": 15000, "con_lai": 10},
    {"ma": "M02", "ten": "Cơm gà", "gia": 35000, "con_lai": 5},
    {"ma": "M03", "ten": "Trà đá", "gia": 5000, "con_lai": 20},
]

gio_hang = {}  # mã món -> số lượng trong giỏ


def them_vao_gio(ma_mon, so_luong):
        for m in mon:
        if m["ma"] == ma_mon:
            moi = gio_hang.get(ma_mon, 0) + so_luong
            if moi > m["con_lai"]:
                return False
            gio_hang[ma_mon] = moi
            return True
    return False


def xem_gio_hang():
    tong = 0
    for ma, sl in gio_hang.items():
        for m in mon:
            if m["ma"] == ma:
                thanh_tien = m["gia"] * sl
                print(f'{m["ten"]} x{sl}: {thanh_tien}')
                tong += thanh_tien
    return tong


def thanh_toan(tien_khach_dua):
    if not gio_hang:
        return -1
    tong = 0
    for ma, sl in gio_hang.items():
        for m in mon:
            if m["ma"] == ma:
                tong += m["gia"] * sl
    phai_tra = tong + PHI_DONG_GOI
    if tien_khach_dua < phai_tra:
        return -1
    for ma, sl in gio_hang.items():
        for m in mon:
            if m["ma"] == ma:
                m["con_lai"] -= sl
    gio_hang.clear()
    return tien_khach_dua - phai_tra


if __name__ == "__main__":
    print("Đặt món căng tin")
