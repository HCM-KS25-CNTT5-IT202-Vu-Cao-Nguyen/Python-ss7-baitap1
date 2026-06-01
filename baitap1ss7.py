student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

# Chuẩn hóa dữ liệu
student_name = student_name.strip().title()
student_code = student_code.strip().upper()
email = email.strip().lower()

# Hiển thị kết quả
print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)

# student_name.strip() không làm thay đổi trực tiếp student_name
# vì strip() trả về một chuỗi mới, không sửa chuỗi gốc.

# student_name.title() không tạo ra kết quả "Nguyen Van A"
# vì kết quả trả về không được gán lại cho biến.

# student_code.upper() không chuyển thành chữ hoa
# vì upper() chỉ tạo chuỗi mới và không thay đổi chuỗi ban đầu.

# email.lower() không chuyển thành chữ thường
# vì kết quả của lower() không được lưu lại.

# Muốn các phương thức xử lý chuỗi có hiệu lực,
# phải gán kết quả trả về cho biến hoặc một biến mới.