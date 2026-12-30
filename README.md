# Ahamove Batch Import CLI

**Instructor demo / teaching reference solution**

Bản mã mẫu minh họa cách nhập lô mã đơn bằng bảng băm: chuẩn hóa mã, phát hiện trùng trong một lượt, loại mã đã tồn tại và tra vị trí bằng từ điển.

> **Lưu ý học thuật:** Đề gốc quy định AI-0 (tự làm, không dùng AI). Repository này là bản tham khảo do người hướng dẫn chuẩn bị để demo trên lớp, không phải bài nộp thể hiện quá trình tự làm của học viên.

## Chạy chương trình

```bash
python main.py
```

## Chạy kiểm tra

```bash
python kiem_tra.py
```

Bộ kiểm tra gồm 4 mục: tách/chuẩn hóa và tìm lần lặp đầu; nhập lô và tra vị trí; hiệu năng 200.000 mã; chạy thử CLI.

## Các tệp

- `nhap_lo.py`: các hàm nghiệp vụ và cấu trúc bảng băm.
- `main.py`: menu dòng lệnh.
- `kiem_tra.py`: bộ kiểm tra của đề.
- `PHAN_TICH.md`: thiết kế, lưu đồ, chạy tay và Big-O.

## Ý tưởng chính

Dùng `stock` để giữ thứ tự, `known` để kiểm tra tồn tại, `positions` để tra vị trí. Với mỗi mã trong lô, chuẩn hóa trước, tra trong bảng băm rồi mới ghi nhận.
