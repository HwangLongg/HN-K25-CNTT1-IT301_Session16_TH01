"""Bảng giá rau củ trong ngày của Bách Hóa Xanh: xem tăng dần theo giá, thêm, đổi giá, món rẻ nhất."""


def make_items():
    """Có sẵn. Dữ liệu mẫu: list các cặp [tên mặt hàng, giá (đồng/kg)] theo thứ tự nhập."""
    return [["Cải ngọt", 18000], ["Cà chua", 25000], ["Hành lá", 8000], ["Khoai tây", 32000], ["Cà rốt", 22000]]


def check_price(text):
    """Giá là số nguyên từ 1000 đến 500000; sai thì ValueError."""
    try:
        price = int(text)
    except ValueError:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 500000")
    if not text.strip().lstrip("+").isdecimal() or not 1000 <= price <= 500000:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 500000")
    return price


def find_index(items, name):
    """Vị trí mặt hàng có tên name (không phân biệt hoa thường, bỏ khoảng trắng hai đầu); không có thì -1."""
    name = name.strip().casefold()
    for i in range(len(items)):
        if items[i][0].strip().casefold() == name:
            return i
    return -1


def add_item(items, name, price_text):
    """Thêm mặt hàng mới vào cuối; trả tên đã bỏ khoảng trắng."""
    name = name.strip()
    if not name:
        raise ValueError("Tên mặt hàng không được để trống")
    if find_index(items, name) != -1:
        raise ValueError(f"Mặt hàng đã có: {name}")
    price = check_price(price_text)
    items.append([name, price])
    return name


def update_price(items, name, price_text):
    """Đổi giá mặt hàng đã có; trả (tên, giá cũ, giá mới)."""
    name = name.strip()
    if not name:
        raise ValueError("Tên mặt hàng không được để trống")
    index = find_index(items, name)
    if index == -1:
        raise ValueError(f"Không có mặt hàng {name}")
    price = check_price(price_text)
    old_price = items[index][1]
    items[index][1] = price
    return items[index][0], old_price, price


def sort_by_price(items):
    """List MỚI các cặp xếp giá tăng dần, cùng giá thì theo tên; Selection sort, không sửa items."""
    # Chép từng cặp để bảng kết quả độc lập với bảng gốc.
    result = [row[:] for row in items]
    n = len(result)
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            # Ưu tiên giá, nếu bằng giá thì so tên không phân biệt hoa thường.
            if (result[j][1], result[j][0].casefold()) < (result[min_index][1], result[min_index][0].casefold()):
                min_index = j
        result[i], result[min_index] = result[min_index], result[i]
    return result


def cheapest(items, k_text):
    """k mặt hàng rẻ nhất (k từ 1 đến số mặt hàng), theo thứ tự tăng dần."""
    message = f"Số mặt hàng phải từ 1 đến {len(items)}"
    try:
        k = int(k_text)
    except ValueError:
        raise ValueError(message)
    if not k_text.strip().lstrip("+").isdecimal() or not 1 <= k <= len(items):
        raise ValueError(message)
    return sort_by_price(items)[:k]
