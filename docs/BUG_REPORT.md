# BÁO CÁO LỖI – SPRINT 3

**Dự án:** Toolshop Automation Testing  
**Phạm vi:** So sánh kết quả kiểm thử trên PROD và BUGGY  
**Môi trường:** Windows 11, Python 3.14, Pytest, Playwright, Chromium (đối với UI test)

- PROD giao diện: https://practicesoftwaretesting.com
- BUGGY giao diện: https://with-bugs.practicesoftwaretesting.com
- PROD API: https://api.practicesoftwaretesting.com
- BUGGY API: https://api-with-bugs.practicesoftwaretesting.com

## Tóm tắt kết quả

| Mã | Vấn đề được kiểm tra | PROD | BUGGY | Đánh giá |
|---|---|---|---|---|
| BUG-001 | Tổng tiền từng dòng giỏ hàng bằng 0 | 1 passed | 1 failed | Đã xác minh sai lệch nghiệp vụ |
| BUG-002 | API tìm kiếm trả về tên không chứa từ khóa | 1 passed | 1 failed | Đã xác minh theo tiêu chí khớp tên; cần đối chiếu đặc tả tìm kiếm |
| BUG-003 | Nội dung thông báo khi không có kết quả tìm kiếm khác test | Chưa ghi nhận | 1 failed | Chưa xác nhận là lỗi nghiệp vụ; không tính vào tổng |
| BUG-004 | Request lọc giá thiếu giá tối đa | 1 passed | 1 failed | Đã xác minh qua Network trace |
| BUG-005 | Đăng nhập trống không có lỗi bắt buộc cho Email | 1 passed | 1 failed | Đã xác minh sai khác về validation |
| BUG-006 | Form liên hệ báo thiếu Subject | 1 passed | 1 failed | Đã xác minh sai khác; cần đối chiếu ảnh/trace việc chọn Subject |

**Tổng kết:** Có **5 trường hợp** đã đối chiếu cùng test trên PROD (*passed*) và BUGGY (*failed*): BUG-001, BUG-002, BUG-004, BUG-005 và BUG-006. BUG-003 được ghi nhận để theo dõi nhưng **chưa tính là lỗi thật** vì ứng dụng BUGGY vẫn có thông báo không tìm thấy sản phẩm. Việc chấm điểm lỗi nghiệp vụ phụ thuộc vào đặc tả và bằng chứng thực tế, không chỉ kết quả FAILED.

---

## BUG-001: Tổng tiền từng dòng sản phẩm trong giỏ hàng hiển thị sai

**Chức năng:** Giỏ hàng (Shopping Cart)  
**Trạng thái:** Đã xác minh bằng so sánh PROD/BUGGY  
**Test:** `tests/ui/test_shop.py::test_cart_line_price_equals_unit_price_times_quantity`

### 1. Mô tả lỗi

Sau khi thêm 2 sản phẩm *Combination Pliers* vào giỏ hàng, phiên bản BUGGY hiển thị **tổng tiền của dòng sản phẩm là $0.00** dù đơn giá và số lượng yêu cầu tổng tiền phải là $28.30. Phạm vi lỗi được ghi nhận ở **tổng tiền từng dòng**, không tự suy ra tổng tiền cả giỏ cũng sai.

### 2. Các bước tái hiện

1. Truy cập https://with-bugs.practicesoftwaretesting.com.
2. Tìm kiếm và mở sản phẩm **Combination Pliers**.
3. Chọn số lượng **2**, thêm vào giỏ hàng.
4. Mở giỏ hàng và quan sát tổng tiền của dòng sản phẩm.
5. Chạy cùng test trên PROD để đối chiếu.

### 3. Kết quả mong đợi (Expected Result)

Tổng tiền từng dòng = đơn giá × số lượng = **$14.15 × 2 = $28.30**.

### 4. Kết quả thực tế (Actual Result)

- **PROD:** `1 passed`.
- **BUGGY:** `1 failed`; tổng tiền từng dòng đọc được là **$0.00**.

```text
AssertionError:
assert [0.0] == [28.3 ± 2.8e-05]
```

### 5. Test phát hiện

`tests/ui/test_shop.py::test_cart_line_price_equals_unit_price_times_quantity`

Test lấy đơn giá ở trang chi tiết, thêm 2 sản phẩm và so sánh tổng tiền của dòng với đơn giá nhân số lượng.

### 6. Bằng chứng

![BUG-001 – Tổng tiền từng dòng trong giỏ hàng sai](screenshots/BUG-001.png)

**Ảnh:** `docs/screenshots/BUG-001.png` (ảnh chụp từ lần test BUGGY thất bại).

### 7. Kết luận

Cùng một test chạy xanh trên PROD và đỏ trên BUGGY do tổng tiền dòng sản phẩm không chính xác, ảnh hưởng đến thông tin giá hiển thị cho người mua.

---

## BUG-002: API tìm kiếm trả về tên sản phẩm không khớp từ khóa

**Chức năng:** Tìm kiếm sản phẩm (Product Search API)  
**Trạng thái:** Đã xác minh theo điều kiện kiểm tra tên; cần đối chiếu đặc tả nếu tìm kiếm hỗ trợ nhiều trường  
**Test:** `tests/api/test_products_api.py::test_products_search_keyword_returns_only_matching_names[wrench]`

### 1. Mô tả lỗi

Khi tìm kiếm với từ khóa `wrench`, API trên BUGGY trả về cả những sản phẩm có tên không chứa `wrench`, trái với tiêu chí tìm kiếm theo tên đang được kiểm tra.

### 2. Các bước tái hiện

1. Gửi yêu cầu `GET /products/search?q=wrench` đến `https://api-with-bugs.practicesoftwaretesting.com` bằng fixture API của Playwright.
2. Kiểm tra HTTP status và danh sách sản phẩm trong trường `data`.
3. Trích xuất trường `name` của từng sản phẩm.
4. So sánh từng tên với `wrench`, không phân biệt chữ hoa/thường.
5. Chạy lại cùng test trên API PROD.

### 3. Kết quả mong đợi (Expected Result)

Theo tiêu chí của test, API trả HTTP **200** và mọi tên sản phẩm được trả về đều chứa `wrench`.

### 4. Kết quả thực tế (Actual Result)

Các tên trong phản hồi BUGGY đã ghi nhận:

| Sản phẩm | Có chứa `wrench`? |
|---|---|
| Adjustable Wrench | Có |
| Angled Spanner | Không |
| Phillips Screwdriver | Không |
| Circular Saw | Không |

- **PROD:** `1 passed`.
- **BUGGY:** `1 failed` ở assertion đối chiếu tên sản phẩm.

### 5. Test phát hiện

`tests/api/test_products_api.py::test_products_search_keyword_returns_only_matching_names[wrench]`

### 6. Bằng chứng

![BUG-002 – API tìm kiếm trả về các tên không khớp](screenshots/BUG-002.png)

**Ảnh:** `docs/screenshots/BUG-002.png` (output/assertion của bài test BUGGY).

### 7. Kết luận

Đã xác minh sai khác giữa PROD và BUGGY theo tiêu chí **tên sản phẩm phải chứa từ khóa**. Nếu đặc tả cho phép tìm kiếm cả mô tả hoặc từ đồng nghĩa, cần đối chiếu thêm trước khi kết luận là lỗi nghiệp vụ.

---

## BUG-003: Thông báo khi tìm kiếm rỗng khác nội dung mà test mong đợi

**Chức năng:** Tìm kiếm và danh sách sản phẩm  
**Trạng thái:** **Chưa xác nhận là lỗi nghiệp vụ – không tính vào 5 lỗi đã đối chiếu**  
**Test:** `tests/ui/test_shop.py::test_search_unknown_keyword_shows_no_results_message`

### 1. Mô tả hiện tượng

Test yêu cầu hiển thị chính xác câu `There are no products found.` khi từ khóa tìm kiếm không có kết quả. BUGGY không hiển thị đúng chuỗi đó nhưng vẫn thông báo số lượng sản phẩm bằng 0.

### 2. Các bước tái hiện

1. Truy cập https://with-bugs.practicesoftwaretesting.com.
2. Tìm `zzz-no-such-tool`.
3. Quan sát thông báo và kết quả tìm kiếm.
4. Đối chiếu nội dung hiển thị với assertion của test.

### 3. Kết quả mong đợi (Expected Result)

Theo điều kiện của test: không có sản phẩm và xuất hiện `There are no products found.`.

### 4. Kết quả thực tế (Actual Result)

Giao diện BUGGY cho thấy:

```text
Searched for: zzz-no-such-tool
0 products found for 'zzz-no-such-tool'
```

- **PROD:** chưa có kết quả xác minh được cung cấp cho mục này.
- **BUGGY:** `1 failed`, với lỗi assertion về chuỗi thông báo mong đợi.

```text
AssertionError: Locator expected to have text
'There are no products found.'
```

### 5. Test phát hiện

`tests/ui/test_shop.py::test_search_unknown_keyword_shows_no_results_message`

### 6. Bằng chứng

![BUG-003 – Giao diện báo không có kết quả tìm kiếm](screenshots/BUG-003.png)

**Ảnh:** `docs/screenshots/BUG-003.png`.

### 7. Kết luận

Hiện chỉ xác nhận được **sự khác biệt về chuỗi thông báo hoặc locator**. Vì BUGGY vẫn thông báo không có sản phẩm, đây chưa phải bằng chứng chắc chắn của lỗi nghiệp vụ. Cần đối chiếu đặc tả và chạy PROD trước khi tính lỗi này.

---

## BUG-004: Thanh lọc giá gửi request thiếu mức giá tối đa

**Chức năng:** Lọc theo giá (Price Filter)  
**Trạng thái:** Đã xác minh bằng Network Trace Viewer  
**Test:** `tests/ui/test_shop.py::test_price_slider_lower_max_reloads_cheaper_products`

### 1. Mô tả lỗi

Khi giảm giới hạn giá trên bằng thanh trượt, request lấy danh sách sản phẩm từ BUGGY không chứa mức giá tối đa đã chọn, làm tham số lọc giá không đầy đủ.

### 2. Các bước tái hiện

1. Truy cập https://with-bugs.practicesoftwaretesting.com.
2. Chờ danh sách sản phẩm hiển thị.
3. Đặt focus vào nút bên phải của thanh trượt giá và nhấn **ArrowLeft** 3 lần.
4. Mở trace của lần chạy test, vào tab **Network**.
5. Tìm request `/products` ngay sau thao tác thay đổi giá và kiểm tra tham số `between`.

### 3. Kết quả mong đợi (Expected Result)

Giới hạn tối đa sau thao tác là **97**. Request lọc giá phải truyền đủ khoảng giá **1–97**, ví dụ:

```text
/products?between=price,1,97&page=0
```

### 4. Kết quả thực tế (Actual Result)

Network trace BUGGY ghi nhận:

```text
https://api-with-bugs.practicesoftwaretesting.com/products?between=price,1&page=0
```

Request thiếu giá trị tối đa `97`.

- **PROD:** `1 passed`.
- **BUGGY:** `1 failed`.

```text
TimeoutError: Timeout 30000ms exceeded
while waiting for event "response"
```

Timeout là biểu hiện của test khi không nhận được response khớp điều kiện đang chờ; lỗi request thiếu giá trị tối đa được đối chiếu độc lập trong Network trace.

### 5. Test phát hiện

`tests/ui/test_shop.py::test_price_slider_lower_max_reloads_cheaper_products`

### 6. Bằng chứng

![BUG-004 – Network request thiếu mức giá tối đa](screenshots/BUG-004.png)

**Ảnh:** `docs/screenshots/BUG-004.png` (ảnh chụp tab Network thể hiện request thực tế).

### 7. Kết luận

Cùng một test chạy xanh trên PROD, đỏ trên BUGGY; Network trace của BUGGY cho thấy request gửi thiếu giới hạn giá tối đa. Đây là sai khác trong chức năng gửi điều kiện lọc theo giá.

---

## BUG-005: Form đăng nhập không hiển thị thông báo Email bắt buộc

**Chức năng:** Đăng nhập (Login)  
**Trạng thái:** Đã đối chiếu PROD/BUGGY  
**Test:** `tests/ui/test_shop.py::test_login_empty_form_shows_required_errors`

### 1. Mô tả lỗi

Khi người dùng để trống **Email** và **Password** rồi nhấn **Login**, BUGGY không hiển thị lỗi bắt buộc cho Email mà hiển thị thông báo chung `Invalid email or password`.

### 2. Các bước tái hiện

1. Truy cập https://with-bugs.practicesoftwaretesting.com.
2. Mở trang **Login**.
3. Để trống Email và Password.
4. Nhấn **Login** và quan sát thông báo lỗi.

### 3. Kết quả mong đợi (Expected Result)

Theo test trên PROD, khi gửi form rỗng, hiển thị thông báo kiểm tra dữ liệu:

- `Email is required`
- `Password is required`

### 4. Kết quả thực tế (Actual Result)

BUGGY hiển thị thông báo chung `Invalid email or password`, không tìm thấy `email-error` với nội dung `Email is required`.

- **PROD:** `1 passed` (sau khi chạy lại, lần trước đó từng timeout khi tải trang).
- **BUGGY:** `1 failed`.

```text
AssertionError: Locator expected to contain text 'Email is required'
Actual value: None
Error: element(s) not found
```

Test dừng ở assertion cho Email, nên chưa có kết quả kiểm tra riêng thông báo Password trên BUGGY.

### 5. Test phát hiện

`tests/ui/test_shop.py::test_login_empty_form_shows_required_errors`

### 6. Bằng chứng

![BUG-005 – Form đăng nhập không hiển thị thông báo Email bắt buộc](screenshots/BUG-005.png)

**Ảnh:** `docs/screenshots/BUG-005.png`.

### 7. Kết luận

Cùng một test chạy xanh trên PROD và đỏ trên BUGGY; BUGGY thiếu phản hồi kiểm tra Email bắt buộc mà người dùng cần để sửa dữ liệu đầu vào.

---

## BUG-006: Form liên hệ báo thiếu Subject dù đã chọn

**Chức năng:** Biểu mẫu liên hệ (Contact Form)  
**Trạng thái:** Đã đối chiếu PROD/BUGGY; cần ảnh/trace thể hiện Subject đã được chọn  
**Test:** `tests/ui/test_shop.py::test_contact_empty_attachment_is_sent`

### 1. Mô tả lỗi

Theo thao tác trong test, người dùng đã điền form liên hệ, chọn Subject là `Customer service`, đính kèm tệp `empty.txt` dung lượng 0 byte và gửi. BUGGY trả về `Subject is required` thay vì thông báo gửi thành công.

### 2. Các bước tái hiện

1. Truy cập https://with-bugs.practicesoftwaretesting.com và mở trang **Contact**.
2. Điền các trường bắt buộc theo test.
3. Chọn Subject `Customer service`.
4. Đính kèm `empty.txt` (0 byte).
5. Nhấn **Submit**, kiểm tra thông báo sau khi gửi.

### 3. Kết quả mong đợi (Expected Result)

Biểu mẫu hợp lệ được xử lý và hiển thị:

```text
Thanks for your message!
```

### 4. Kết quả thực tế (Actual Result)

BUGGY hiển thị:

```text
Subject is required
```

- **PROD:** `1 passed`.
- **BUGGY:** `1 failed`.

```text
AssertionError:
Locator expected to contain text 'Thanks for your message!'
Actual value: Subject is required
```

### 5. Test phát hiện

`tests/ui/test_shop.py::test_contact_empty_attachment_is_sent`

### 6. Bằng chứng

![BUG-006 – Form liên hệ báo thiếu Subject](screenshots/BUG-006.png)

**Ảnh:** `docs/screenshots/BUG-006.png`. Để khẳng định nguyên nhân, kiểm tra thêm ảnh hoặc trace cho thấy Subject hiển thị `Customer service` trước khi nhấn Submit.

### 7. Kết luận

Đã ghi nhận cùng test chạy thành công trên PROD và thất bại trên BUGGY. Nếu bằng chứng xác nhận Subject đã được chọn đúng, phản hồi `Subject is required` là lỗi validation của biểu mẫu.

---

## Kiểm tra bằng chứng trước khi nộp

Các file ảnh được dùng theo đường dẫn tương đối của Markdown:

- `docs/screenshots/BUG-001.png`
- `docs/screenshots/BUG-002.png`
- `docs/screenshots/BUG-003.png`
- `docs/screenshots/BUG-004.png`
- `docs/screenshots/BUG-005.png`
- `docs/screenshots/BUG-006.png`

**Chú ý:** Chỉ xác nhận được tên và đường dẫn theo thông tin cung cấp; cần mở `BUG_REPORT.md` ở Markdown Preview để kiểm tra ảnh thực tế hiển thị đúng lỗi và không trùng ảnh. Không commit `.env`, token, `test-results/` hoặc `report.html`.
