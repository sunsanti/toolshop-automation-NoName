BÁO CÁO LỖI – SPRINT 3
Dự án: Toolshop Automation Testing
Phạm vi: Đối chiếu phiên bản PROD và BUGGY
Công cụ: Python 3.14, Pytest, Playwright; giao diện kiểm thử bằng Chromium trên Windows 11
PROD (giao diện): https://practicesoftwaretesting.com
BUGGY (giao diện): https://with-bugs.practicesoftwaretesting.com
PROD API: https://api.practicesoftwaretesting.com
BUGGY API: https://api-with-bugs.practicesoftwaretesting.com
Tóm tắt kết quả xác minh
Mã	Nội dung	PROD	BUGGY	Kết luận
BUG-001	Tổng tiền từng dòng trong giỏ hàng sai	1 passed	1 failed	Đã xác minh
BUG-002	API tìm kiếm trả về tên sản phẩm không khớp từ khóa	1 passed	1 failed	Đã xác minh theo điều kiện kiểm tra tên
BUG-003	Thông báo khi tìm kiếm không có kết quả khác kỳ vọng của test	Chưa ghi nhận kết quả	1 failed	Chưa xác nhận là lỗi nghiệp vụ
BUG-004	Request lọc giá thiếu giá tối đa	1 passed	1 failed	Đã xác minh bằng Trace Viewer


Lưu ý về cách tính lỗi: BUG-003 được giữ lại trong báo cáo để ghi nhận kết quả test, nhưng chưa được tính là lỗi thật vì phiên bản BUGGY vẫn hiển thị thông báo có 0 sản phẩm. Báo cáo hiện có 3 lỗi đã xác minh (BUG-001, BUG-002, BUG-004). Cần bổ sung các lỗi hợp lệ khác để đạt mục tiêu ít nhất 5 lỗi.

BUG-001: Tổng tiền từng dòng sản phẩm trong giỏ hàng hiển thị sai
Chức năng: Giỏ hàng (Shopping Cart)
Trạng thái: Đã xác minh
Test: tests/ui/test_shop.py::test_cart_line_price_equals_unit_price_times_quantity
1. Mô tả lỗi
Khi thêm 2 sản phẩm Combination Pliers vào giỏ hàng, phiên bản BUGGY hiển thị tổng tiền của dòng sản phẩm là $0.00, không khớp với đơn giá và số lượng. Đây là lỗi ở giá trị tổng tiền từng dòng; báo cáo phân loại của nhóm ghi nhận tổng tiền toàn giỏ vẫn đúng.
2. Các bước tái hiện
1. Truy cập phiên bản BUGGY: https://with-bugs.practicesoftwaretesting.com.
2. Tìm kiếm và mở sản phẩm Combination Pliers.
3. Chọn số lượng 2 và thêm vào giỏ hàng.
4. Mở giỏ hàng và xác nhận có một dòng sản phẩm với số lượng 2.
5. Quan sát tổng tiền của dòng sản phẩm.
6. Chạy lại cùng test trên PROD để đối chiếu.
3. Kết quả mong đợi (Expected Result)
Tổng tiền từng dòng được tính bằng đơn giá × số lượng.
- Đơn giá ghi nhận: $14.15.
- Số lượng: 2.
- Tổng tiền mong đợi: $28.30.
4. Kết quả thực tế (Actual Result)
- PROD: 1 passed.
- BUGGY: 1 failed.
- Trên BUGGY, tổng tiền từng dòng đọc được là $0.00, thay vì $28.30.
Thông báo lỗi thực tế:
AssertionError:
assert [0.0] == [28.3 ± 2.8e-05]
5. Test phát hiện
File: tests/ui/test_shop.py
Test: test_cart_line_price_equals_unit_price_times_quantity

Test lấy đơn giá từ trang chi tiết, thêm 2 sản phẩm vào giỏ và so sánh tổng tiền dòng với đơn giá nhân số lượng.
6. Bằng chứng

Ảnh được lưu từ lần chạy Playwright trên BUGGY tại docs/screenshots/BUG-001.png.
7. Kết luận
Cùng một test chạy xanh trên PROD và đỏ trên BUGGY vì tổng tiền dòng sản phẩm sai. Lỗi ảnh hưởng đến tính chính xác của thông tin hiển thị trong giỏ hàng.
BUG-002: API tìm kiếm trả về sản phẩm không khớp từ khóa theo tên
Chức năng: Tìm kiếm sản phẩm (Product Search API)
Trạng thái: Đã xác minh theo tiêu chí kiểm tra tên sản phẩm
Test: tests/api/test_products_api.py::test_products_search_keyword_returns_only_matching_names[wrench]
1. Mô tả lỗi
Khi tìm kiếm với từ khóa wrench, API BUGGY trả về cả các sản phẩm có tên không chứa từ khóa. Điều này không đáp ứng điều kiện lọc theo tên mà test đang kiểm tra.
2. Các bước tái hiện
1. Gửi yêu cầu GET đến API BUGGY: https://api-with-bugs.practicesoftwaretesting.com/products/search?q=wrench.
2. Kiểm tra mã phản hồi HTTP và trường data trong JSON trả về.
3. Trích xuất trường name của từng sản phẩm trong data.
4. So sánh từng tên với từ khóa wrench, không phân biệt hoa/thường.
5. Chạy cùng test trên API PROD để đối chiếu.
3. Kết quả mong đợi (Expected Result)
API trả về HTTP 200 và mọi tên sản phẩm trong danh sách đều chứa từ khóa wrench theo tiêu chí test.
4. Kết quả thực tế (Actual Result)
API BUGGY trả về các tên:
- Adjustable Wrench — khớp từ khóa.
- Angled Spanner — không chứa wrench.
- Phillips Screwdriver — không chứa wrench.
- Circular Saw — không chứa wrench.
Kết quả test:
- PROD: 1 passed.
- BUGGY: 1 failed, assertion kiểm tra tên sản phẩm thất bại.
5. Test phát hiện
File: tests/api/test_products_api.py
Test: test_products_search_keyword_returns_only_matching_names[wrench]

Test dùng fixture API của Playwright, gọi /products/search, kiểm tra trạng thái 200 và xác nhận mọi tên trong danh sách chứa từ khóa yêu cầu.
6. Bằng chứng

Ảnh chụp phần output/assertion của lần chạy test trên BUGGY tại docs/screenshots/BUG-002.png.
7. Kết luận
Test chạy xanh trên PROD nhưng đỏ trên BUGGY do kết quả tìm kiếm có tên không chứa wrench. Đây là sai khác đã xác minh theo quy tắc tìm kiếm theo tên của bộ test; nếu đặc tả sản phẩm cho phép tìm qua mô tả hoặc từ đồng nghĩa, cần đối chiếu thêm đặc tả trước khi chấm đây là lỗi nghiệp vụ.
BUG-003: Thông báo tìm kiếm rỗng khác nội dung mà test mong đợi
Chức năng: Tìm kiếm và hiển thị danh sách sản phẩm
Trạng thái: Chưa xác nhận là lỗi nghiệp vụ
Test: tests/ui/test_shop.py::test_search_unknown_keyword_shows_no_results_message
1. Mô tả hiện tượng
Khi tìm kiếm từ khóa không tồn tại zzz-no-such-tool, test mong đợi xuất hiện chính xác câu There are no products found.. Trên BUGGY, câu này không xuất hiện, nhưng giao diện vẫn hiển thị thông tin có 0 sản phẩm, nên chỉ riêng việc assertion không khớp chưa đủ chứng minh ứng dụng xử lý sai.
2. Các bước tái hiện
1. Truy cập phiên bản BUGGY: https://with-bugs.practicesoftwaretesting.com.
2. Nhập zzz-no-such-tool vào ô tìm kiếm.
3. Nhấn tìm kiếm và quan sát phần danh sách sản phẩm.
4. So sánh nội dung thông báo thực tế với chuỗi mà test mong đợi.
3. Kết quả mong đợi (Expected Result)
Theo assertion hiện tại của test, danh sách không có sản phẩm và giao diện xuất hiện câu: There are no products found.
4. Kết quả thực tế (Actual Result)
Ảnh chụp BUGGY cho thấy:
Searched for: zzz-no-such-tool
0 products found for 'zzz-no-such-tool'
Test trên BUGGY thất bại với thông báo:
AssertionError: Locator expected to have text 'There are no products found.'
- PROD: Chưa có kết quả chạy được cung cấp để ghi nhận trong báo cáo này.
- BUGGY: 1 failed do assertion về thông báo.
5. Test phát hiện
File: tests/ui/test_shop.py
Test: test_search_unknown_keyword_shows_no_results_message

Test kiểm tra thông báo chính xác và kỳ vọng không có thẻ sản phẩm nào trong kết quả tìm kiếm.
6. Bằng chứng

Cần xác nhận ảnh đã lưu ở docs/screenshots/BUG-003.png trước khi commit báo cáo.
7. Kết luận
Đã tái hiện được sự khác biệt về thông báo/locator, nhưng BUGGY vẫn hiển thị thông báo rằng không tìm thấy sản phẩm. Chưa đủ bằng chứng kết luận là lỗi nghiệp vụ; cần đối chiếu đặc tả thông báo và kết quả PROD. Không đưa BUG-003 vào số lượng lỗi thật đã xác minh ở thời điểm này.
BUG-004: Thanh lọc giá gửi request thiếu mức giá tối đa
Chức năng: Lọc sản phẩm theo giá (Price Filter)
Trạng thái: Đã xác minh
Test: tests/ui/test_shop.py::test_price_slider_lower_max_reloads_cheaper_products
1. Mô tả lỗi
Khi điều chỉnh nút bên phải của thanh lọc giá sang trái 3 bước, phiên bản BUGGY gửi request lấy sản phẩm với tham số khoảng giá không đầy đủ: chỉ có giá tối thiểu mà thiếu giá tối đa. Vì vậy, request không thể hiện đúng khoảng giá mà người dùng vừa chọn.
2. Các bước tái hiện
1. Truy cập https://with-bugs.practicesoftwaretesting.com.
2. Chờ danh sách sản phẩm tải xong.
3. Tìm thanh lọc giá và đặt focus vào nút trượt bên phải (giá tối đa).
4. Nhấn phím ArrowLeft 3 lần để giảm giá tối đa về 97.
5. Mở trace của lần chạy test bằng Playwright Trace Viewer.
6. Trong tab Network, tìm request /products được gửi sau khi thay đổi giá.
7. Đối chiếu tham số lọc giá thực tế với mức giá tối đa đã chọn.
3. Kết quả mong đợi (Expected Result)
Request lọc giá phải chứa khoảng giá đầy đủ từ 1 đến 97, tương đương:
/products?between=price,1,97&page=0
Trên PROD, ứng dụng có thể gửi thông tin lọc trong phần dữ liệu của request thay vì chỉ trong URL; test kiểm tra điều kiện này trong cả URL và request body.
4. Kết quả thực tế (Actual Result)
Trong Trace Viewer trên BUGGY, request thực tế được ghi nhận:
https://api-with-bugs.practicesoftwaretesting.com/products?between=price,1&page=0
Tham số between thiếu mức giá tối đa 97.

Kết quả chạy test:
- PROD: 1 passed.
- BUGGY: 1 failed.
- BUGGY error: TimeoutError: Timeout 30000ms exceeded while waiting for event "response".
Nguyên nhân test timeout là không quan sát được response có request chứa khoảng giá đầy đủ như điều kiện mà test đang chờ. Việc request thiếu giá tối đa đã được xác nhận trực tiếp qua Network trace.
5. Test phát hiện
File: tests/ui/test_shop.py
Test: test_price_slider_lower_max_reloads_cheaper_products

Test gọi phương thức HomePage.lower_max_price(3), chờ request phản hồi có tham số khoảng giá mới, sau đó kiểm tra giới hạn giá và giá sản phẩm hiển thị.
6. Bằng chứng

Cần lưu ảnh tab Network trong Trace Viewer vào docs/screenshots/BUG-004.png để đường dẫn hình trên hoạt động. Bằng chứng cần nhìn rõ request /products?between=price,1&page=0.
7. Kết luận
Test chạy xanh trên PROD và đỏ trên BUGGY; Trace Viewer còn cho thấy request lọc giá trên BUGGY thiếu giá tối đa. Đây là lỗi đã xác minh ảnh hưởng đến việc gửi điều kiện lọc giá của người dùng.
Danh sách bằng chứng cần có trước khi nộp
- docs/screenshots/BUG-001.png — ảnh tổng tiền giỏ hàng sai.
- docs/screenshots/BUG-002.png — ảnh kết quả test API tìm kiếm sai.
- docs/screenshots/BUG-003.png — ảnh giao diện trả về 0 sản phẩm (cần xác nhận file tồn tại).
- docs/screenshots/BUG-004.png — ảnh Network Trace Viewer có URL request thiếu giá tối đa (cần lưu nếu chưa có).
Lưu ý: Không commit thư mục test-results/, token hoặc .env. Khi có ảnh và tài liệu đầy đủ, thêm các file docs/ vào Git theo cấu hình .gitignore của nhóm.
## BUG-005: Form đăng nhập không hiển thị thông báo Email bắt buộc

**Chức năng:** Đăng nhập (Login)

### 1. Mô tả lỗi

Khi người dùng để trống cả Email và Password rồi nhấn Login, phiên bản BUGGY không hiển thị thông báo kiểm tra dữ liệu bắt buộc tại trường Email. Thay vào đó, hệ thống hiển thị thông báo chung `Invalid email or password`.

### 2. Các bước tái hiện

1. Truy cập https://with-bugs.practicesoftwaretesting.com
2. Mở trang đăng nhập.
3. Để trống cả hai trường Email và Password.
4. Nhấn nút Login.
5. Quan sát các thông báo kiểm tra dữ liệu.

### 3. Kết quả mong đợi (Expected Result)

Hệ thống phải hiển thị thông báo yêu cầu nhập dữ liệu:

- `Email is required`
- `Password is required`

Người dùng cần được hướng dẫn nhập đầy đủ thông tin trước khi đăng nhập.

### 4. Kết quả thực tế (Actual Result)

Trên phiên bản BUGGY, hệ thống hiển thị:

`Invalid email or password`

Không tìm thấy phần tử `email-error` chứa thông báo `Email is required`.

Kết quả kiểm thử:

- **PROD:** 1 passed.
- **BUGGY:** 1 failed.

Thông báo lỗi:

```text
AssertionError:
Locator expected to contain text 'Email is required'
Actual value: None
Error: element(s) not found
```

Test dừng ở bước kiểm tra Email nên chưa xác minh riêng được thông báo lỗi của Password.

### 5. Test phát hiện lỗi

**File:** `tests/ui/test_shop.py`

**Test:** `test_login_empty_form_shows_required_errors`

### 6. Bằng chứng

![BUG-005 - Form đăng nhập không hiển thị lỗi bắt buộc](screenshots/BUG-005.png)

### 7. Kết luận

Cùng một test chạy thành công trên PROD nhưng thất bại trên BUGGY. Form đăng nhập không hiển thị thông báo bắt buộc cho trường Email như mong đợi, làm giảm khả năng hướng dẫn người dùng sửa dữ liệu đầu vào.
## BUG-006: Form liên hệ báo thiếu Subject dù người dùng đã chọn

**Chức năng:** Biểu mẫu liên hệ (Contact Form)

### 1. Mô tả lỗi

Khi người dùng điền thông tin liên hệ, chọn Subject là `Customer service` và gửi biểu mẫu kèm tệp rỗng `empty.txt`, phiên bản BUGGY hiển thị thông báo `Subject is required` thay vì gửi thành công.

### 2. Các bước tái hiện

1. Truy cập https://with-bugs.practicesoftwaretesting.com.
2. Mở trang Contact.
3. Điền các thông tin bắt buộc của biểu mẫu.
4. Chọn Subject là `Customer service`.
5. Đính kèm tệp `empty.txt` có dung lượng 0 byte.
6. Nhấn Submit.
7. Kiểm tra thông báo của hệ thống.

### 3. Kết quả mong đợi (Expected Result)

Biểu mẫu được xử lý thành công và hiển thị:

`Thanks for your message!`

### 4. Kết quả thực tế (Actual Result)

Phiên bản BUGGY hiển thị:

`Subject is required`

Trong khi test đã thực hiện thao tác chọn Subject trước khi gửi biểu mẫu.

**Kết quả kiểm thử:**
- PROD: **1 passed**.
- BUGGY: **1 failed**.

Thông báo lỗi:

```text
AssertionError:
Locator expected to contain text
'Thanks for your message!'
Actual value: Subject is required
```

### 5. Test phát hiện lỗi

**File:** `tests/ui/test_shop.py`

**Test:** `test_contact_empty_attachment_is_sent`

### 6. Bằng chứng

![BUG-006 - Form liên hệ báo thiếu Subject](screenshots/BUG-006.png)

### 7. Kết luận

Cùng một test chạy thành công trên PROD nhưng thất bại trên BUGGY do biểu mẫu trả về thông báo thiếu Subject.

Nếu ảnh hoặc trace xác nhận Subject đã được chọn thành công, đây là lỗi xử lý dữ liệu đầu vào hoặc kiểm tra biểu mẫu cần được khắc phục.