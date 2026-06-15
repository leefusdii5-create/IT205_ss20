# (1) PHÂN TÍCH & CLEAN CODE

# Vấn đề 1: Không có kiến trúc rõ ràng (monolithic design)
# - Toàn bộ hệ thống bị dồn vào một file và một vòng lặp menu.
# - Vi phạm nguyên tắc Separation of Concerns (tách biệt trách nhiệm).
# - Khó mở rộng (thêm chức năng sẽ làm code phình to và khó kiểm soát).

# Vấn đề 2: Thiếu chuẩn hóa dữ liệu đầu vào
# - Dữ liệu match là dictionary nhưng không được validate trước khi xử lý.
# - Có thể thiếu key như score_a, score_b gây KeyError.
# - Không có cơ chế kiểm tra kiểu dữ liệu (string/int).

# Vấn đề 3: Thiếu Exception Handling toàn diện
# - Input người dùng không được kiểm soát chặt.
# - Các lỗi có thể xảy ra:
#   + ValueError khi nhập điểm không phải số
#   + KeyError khi dictionary thiếu dữ liệu
#   + Logic lỗi khi score âm hoặc không hợp lệ
# - Hệ thống dễ crash nếu gặp input sai.

# Vấn đề 4: Logic xử lý trạng thái trận đấu chưa chặt chẽ
# - Có case 0-0 nhưng vẫn Completed nếu không có xác nhận rõ ràng.
# - Không có rule thống nhất để xác định "Completed".

# Vấn đề 5: Thiếu logging hoặc logging không đủ chi tiết (trong code cũ)
# - Không ghi lại đầy đủ hành vi người dùng.
# - Không hỗ trợ debug khi hệ thống lỗi trong production.
# - Khó trace lại nguyên nhân lỗi khi hệ thống bị crash.

# Vấn đề 6: Thiếu validation nghiệp vụ
# - Không kiểm tra:
#   + match_id rỗng
#   + team name rỗng
#   + score âm
#   + match_id trùng
# - Dữ liệu bẩn có thể đi vào hệ thống.

# Vấn đề 7: Vi phạm Clean Code (Naming & Structure)
# - Biến và hàm chưa rõ trách nhiệm riêng biệt trong bản gốc.
# - Cần tách:
#   + display_matches
#   + add_match
#   + update_score
#   + generate_report
#   + determine_winner
# - Giúp code dễ đọc, dễ test, dễ bảo trì.

# Vấn đề 8: Thiếu Unit Test bảo vệ logic
# - Không có test cho determine_winner.
# - Không đảm bảo logic đúng khi refactor hoặc thay đổi yêu cầu.

# KẾT LUẬN:
# Hệ thống cũ có 3 vấn đề chính:
# 1. Thiếu kiến trúc (monolithic)
# 2. Thiếu validation + exception handling
# 3. Thiếu logging + testing

# Sửa code
import logging

logging.basicConfig(
    filename="tournament_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s"
)

matches = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed"
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
]


def find_match(match_list, match_id):
    for match in match_list:
        if match.get("match_id") == match_id:
            return match
    return None


def display_matches(match_list):
    if not match_list:
        print("Hiện chưa có trận đấu nào trong hệ thống.")
        return

    print("--- LỊCH THI ĐẤU & KẾT QUẢ ---")
    print("Mã trận   | Đội A | Đội B | Tỷ số | Trạng thái")
    print("-" * 60)

    for m in match_list:
        score = f"{m.get('score_a', 0)}-{m.get('score_b', 0)}"
        print(f"{m['match_id']:<10} {m['team_a']:<6} {m['team_b']:<6} {score:<6} {m['status']}")

    logging.info("User viewed the match list.")


def add_match(match_list):
    print("--- THÊM TRẬN ĐẤU MỚI ---")

    match_id = input("Nhập mã trận đấu: ").strip()
    if not match_id:
        print("Mã trận đấu không được để trống.")
        logging.warning("User tried to add empty match ID.")
        return

    if find_match(match_list, match_id):
        print(f"Lỗi: Mã trận đấu {match_id} đã tồn tại.")
        logging.warning(f"Match ID {match_id} already exists.")
        return

    team_a = input("Nhập tên Đội A: ").strip()
    team_b = input("Nhập tên Đội B: ").strip()

    if not team_a or not team_b:
        print("Tên đội không được để trống.")
        logging.warning("User tried to add match with empty team name.")
        return

    match_list.append({
        "match_id": match_id,
        "team_a": team_a,
        "team_b": team_b,
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    })

    print(f"Thành công: Đã thêm trận đấu {match_id}.")
    logging.info(f"Match {match_id} added successfully")


def get_valid_score(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value < 0:
                print("Điểm số phải lớn hơn hoặc bằng 0.")
                logging.error(f"Negative score input detected: {value}")
                continue
            return value
        except ValueError as e:
            print("Điểm số phải là số nguyên. Vui lòng nhập lại.")
            logging.error(f"Invalid score input. Error: {e}")


def update_score(match_list):
    print("--- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ---")

    match_id = input("Nhập mã trận đấu cần cập nhật: ").strip()
    match = find_match(match_list, match_id)

    if not match:
        print(f"Không tìm thấy trận đấu mang mã {match_id}.")
        logging.warning(f"User tried to update non-existing match {match_id}")
        return

    print(f"Trận đấu: {match['team_a']} vs {match['team_b']} ({match['status']})")

    score_a = get_valid_score("Nhập điểm Đội A: ")
    score_b = get_valid_score("Nhập điểm Đội B: ")

    if score_a == 0 and score_b == 0:
        confirm = input("Tỷ số 0-0. Xác nhận hoàn thành? (y/n): ").lower()
        if confirm != "y":
            match["score_a"] = score_a
            match["score_b"] = score_b
            logging.info(f"Match {match_id} updated (0-0 not completed)")
            print(f"Thành công: Đã cập nhật tỷ số trận đấu {match_id}.")
            return

    match["score_a"] = score_a
    match["score_b"] = score_b
    match["status"] = "Completed"

    print(f"Thành công: Đã cập nhật tỷ số trận đấu {match_id}.")
    logging.info(f"Match {match_id} score updated successfully")


def determine_winner(match):
    try:
        if match.get("status") == "Pending":
            return "Not Started"

        a = match.get("score_a")
        b = match.get("score_b")

        if a > b:
            return match["team_a"]
        if b > a:
            return match["team_b"]
        return "Draw"
    except KeyError:
        return "Invalid Data"


def generate_report(match_list):
    print("--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---")

    completed = 0

    for match in match_list:
        if match.get("status") != "Completed":
            continue

        winner = determine_winner(match)
        print(f"{match['match_id']}: {match['team_a']} {match['score_a']}-{match['score_b']} {match['team_b']} | Kết quả: {winner}")
        completed += 1

    print(f"\nTổng số trận đã hoàn thành: {completed}")
    logging.info("User generated tournament report.")


def menu():
    while True:
        print("""
===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====
1. Hiển thị lịch thi đấu & Kết quả
2. Thêm trận đấu mới
3. Cập nhật tỷ số trận đấu
4. Báo cáo thống kê
5. Thoát
=====================================================
""")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            display_matches(matches)
        elif choice == "2":
            add_match(matches)
        elif choice == "3":
            update_score(matches)
        elif choice == "4":
            generate_report(matches)
        elif choice == "5":
            logging.info("System shutdown by user.")
            print("Thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ.")
            logging.warning("Invalid menu choice selected")


if __name__ == "__main__":
    menu()
