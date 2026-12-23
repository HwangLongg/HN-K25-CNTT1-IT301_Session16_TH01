# Phân tích và thiết kế: bảng giá Bách Hóa Xanh

## 1. Input / Output

Dữ liệu ban đầu là list gồm 5 cặp [tên, giá], giữ thứ tự nhập hàng. Tên là chuỗi, giá là số nguyên (đồng/kg).

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bảng giá | Chọn 1 | In danh sách theo giá tăng dần, ví dụ 1. Hành lá - 8000 đ/kg | Cùng giá thì xếp theo tên; bảng gốc không thay đổi |
| 2. Thêm mặt hàng | Tên (chuỗi), giá (chuỗi rồi đổi thành int) | Đã thêm Bí đỏ | Lỗi: Tên mặt hàng không được để trống; Lỗi: Mặt hàng đã có: hành lá; Lỗi: Giá phải là số nguyên từ 1000 đến 500000 |
| 3. Đổi giá | Tên và giá mới | Đã đổi giá Cà chua: 25000 -> 7000 | Lỗi: Không có mặt hàng Bắp cải; lỗi tên trống hoặc giá không hợp lệ |
| 4. k món rẻ nhất | k (chuỗi rồi đổi thành int) | In k dòng đầu của bảng xếp giá tăng dần | Lỗi: Số mặt hàng phải từ 1 đến 6 (nếu hiện có 6 món) |
| 5. Thoát | Chọn 5 | Đang có 6 mặt hàng. Tạm biệt! | Không có |

Các trường hợp biên:

- Tên được bỏ khoảng trắng hai đầu và so sánh không phân biệt hoa thường. "hành lá" trùng "Hành lá". Đổi giá "cà chua" sẽ đổi đúng giá của Cà chua.
- Giá 999, 500001, 12.5, -2000, abc hoặc chuỗi rỗng bị từ chối. Giá 1000 và 500000 đều hợp lệ.
- Ba món đồng giá 20000 như Bầu, Mướp, Xà lách sẽ hiện theo thứ tự tên đó. So tên không phân biệt hoa thường bằng casefold().
- sort_by_price trả một list mới với từng cặp được chép riêng nên không làm thay đổi thứ tự nhập hàng. Xem k món rẻ nhất cũng không đổi bảng gốc.
- k phải là số nguyên từ 1 đến số mặt hàng hiện có; k = 0, k quá lớn, số thập phân hoặc chữ đều sai.
- Menu sai báo: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.
- Với 2000 mặt hàng, dùng Selection sort tự cài, không dùng hàm sắp xếp có sẵn. Bộ kiểm tra thử xếp trong giới hạn 3 giây.
- Các thao tác không hợp lệ không thêm món mới hoặc thay đổi giá.

## 2. Luồng chương trình

1. Gọi make_items() tạo bảng giá gốc.
2. In menu và đọc lựa chọn.
3. Chọn 1: tạo bảng giá đã xếp rồi in từng dòng.
4. Chọn 2: đọc tên và giá, kiểm tra tên không trống, chưa tồn tại, giá hợp lệ; thêm vào cuối list gốc.
5. Chọn 3: tìm tên mặt hàng, kiểm tra giá mới, cập nhật đúng vị trí và trả giá cũ, giá mới.
6. Chọn 4: kiểm tra k, xếp một bản chép, lấy k cặp đầu tiên rồi in ra.
7. Chọn 5: in len(items) và thoát.
8. Nếu lựa chọn sai hoặc hàm nghiệp vụ báo ValueError, main in thông báo và quay lại menu.

Việc nhập dữ liệu và in kết quả thực hiện trong main.py. Các hàm trong bang_gia.py chỉ xử lý tham số và trả về kết quả hoặc báo ValueError.

## 3. Selection sort trên bản chép: giải thuật, lưu đồ, chạy tay

### Giải thuật

- B1: Chép từng cặp từ items sang result.
- B2: Gán n = len(result), bắt đầu từ i = 0.
- B3: Nếu i >= n - 1 thì trả result.
- B4: Gán min_index = i. Duyệt j từ i + 1 đến n - 1 để tìm mặt hàng có giá nhỏ nhất; cùng giá thì chọn tên đứng trước theo thứ tự chuỗi đã chuyển về dạng không phân biệt hoa thường.
- B5: Đổi chỗ result[i] và result[min_index].
- B6: Tăng i lên 1, quay về B3.

Mỗi lượt đưa một mặt hàng nhỏ nhất còn lại về đúng vị trí. Bảng gốc không bị thay đổi.

### Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B["Chép từng cặp; n = len(result); i = 0"]
    B --> C{"i < n - 1?"}
    C -- Không --> H["Trả result"]
    H --> Z([Kết thúc])
    C -- Có --> D["min_index = i; j = i + 1"]
    D --> E{"j < n?"}
    E -- Có --> F{"Món j nhỏ hơn món min_index theo giá, tên?"}
    F -- Có --> G["min_index = j"]
    F -- Không --> I["j = j + 1"]
    G --> I
    I --> E
    E -- Không --> J["Đổi chỗ result[i] và result[min_index]"]
    J --> K["i = i + 1"]
    K --> C
```

### Chạy tay trên 5 mặt hàng mẫu

| Lượt | Món được chọn | List sau lượt |
|---|---|---|
| Ban đầu | — | [Cải ngọt 18000, Cà chua 25000, Hành lá 8000, Khoai tây 32000, Cà rốt 22000] |
| i = 0 | Hành lá 8000 (vị trí 2) | [Hành lá 8000, Cà chua 25000, Cải ngọt 18000, Khoai tây 32000, Cà rốt 22000] |
| i = 1 | Cải ngọt 18000 (vị trí 2) | [Hành lá 8000, Cải ngọt 18000, Cà chua 25000, Khoai tây 32000, Cà rốt 22000] |
| i = 2 | Cà rốt 22000 (vị trí 4) | [Hành lá 8000, Cải ngọt 18000, Cà rốt 22000, Khoai tây 32000, Cà chua 25000] |
| i = 3 | Cà chua 25000 (vị trí 4) | [Hành lá 8000, Cải ngọt 18000, Cà rốt 22000, Cà chua 25000, Khoai tây 32000] |

Vị trí trong bảng tính từ 0. Sau 4 lượt, list đã được xếp tăng dần.

## 4. Số phép so sánh

Với n mặt hàng, vòng trong chạy (n - 1), (n - 2), ..., 1 lần. Tổng số lần so sánh giữa hai mặt hàng là n(n - 1)/2.

- Với 5 món: 4 + 3 + 2 + 1 = 10 lần so.
- Với 2000 món: 2000 × 1999 / 2 = 1.999.000 lần.
- Thời gian O(n²), giống nhau ở trường hợp đã xếp, gần xếp và xếp ngược, vì vẫn phải duyệt hết đoạn chưa xếp để chọn món nhỏ nhất. Số phép so sánh mặt hàng không đổi, dù việc so trực tiếp giá/tên có thể khác nhau khi giá trùng.
- Bộ nhớ phụ O(n) cho bản chép; riêng quá trình Selection sort chỉ cần O(1) biến phụ.

## 5. Chép từng cặp

Nếu chỉ viết result = items[:] thì list ngoài được sao chép, nhưng từng cặp [tên, giá] vẫn là cùng một đối tượng trong hai list.

Ví dụ: sau khi lấy bảng xếp, gọi update_price(items, "Cà chua", "7000"), giá Cà chua trên bản xếp cũ cũng đổi thành 7000 nếu chỉ chép list ngoài. Bản xếp cũ không còn đúng trạng thái lúc được tạo.

Vì vậy dùng:

```python
result = [row[:] for row in items]
```

Khi sửa giá trong items hoặc sửa một cặp trong result, hai bảng không ảnh hưởng nhau. Tên và giá là chuỗi và số nguyên (không thay đổi trực tiếp được), nên chép mỗi cặp là đủ.
