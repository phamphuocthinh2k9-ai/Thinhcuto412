print("bai 1")

print(" DANG KY TAI KHOAN")

ho_ten = input("Nhap ho va ten: ")
nam_sinh = int(input("Nhap nam sinh: "))
username = input("Nhap ten dang nhap: ")

tuoi = 2026 - nam_sinh

if tuoi < 15:
    print("Ban chua du tuoi dang ky!")
else:
    ho_ten = ho_ten.strip()
    ho_ten = " ".join(ho_ten.split())
    ho_ten = ho_ten.title()

    username = username.strip()
    username = username.lower()
    username = username.replace(" ", "_")

    print("KET QUA")
    print("Tuoi:", tuoi)
    print("Ho ten chuan hoa:", ho_ten)
    print("Username chuan hoa:", username)
    print("Trang thai: Dang ky tai khoan thanh cong!")
print("bai 2")

print("KIEM TRA MAT KHAU ")

mat_khau = input("Nhap mat khau: ")

dem = 0
chu_hoa = False
chu_thuong = False
chu_so = False
ky_tu_dac_biet = False

for i in mat_khau:
    if i.isupper():
        chu_hoa = True

    elif i.islower():
        chu_thuong = True

    elif i.isdigit():
        chu_so = True

    elif i in "@#$%!&*":
        ky_tu_dac_biet = True

if len(mat_khau) >= 8:
    print("Do dai >= 8: Dat")
    dem += 1
else:
    print("Do dai >= 8: Khong dat")

if chu_hoa and chu_thuong:
    print("Chu hoa va chu thuong: Dat")
    dem += 1
else:
    print("Chu hoa va chu thuong: Khong dat")

if chu_so:
    print("Chu so: Dat")
    dem += 1
else:
    print("Chu so: Khong dat")

if ky_tu_dac_biet:
    print("Ky tu dac biet: Dat")
    dem += 1
else:
    print("Ky tu dac biet: Khong dat")

print("\n===== DANH GIA =====")

if dem == 4:
    print("Mat khau muc do MANH")
elif dem >= 2:
    print("Mat khau muc do TRUNG BINH")
else:
    print("Mat khau muc do YEU")
