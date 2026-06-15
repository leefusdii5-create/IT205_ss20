# Câu 1: Giải thích lỗi IndexError: tuple index out of range
# Dữ liệu của Levi có đầy đủ 3 phần tử:
# - Tên tuyển thủ
# - Số trận đã chơi
# - Điểm MMR
# Vì vậy khi truy cập phần tử thứ 3 (MMR), chương trình hoạt động bình thường.
# Dữ liệu của SofM chỉ có 2 phần tử:
# - Tên tuyển thủ
# - Số trận đã chơi
# Không tồn tại phần tử thứ 3 (MMR).
# Khi chương trình cố truy cập phần tử này,
# Python phát sinh lỗi:
# IndexError: tuple index out of range
# Nguyên nhân:
# Truy cập vào vị trí không tồn tại trong tuple.


# Câu 2: Nếu sửa dữ liệu SofM và tiếp tục chạy đến Optimus
# Dữ liệu MMR của Optimus là "N/A".
# Chương trình cần chuyển MMR sang số nguyên để tính thưởng.
# Tuy nhiên "N/A" không phải là một số hợp lệ.
# Khi thực hiện ép kiểu sang int,
# Python phát sinh lỗi:
# ValueError: invalid literal for int() with base 10: 'N/A'
# Nguyên nhân:
# Dữ liệu nhận được không đúng định dạng số.


# Câu 3: Vai trò của lệnh Debug bằng print()
# Việc in ra bản ghi đang được xử lý giúp xác định
# chương trình đang chạy đến tuyển thủ nào trước khi bị sập.
# Nhờ đó có thể nhanh chóng khoanh vùng dữ liệu gây lỗi.
# Trong trường hợp này sẽ xác định được
# SofM là bản ghi làm chương trình crash.


# Câu 4: Đánh giá tên biến theo Clean Code
# Các tên biến:
# ds, p, t, m, r, b
# Quá ngắn và không thể hiện ý nghĩa nghiệp vụ.
# Nên đổi thành:
# ds -> player_records
# p  -> record
# t  -> name
# m  -> matches
# r  -> mmr
# b  -> bonus
# Lợi ích:
# - Dễ đọc
# - Dễ bảo trì
# - Code tự mô tả ý nghĩa (Self-documenting Code)

# Sửa code
data = [
    ("Levi", 120, 2500),
    ("SofM", 150),
    ("Optimus", 100, "N/A")
]

def calculate_bonus(matches, mmr):
    return (matches * 10) + (mmr * 0.5)

def process_player_records(player_records):
    print("--- BẢNG TÍNH THƯỞNG RP ---")

    for record in player_records:
        name = record[0]

        try:
            matches = record[1]
            mmr = int(record[2])

            bonus = calculate_bonus(matches, mmr)
            print(f"{name}: Nhận được {bonus} RP")

        except IndexError:
            print(f"{name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue

        except ValueError:
            print(f"{name}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue

process_player_records(data)
