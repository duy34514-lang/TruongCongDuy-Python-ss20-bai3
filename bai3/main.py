import logging


logging.basicConfig(
    filename="tournament_app.log",
    filemode='w',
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


def find_match_by_id(match_list, match_id):
    """
    Find match by id.
    """
    for match in match_list:
        if match["match_id"] == match_id:
            return match

    return None


def input_non_negative_score(message):
    """
    Input score >= 0.
    """
    while True:
        try:
            score = int(input(message))

            if score < 0:
                print(
                    "Điểm số phải lớn hơn "
                    "hoặc bằng 0."
                )

                logging.error(
                    "Negative score input "
                    "detected: %s",
                    score
                )

                continue

            return score

        except ValueError as error:
            print(
                "Điểm số phải là số nguyên. "
                "Vui lòng nhập lại."
            )

            logging.error(
                "Invalid score input. "
                "Error: %s",
                error
            )


def display_matches(match_list):
    """
    Display match list.
    """
    if not match_list:
        print(
            "Hiện chưa có trận đấu nào "
            "trong hệ thống."
        )
        return

    print(
        "\n--- LỊCH THI ĐẤU & "
        "KẾT QUẢ ---"
    )

    print(
        f"{'Mã trận':<10}"
        f"{'Đội A':<18}"
        f"{'Đội B':<18}"
        f"{'Tỷ số':<10}"
        f"{'Trạng thái'}"
    )

    print("-" * 70)

    for match in match_list:

        try:
            score = (
                f"{match['score_a']}"
                f"-"
                f"{match['score_b']}"
            )

            print(
                f"{match['match_id']:<10}"
                f"{match['team_a']:<18}"
                f"{match['team_b']:<18}"
                f"{score:<10}"
                f"{match['status']}"
            )

        except KeyError as error:

            logging.error(
                "Missing key while "
                "displaying matches: %s",
                error
            )

            print(
                "Lỗi dữ liệu trận đấu."
            )

    logging.info(
        "User viewed the match list."
    )


def add_match(match_list):
    """
    Add new match.
    """
    print(
        "\n--- THÊM TRẬN ĐẤU MỚI ---"
    )

    match_id = input(
        "Nhập mã trận đấu: "
    ).strip()

    if not match_id:

        print(
            "Mã trận đấu không được "
            "để trống."
        )

        logging.warning(
            "User tried to add a "
            "match with empty match ID."
        )

        return

    if find_match_by_id(
        match_list,
        match_id
    ):

        print(
            f"Lỗi: Mã trận đấu "
            f"{match_id} đã tồn tại."
        )

        logging.warning(
            "Match ID %s already exists.",
            match_id
        )

        return

    team_a = input(
        "Nhập tên Đội A: "
    ).strip()

    team_b = input(
        "Nhập tên Đội B: "
    ).strip()

    if not team_a or not team_b:

        print(
            "Tên đội không được "
            "để trống."
        )

        logging.warning(
            "User tried to add a "
            "match with empty team name."
        )

        return

    match_list.append(
        {
            "match_id": match_id,
            "team_a": team_a,
            "team_b": team_b,
            "score_a": 0,
            "score_b": 0,
            "status": "Pending"
        }
    )

    print(
        f"Thành công: Đã thêm "
        f"trận đấu {match_id}."
    )

    logging.info(
        "Match %s added successfully",
        match_id
    )


def update_score(match_list):
    """
    Update match score.
    """
    print(
        "\n--- CẬP NHẬT "
        "TỶ SỐ TRẬN ĐẤU ---"
    )

    match_id = input(
        "Nhập mã trận đấu "
        "cần cập nhật: "
    ).strip()

    match = find_match_by_id(
        match_list,
        match_id
    )

    if match is None:

        print(
            f"Không tìm thấy trận đấu "
            f"mang mã {match_id}."
        )

        logging.warning(
            "User tried to update "
            "non-existing match %s",
            match_id
        )

        return

    print(
        f"\nTrận đấu: "
        f"{match['team_a']} vs "
        f"{match['team_b']} "
        f"({match['status']})"
    )

    score_a = input_non_negative_score(
        "Nhập điểm Đội A: "
    )

    score_b = input_non_negative_score(
        "Nhập điểm Đội B: "
    )

    match["score_a"] = score_a
    match["score_b"] = score_b

    if score_a == 0 and score_b == 0:

        confirm = input(
            "Tỷ số đang là 0-0. "
            "Trọng tài có xác nhận "
            "trận đã hoàn thành không? "
            "(y/n): "
        ).lower()

        if confirm == "y":
            match["status"] = "Completed"
        else:
            match["status"] = "Pending"

    else:
        match["status"] = "Completed"

    print(
        f"Thành công: Đã cập nhật "
        f"tỷ số trận đấu {match_id}."
    )

    logging.info(
        "Match %s score updated "
        "successfully",
        match_id
    )


def determine_winner(match):
    """
    Determine winner.
    """
    if match["status"] == "Pending":
        return "Not Started"

    if match["score_a"] > match["score_b"]:
        return match["team_a"]

    if match["score_b"] > match["score_a"]:
        return match["team_b"]

    return "Draw"


def generate_report(match_list):
    """
    Generate report.
    """
    print(
        "\n--- BÁO CÁO "
        "THỐNG KÊ GIẢI ĐẤU ---"
    )

    completed_count = 0

    try:

        for match in match_list:

            if match["status"] != "Completed":
                continue

            winner = determine_winner(
                match
            )

            print(
                f"{match['match_id']}: "
                f"{match['team_a']} "
                f"{match['score_a']}-"
                f"{match['score_b']} "
                f"{match['team_b']} | "
                f"Kết quả: {winner}"
            )

            completed_count += 1

    except KeyError as error:

        logging.error(
            "Missing key while "
            "generating report: %s",
            error
        )

    if completed_count == 0:
        print(
            "Chưa có trận đấu nào "
            "hoàn thành."
        )

    print(
        f"\nTổng số trận đã "
        f"hoàn thành: "
        f"{completed_count}"
    )

    logging.info(
        "User generated "
        "tournament report."
    )


def display_menu():
    print(
        "\n===== HỆ THỐNG "
        "QUẢN LÝ GIẢI ĐẤU "
        "RIKKEI ESPORTS ====="
    )
    print(
        "1. Hiển thị lịch thi đấu "
        "& Kết quả"
    )
    print(
        "2. Thêm trận đấu mới"
    )
    print(
        "3. Cập nhật tỷ số trận đấu"
    )
    print(
        "4. Báo cáo thống kê"
    )
    print(
        "5. Thoát chương trình"
    )
    print("=" * 50)


def main():
    while True:

        display_menu()

        choice = input(
            "Chọn chức năng (1-5): "
        ).strip()

        if choice == "1":
            display_matches(matches)

        elif choice == "2":
            add_match(matches)

        elif choice == "3":
            update_score(matches)

        elif choice == "4":
            generate_report(matches)

        elif choice == "5":

            logging.info(
                "Tournament system closed."
            )

            print(
                "Thoát chương trình."
            )

            break

        else:

            print(
                "Lựa chọn không hợp lệ."
            )

            logging.warning(
                "Invalid menu choice selected"
            )


if __name__ == "__main__":
    main()
    # dài quá
