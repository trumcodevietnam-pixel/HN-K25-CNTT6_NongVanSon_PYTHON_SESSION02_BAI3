# Phân tích và thiết kế giải pháp 
#  Dữ liệu đầu vào (Input):
# - patient_name (Kiểu chuỗi - str): Họ và tên của bệnh nhân.
# - patient_age_str (Kiểu chuỗi nhận từ input(), sau đó ép sang kiểu số nguyên - int): 
# Tuổi của bệnh nhân.

# Dữ liệu đầu ra (Output):
# - Trường hợp dữ liệu lỗi: In thông báo lỗi dạng hệ thống và dừng chương trình.
# - Trường hợp dữ liệu chuẩn: In ra Phiếu khám bệnh điện tử hiển thị rõ ràng Tên, 
# Tuổi và Kết quả phân luồng tương ứng.

#  Đề xuất giải pháp xử lý
# Để tối ưu hiệu năng và tránh việc tính toán lãng phí, cấu trúc mã nguồn sẽ được 
# chia làm 2 tầng điều kiện lồng nhau (Nested if-else):
# Tầng 1 (Kiểm tra Edge Cases - Data Validation): Sử dụng if-else để chặn ngay từ "vòng gửi xe".
# Kiểm tra tên rác bằng phương thức .strip() (loại bỏ toàn bộ khoảng trắng ở hai đầu). Nếu chuỗi sau khi strip mà rỗng "", chứng tỏ tên không hợp lệ.
# Kiểm tra tuổi phi logic bằng toán tử so sánh: age < 0 hoặc age > 150.

# Tầng 2 (Phân luồng nghiệp vụ): Chỉ khi vượt qua tầng 1, hệ thống mới dùng cấu trúc 
# if-elif-else để chia bệnh nhân vào 3 luồng: Bệnh nhi ($< 6$), Người cao tuổi ($\ge 80$),
# và Khám thường (còn lại).

# Thiết kế thuật toán
# Bước 1: Nhận name và age từ bàn phím.
# Bước 2: Kiểm tra điều kiện lỗi
# Bước 3: Phân loại luồng khám
# Bước 4: In ra màn hình "Phiếu khám bệnh điện tử" với đầy đủ thông tin.

patient_name = input("Nhập họ tên bệnh nhân: ")
patient_age = int(input("Nhập tuổi bệnh nhân: "))
if patient_name.strip() == "":
    print("LỖI: Tên không hợp lệ!")
elif patient_age < 0 or patient_age > 150:
    print("LỖI: Tuổi nằm ngoài phạm vi con người (0-150)!")
else:
    if patient_age < 6:
        classification = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
    elif patient_age >= 80:
        classification = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
    else:
        classification = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."
        
    print("\nPHIẾU KHÁM BỆNH")
    print("Tên bệnh nhân:", patient_name)
    print("Tuổi:", patient_age)
    print("Phân luồng:", classification)