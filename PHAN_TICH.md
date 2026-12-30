# Phân tích và thiết kế: nhập lô mã đơn Ahamove

> **Bản demo giảng dạy / lời giải tham khảo.** Đề gốc quy định AI-0, vì vậy tài liệu này dành cho người hướng dẫn trình diễn thuật toán, không phải bài nộp tự làm của học viên.

## 1. Input / Output

| Chức năng | Input | Output thông thường | Bẫy và cách xử lý |
|---|---|---|---|
| 1. Xem mã | Không | In từng mã theo vị trí từ 1, cuối cùng `Có n mã` | Kho rỗng vẫn in `Có 0 mã` |
| 2. Kiểm tra lô | Chuỗi mã phân tách bằng dấu phẩy | In số mã và kết luận không lặp hoặc vị trí lần lặp đầu tiên | Chuẩn hóa chữ thường/khoảng trắng; lô rỗng báo `Lô không có mã nào`; mã sai báo lỗi và không làm thay đổi kho |
| 3. Nhập lô | Chuỗi mã phân tách bằng dấu phẩy | Thêm mã mới, in số thêm và số bỏ; nếu có mã bỏ thì liệt kê theo thứ tự gặp | Mã trùng trong kho hoặc trong chính lô chỉ bị bỏ; nếu bất kỳ mã nào sai thì cả lô không được nhập |
| 4. Tra mã | Một chuỗi mã | In vị trí hoặc `Chưa có mã ...` | Chuẩn hóa trước khi tra; mã sai báo lỗi |
| 5. Thoát | Lựa chọn 5 | In tổng số mã và kết thúc | Không phụ thuộc số lượt menu trước đó |
| Lựa chọn khác | Chuỗi lựa chọn | Báo lựa chọn không hợp lệ và hiện lại menu | Không làm chương trình dừng |

## 2. Luồng chương trình

1. Tạo `stock` từ dữ liệu mẫu.
2. Tạo `known = set(stock)` để kiểm tra mã đã tồn tại.
3. Tạo `positions` ánh xạ mã sang vị trí từ 1.
4. Hiện menu và đọc lựa chọn.
5. Chức năng kiểm tra/nhập lô gọi `parse_batch` trước. Hàm này chuẩn hóa toàn bộ mã; nếu có mã sai, ném lỗi trước khi thao tác nhập bắt đầu.
6. Chức năng kiểm tra gọi `first_duplicate`, không thay đổi kho.
7. Chức năng nhập gọi `import_batch`, sau đó cập nhật `positions` cho mã mới.
8. Chức năng tra gọi `position_of`. Lựa chọn 5 in tổng số mã và thoát; lựa chọn khác báo lỗi rồi quay lại menu.

## 3. Các bước, lưu đồ của first_duplicate

**Các bước thuật toán**

- B1: Tạo từ điển rỗng `first_positions`, lưu mã đã gặp và vị trí xuất hiện đầu tiên.
- B2: Duyệt từng mã từ trái sang phải, vị trí bắt đầu từ 1.
- B3: Nếu mã đã có trong từ điển, trả về (vị trí đầu tiên, vị trí hiện tại) ngay lập tức.
- B4: Nếu chưa có, lưu vị trí hiện tại của mã.
- B5: Duyệt hết mà không gặp mã đã tồn tại thì trả về `None`.

**Lưu đồ**

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Tạo first_positions rỗng]
    B --> C{Còn mã tiếp theo?}
    C -- Không --> D[Trả về None]
    C -- Có --> E[Đọc mã và vị trí]
    E --> F{Mã đã có trong dict?}
    F -- Có --> G[Trả vị trí đầu và vị trí hiện tại]
    F -- Không --> H[Lưu mã với vị trí hiện tại]
    H --> C
    D --> I([Kết thúc])
    G --> I
```

**Chạy tay với lô 201, 202, 203, 202, 201** (viết gọn phần mã là sáu chữ số cuối):

| Vị trí | Mã | Đã gặp chưa? | Từ điển sau bước |
|---:|---|---|---|
| 1 | 201 | Chưa | {201: 1} |
| 2 | 202 | Chưa | {201: 1, 202: 2} |
| 3 | 203 | Chưa | {201: 1, 202: 2, 203: 3} |
| 4 | 202 | Rồi, lần đầu ở vị trí 2 | Dừng, trả (2, 4) |

Mã thứ 4 là lần lặp đầu tiên được phát hiện. Không tiếp tục đến mã thứ 5.

## 4. Vì sao giữ ba cấu trúc song song?

| Cấu trúc | Dùng để trả lời | Cập nhật khi nào? |
|---|---|---|
| `stock` (list) | Cần in danh sách theo đúng thứ tự nhập, lấy mã theo vị trí | Chỉ thêm mã mới vào cuối khi nhập thành công |
| `known` (set) | Mã này đã có trong hệ thống hoặc đã gặp trước đó trong lô chưa? | Khởi tạo từ stock; thêm ngay khi một mã mới được chấp nhận |
| `positions` (dict) | Mã này nằm ở vị trí nào? | Khởi tạo từ stock; thêm mã mới với vị trí bằng độ dài stock sau khi thêm |

Ba cấu trúc không thay thế nhau: list giữ thứ tự; set kiểm tra tồn tại trung bình O(1); dict tra vị trí trung bình O(1). Khi nhập, phải cập nhật cả ba để dữ liệu nhất quán.

## 5. Số phép so và Big-O

Bản cũ so mã hiện tại với tất cả mã đứng trước. Với lô 200.000 mã không lặp, số phép so là:

`1 + 2 + ... + 199.999 = 200.000 × 199.999 / 2 = 19.999.900.000` phép so.

| Thao tác | Cách cũ | Cách mới dùng bảng băm |
|---|---|---|
| Kiểm tra lô | O(n²) so từng mã với các mã trước | O(n) trung bình, O(n) bộ nhớ phụ |
| Nhập lô | O(n²) nếu dò list cho từng mã, chưa kể kiểm tra trùng trong lô | O(n) trung bình, O(n) bộ nhớ phụ |
| Tra một mã | O(n) với list | O(1) trung bình với dict |

Với bảng băm, mỗi lần tra/thêm có độ phức tạp trung bình O(1), nên duyệt n mã mất O(n) trung bình. Trường hợp xấu do va chạm có thể cao hơn, nhưng dict/set của Python tự xử lý va chạm.
