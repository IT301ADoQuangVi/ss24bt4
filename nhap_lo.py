"""Nhập lô mã đơn Ahamove bằng bảng băm."""


def make_stock():
    """Có sẵn. Các mã đơn đã có trong hệ thống (list theo thứ tự nhập)."""
    return ["AH000101", "AH000102", "AH000105", "AH000109", "AH000112"]


def normalize(text):
    """Có sẵn. Chuẩn hóa mã đơn: bỏ khoảng trắng, viết hoa; mã đúng có dạng AH và 6 chữ số, sai thì báo lỗi."""
    code = text.strip().upper()
    if len(code) != 8 or code[:2] != "AH" or not code[2:].isdigit():
        raise ValueError("Mã đơn không hợp lệ: " + text.strip())
    return code


def parse_batch(text):
    """Tách lô, chuẩn hóa mọi mã và giữ nguyên thứ tự cũng như mã lặp."""
    codes = []
    for item in text.split(","):
        if item.strip():
            codes.append(normalize(item))

    if not codes:
        raise ValueError("Lô không có mã nào")

    return codes


def first_duplicate(codes):
    """Trả vị trí lần đầu và vị trí lặp đầu tiên, đều tính từ 1."""
    first_positions = {}

    for index, code in enumerate(codes, start=1):
        if code in first_positions:
            return first_positions[code], index
        first_positions[code] = index

    return None


def import_batch(stock, known, codes):
    """Thêm mã mới; trả số lượng đã thêm và danh sách mã bị bỏ theo thứ tự."""
    added = 0
    skipped = []

    for code in codes:
        if code in known:
            skipped.append(code)
        else:
            stock.append(code)
            known.add(code)
            added += 1

    return added, skipped


def position_of(positions, text):
    """Tra vị trí mã bằng từ điển, không duyệt danh sách."""
    code = normalize(text)
    return positions.get(code)
