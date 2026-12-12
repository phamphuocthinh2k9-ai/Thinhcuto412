print(" Bài 1")

text = input("Nhập đoạn văn bản: ")

keyword = input("Nhập từ khóa: ")

if keyword.lower() in text.lower():
    print("Tìm thấy từ khóa trong văn bản!")
else:
    print("Không tìm thấy từ khóa trong văn bản!")

print(" Bài 2")

cau_van = input("Nhập một câu: ")

word_list = cau_van.split()

so_luong_tu = len(word_list)

print("Số lượng từ:", so_luong_tu)
print("Danh sách từ:", word_list)

print(" Bài 3")

text = input("Nhập đoạn văn bản: ")

word_old = input("Nhập từ cần thay thế: ")
word_new = input("Nhập từ mới: ")

if text.find(word_old) != -1:
    new_text = text.replace(word_old, word_new)
    print("Văn bản mới:", new_text)
else:
    print("Không tìm thấy từ cần thay thế!")

print(" Bài 4")

cau_van = input("Nhập câu văn: ")

word_list = cau_van.split()

cau_van_moi = " ".join(word_list)

cau_van_moi = cau_van_moi.lower()

cau_van_moi = cau_van_moi.capitalize()

print("Câu văn sau khi chuẩn hóa:", cau_van_moi)
print(" Bài 5")

text = input("Nhập đoạn văn: ")

word_list = text.lower().split()

tu_nhieu_nhat = ""

nhieu_nhat = 0

for tu in word_list:
    so_lan = word_list.count(tu)

    if so_lan > nhieu_nhat:
        nhieu_nhat = so_lan
        tu_nhieu_nhat = tu

print("Từ xuất hiện nhiều nhất:", tu_nhieu_nhat)
print("Số lần xuất hiện:", nhieu_nhat)
