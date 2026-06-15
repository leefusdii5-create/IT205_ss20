# 1. REFACTORING PLAN (Clean Code Principles áp dụng)
# (1) Single Responsibility Principle (SRP)
# - Mỗi hàm chỉ làm 1 nhiệm vụ:
#   + display_roster: chỉ hiển thị
#   + sign_player: chỉ thêm tuyển thủ
#   + update_player_status: chỉ cập nhật dữ liệu
#   + generate_payroll_report: chỉ tính lương

# (2) PEP8 Naming Convention
# - snake_case cho biến & hàm
# - CONSTANTS viết hoa nếu cần
# - tên rõ nghĩa: player_id, salary, status

# (3) Defensive Programming
# - luôn validate input từ user
# - xử lý KeyError, ValueError, TypeError
# - không để crash hệ thống

# (4) Clean Architecture tách logic
# - business logic tách khỏi input/output
# - dễ test và mở rộng

# 2. LOGGING STRATEGY
# File log: roster_app.log
# Format:
# [%(asctime)s] - [%(levelname)s] - %(message)s
# Levels:
# - INFO: thao tác thành công
# - WARNING: input sai hoặc logic cảnh báo
# - ERROR: lỗi dữ liệu hoặc exception nghiêm trọng

# 3. INPUT / OUTPUT DESIGN - update_player_status
# INPUT:
# - roster_list: list[dict]
# - player_id: str (user nhập)
# - option: int (1 = update salary, 2 = update status)
# - new_salary: float (optional)
# - new_status: str (Active / Benched)
# OUTPUT:
# - cập nhật roster_list trực tiếp
# - in thông báo trạng thái
# EXCEPTIONS:
# - ValueError: nhập salary không phải số
# - KeyError: thiếu key salary/status
# - IndexError: roster rỗng hoặc sai dữ liệu
# HANDLING:
# - try/except cho input salary
# - validate salary > 0
# - .strip().upper() cho player_id

# 4. PSEUDOCODE
# function update_player_status(roster):
#     input player_id
#     normalize player_id
#     find player in roster
#     if not found -> warning log
#     show menu update:
#         1. salary
#         2. status
#     if salary:
#         loop until valid float > 0
#         update salary
#         log INFO
#     if status:
#         switch Active <-> Benched
#         log INFO

# Sửa code
import logging

logging.basicConfig(
    filename="roster_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s"
)

roster = [
    {"player_id": "P01", "name": "Faker", "role": "Mid Lane", "salary": 5000.0, "status": "Active"},
    {"player_id": "P02", "name": "Oner", "role": "Jungle", "salary": 3500.0, "status": "Active"},
    {"player_id": "P03", "name": "Ruler", "role": "ADC", "salary": 6000.0, "status": "Benched"}
]

def find_player(roster_list, player_id):
    player_id = player_id.strip().upper()
    for player in roster_list:
        if player.get("player_id") == player_id:
            return player
    return None

def display_roster(roster_list):
    if not roster_list:
        print("Đội hình hiện đang trống.")
        return

    print("--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    print("ID   | Tên tuyển thủ       | Vị trí     | Lương     | Trạng thái")
    print("-" * 70)

    for p in roster_list:
        try:
            name = p["name"]
            if p.get("status") == "Benched":
                name = f"{name} [DỰ BỊ]"

            print(f"{p['player_id']} | {name} | {p['role']} | {p['salary']} | {p.get('status', 'Unknown')}")

        except KeyError:
            print("Lỗi: Dữ liệu tuyển thủ bị thiếu key.")
            logging.error("Missing key while displaying roster")

    logging.info("Coach viewed the team roster")

def sign_player(roster_list):
    print("--- CHIÊU MỘ TUYỂN THỦ ---")

    player_id = input("Nhập mã: ").strip().upper()

    if find_player(roster_list, player_id):
        print("Mã đã tồn tại.")
        logging.warning(f"Duplicate player ID {player_id}")
        return

    name = input("Tên: ").strip()
    role = input("Vị trí: ").strip()

    while True:
        try:
            salary = float(input("Lương: "))
            if salary <= 0:
                print("Lương phải > 0")
                continue
            break
        except ValueError:
            print("Lương không hợp lệ")
            logging.warning("Invalid salary input")

    roster_list.append({
        "player_id": player_id,
        "name": name,
        "role": role,
        "salary": salary,
        "status": "Active"
    })

    print(f"Đã chiêu mộ {name}")
    logging.info(f"Signed new player {name} with salary {salary}")

def calculate_actual_pay(player):
    if player.get("status") == "Benched":
        return player["salary"] * 0.5
    return player["salary"]

def update_player_status(roster_list):
    player_id = input("Nhập ID: ").strip().upper()
    player = find_player(roster_list, player_id)

    if not player:
        print("Không tìm thấy tuyển thủ.")
        logging.warning(f"Player {player_id} not found")
        return

    print(f"{player['name']} - {player['status']} - {player['salary']}")

    print("1. Cập nhật lương")
    print("2. Cập nhật trạng thái")

    choice = input("Chọn: ").strip()

    if choice == "1":
        while True:
            try:
                new_salary = float(input("Lương mới: "))
                if new_salary <= 0:
                    print("Lương phải > 0")
                    continue

                old_salary = player["salary"]
                player["salary"] = new_salary

                logging.info(f"Updated player {player_id} salary from {old_salary} to {new_salary}")
                print("Cập nhật lương thành công")
                break

            except ValueError:
                print("Sai định dạng lương")

    elif choice == "2":
        print("1. Active")
        print("2. Benched")
        s = input("Chọn trạng thái: ")

        player["status"] = "Active" if s == "1" else "Benched"

        logging.info(f"Updated player {player_id} status to {player['status']}")
        print("Cập nhật trạng thái thành công")

def generate_payroll_report(roster_list):
    print("--- QUỸ LƯƠNG ---")

    total = 0

    for p in roster_list:
        try:
            pay = calculate_actual_pay(p)
            total += pay
            print(p["player_id"], p["name"], p["status"], pay)

        except KeyError:
            print("Thiếu dữ liệu tuyển thủ")
            logging.error("Missing key in payroll calculation")

    print("Tổng:", total)
    logging.info(f"Generated payroll report. Total: {total}")


def menu():
    while True:
        print("""
1. Xem đội hình
2. Chiêu mộ
3. Cập nhật
4. Quỹ lương
5. Thoát
""")

        choice = input("Chọn: ")

        if choice == "1":
            display_roster(roster)
        elif choice == "2":
            sign_player(roster)
        elif choice == "3":
            update_player_status(roster)
        elif choice == "4":
            generate_payroll_report(roster)
        elif choice == "5":
            logging.info("System shutdown")
            break
        else:
            print("Sai lựa chọn")
            logging.warning("Invalid menu choice")


if __name__ == "__main__":
    menu()
