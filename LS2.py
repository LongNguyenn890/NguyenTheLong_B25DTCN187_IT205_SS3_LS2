# Hệ thống vần tiếp tục chạy tính thưởng và gửi email dù đã vào nhánh cảnh báo vì if chỉ kiểm tra điều kiện và thực hiện khối lệnh bên trong nó. Sau khi chạy xong if, chương trình vẫn tiếp tục thực hiện các lệnh phía dưới

print('--- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ---')
for employee_number in range(1,4):
    print('--- Đang xử lí nhân viến số', employee_number, '---')
    working_days = int(input('Nhập số ngày công trong tháng: '))

    if working_days == 0:
        print('CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.')
    else:
        bonus_amount = working_days * 200_000
        print('-> Đã gửi email: Chúc mừng nhận được ', bonus_amount, 'VNĐ tiền thưởng')
    print('-------------------------------------\n')

print('Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên')