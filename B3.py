name_patient = input("Nhập tên bệnh nhân: ")
age = int(input("Nhập tuổi bệnh nhân: "))

print(f"Tên: {name_patient}\n Tuổi: {age}")
if age < 6:
    print("ƯU TIÊN: Bệnh nhi - CHuyển thẳng phòng khám nhi.")
elif age >= 80:
    print("ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám lão.")
else:
    print("KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh.")

    # BẮT ĐẦU

# NHẬP tên bệnh nhân
# NHẬP tuổi bệnh nhân

# HIỂN THỊ tên bệnh nhân và tuổi

# NẾU tuổi < 6 THÌ
#     HIỂN THỊ "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám nhi."

# NGƯỢC LẠI NẾU tuổi >= 80 THÌ
#     HIỂN THỊ "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám lão."

# NGƯỢC LẠI
#     HIỂN THỊ "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."

# KẾT THÚC