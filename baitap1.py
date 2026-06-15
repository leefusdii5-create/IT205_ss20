# 1. ZeroDivisionError: division by zero
# Xảy ra khi xử lý ShowMaker:
# ("ShowMaker", "15", "0", "10")
# Công thức:
# kda = (15 + 10) / 0
# Python không cho phép chia cho 0 nên phát sinh:
# ZeroDivisionError: division by zero
# Do không có try-except nên chương trình bị dừng ngay lập tức.

# 2. ValueError
# Nếu xóa ShowMaker khỏi danh sách,
# chương trình sẽ xử lý đến Chovy:
# ("Chovy", "12", "ba", "5")
# Dòng:
# int("ba")
# không thể chuyển chuỗi "ba" thành số nguyên nên phát sinh:
# ValueError: invalid literal for int() with base 10: 'ba'


# 3. Clean Code
# Các tên biến hiện tại:
# ds, x, n, k, d, a
# khó hiểu và không thể hiện rõ ý nghĩa.
# Nên đổi thành:
# ds -> player_stats_list
# x  -> player_stats
# n  -> name
# k  -> kills
# d  -> deaths
# a  -> assists


# 4. DRY (Don't Repeat Yourself)
# Nên tách công thức tính KDA thành hàm riêng:
# def calculate_kda(kills, deaths, assists):
#     return (kills + assists) / deaths
# Lợi ích:
# - Dễ tái sử dụng
# - Dễ bảo trì
# - Dễ kiểm thử
# - Chỉ cần sửa công thức ở một nơi

# Sửa code
data = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5")
]

def calculate_kda(kills, deaths, assists):
    return (kills + assists) / deaths

def process_player_statistics(player_stats_list):
    print("--- BẢNG XẾP HẠNG KDA ---")

    for player_stats in player_stats_list:
        name, kills, deaths, assists = player_stats

        try:
            kills = int(kills)
            deaths = int(deaths)
            assists = int(assists)

            kda = calculate_kda(kills, deaths, assists)
            print(f"{name}: KDA = {kda:.2f}")

        except ZeroDivisionError:
            print(f"{name}: KDA Hoàn hảo (Perfect Game)!")
            continue

        except ValueError:
            print(f"{name}: Lỗi dữ liệu không hợp lệ!")
            continue

process_player_statistics(data)
