# BÁO CÁO LỖI - Toolshop BUGGY (Sprint 3)

Một lỗi được tính khi: xanh trên PROD, đỏ trên BUGGY, có bằng chứng (ảnh hoặc trace), nêu được kết quả mong đợi và kết quả thực tế. Nhiều test đỏ do cùng một lỗi chỉ tính một lỗi. Cách phân loại toàn bộ test đỏ: [BUGGY_TRIAGE.md](BUGGY_TRIAGE.md).

- **CI:** https://github.com/sunsanti/toolshop-automation-NoName/actions/runs/46703567891 (job `buggy`: 14 failed, 17 passed, 1 error; job `test` PROD xanh trên Chromium, Firefox, WebKit; artifact `report-buggy`)
- **Chạy lại ở máy:** 02/12/2026, Chromium, cùng một bộ test, không sửa test giữa hai lần chạy:
  - PROD (https://practicesoftwaretesting.com): **32 passed**
  - BUGGY (https://with-bugs.practicesoftwaretesting.com, `ROUTE_PREFIX=/#`): **13 failed, 18 passed, 1 error** (sau khi siết assertion thông báo thêm giỏ hàng, xem BUG-007)

| Mã | Chức năng | Tiêu đề | Mức độ | Test phát hiện |
|---|---|---|---|---|
| BUG-001 | Giỏ hàng | Cột Total của từng dòng luôn hiện `$00.00` | Cao | `tests/ui/test_shop.py::test_cart_line_price_equals_unit_price_times_quantity` |
| BUG-002 | Tìm kiếm (API) | `GET /products/search?q=wrench` trả về sản phẩm không chứa "wrench" | Trung bình | `tests/api/test_products_api.py::test_products_search_keyword_returns_only_matching_names[wrench]` |
| BUG-003 | Danh sách sản phẩm | Không có kết quả thì không hiện "There are no products found." | Thấp | `tests/ui/test_shop.py::test_search_unknown_keyword_shows_no_results_message` |
| BUG-004 | Lọc theo giá | Kéo thanh giá, request không gửi giá trần | Cao | `tests/ui/test_shop.py::test_price_slider_lower_max_reloads_cheaper_products` |
| BUG-005 | Đăng nhập | Form trống không hiện lỗi bắt buộc cho Email và Password | Trung bình | `tests/ui/test_shop.py::test_login_empty_form_shows_required_errors` |
| BUG-006 | Liên hệ | Đã chọn Subject vẫn báo "Subject is required", không gửi được | Cao | `tests/ui/test_shop.py::test_contact_empty_attachment_is_sent` |
| BUG-007 | Giỏ hàng | Thêm vào giỏ thành công nhưng báo "Oeps, something went wrong." | Trung bình | `tests/ui/test_smoke.py::test_add_claw_hammer_to_cart` |

**Tổng: 7 lỗi thật.** 5 test đỏ còn lại thuộc loại "khác môi trường", không tính (xem [BUGGY_TRIAGE.md](BUGGY_TRIAGE.md)).

---

## BUG-001 - Cột Total của từng dòng trong giỏ hàng luôn hiện `$00.00`

- **Chức năng:** Giỏ hàng
- **Môi trường:** https://with-bugs.practicesoftwaretesting.com (xanh trên PROD)
- **Các bước tái hiện:**
  1. Mở https://with-bugs.practicesoftwaretesting.com.
  2. Bấm vào sản phẩm **Combination Pliers** (đơn giá $14.15).
  3. Nhập số lượng **2**, bấm **Add to cart**.
  4. Bấm biểu tượng giỏ hàng trên menu.
  5. Xem cột **Total** của dòng Combination Pliers.
- **Kết quả mong đợi:** Total của dòng = đơn giá × số lượng = $14.15 × 2 = **$28.30** (PROD hiện `$28.30`).
- **Kết quả thực tế:** Total của dòng hiện **`$00.00`**. Dòng tổng giỏ bên dưới vẫn đúng **`$28.30`**. Lỗi assertion: `assert [0.0] == [28.3 ± 2.8e-05]`.
- **Test phát hiện:** `tests/ui/test_shop.py::test_cart_line_price_equals_unit_price_times_quantity`
- **Bằng chứng:** `docs/screenshots/BUG-001.png`, trace trong artifact `report-buggy`

  ![BUG-001](screenshots/BUG-001.png)

- **Ghi chú:** cùng lỗi này làm đỏ thêm 2 kịch bản BDD `tests/bdd/test_cart.py::test_cart_line_price_is_unit_price_times_quantity[Combination Pliers-1]` (`[0.0] == [14.15]`) và `[Claw Hammer-3]` (`[0.0] == [34.44]`).

---

## BUG-002 - API tìm kiếm trả về sản phẩm không chứa từ khóa

- **Chức năng:** Tìm kiếm sản phẩm (REST API)
- **Môi trường:** https://api-with-bugs.practicesoftwaretesting.com (xanh trên PROD)
- **Các bước tái hiện:**
  1. Gửi `GET https://api-with-bugs.practicesoftwaretesting.com/products/search?q=wrench`.
  2. Đọc trường `name` của từng sản phẩm trong mảng `data`.
- **Kết quả mong đợi:** HTTP 200 và mọi tên sản phẩm đều chứa "wrench" (không phân biệt hoa thường). PROD trả về đúng như vậy với cả 4 từ khóa `pliers`, `hammer`, `saw`, `wrench`.
- **Kết quả thực tế:** HTTP 200, nhưng 3/4 sản phẩm không chứa "wrench": `['Adjustable Wrench', 'Angled Spanner', 'Phillips Screwdriver', 'Circular Saw']`.
- **Test phát hiện:** `tests/api/test_products_api.py::test_products_search_keyword_returns_only_matching_names[wrench]`
- **Bằng chứng:** `docs/screenshots/BUG-002.png` (kết quả pytest)

  ![BUG-002](screenshots/BUG-002.png)

- **Ghi chú:** 3 từ khóa còn lại (`pliers`, `hammer`, `saw`) vẫn xanh trên BUGGY, nên lỗi chỉ xảy ra với một số từ khóa.

---

## BUG-003 - Không có sản phẩm thì không hiện thông báo "There are no products found."

- **Chức năng:** Tìm kiếm và danh sách sản phẩm
- **Môi trường:** https://with-bugs.practicesoftwaretesting.com (xanh trên PROD)
- **Các bước tái hiện:**
  1. Mở https://with-bugs.practicesoftwaretesting.com.
  2. Gõ `zzz-no-such-tool` vào ô Search, bấm **Search**.
  3. Xem vùng danh sách sản phẩm.
- **Kết quả mong đợi:** Lưới sản phẩm trống và có dòng **"There are no products found."** (`data-test="no-results"`). PROD hiện cả hai dòng: `0 products found for 'zzz-no-such-tool'` và `There are no products found.`
- **Kết quả thực tế:** Chỉ có dòng đếm `0 products found for 'zzz-no-such-tool'`. Phần tử `no-results` **không tồn tại trong trang**. Lỗi: `Locator expected to have text 'There are no products found.'`, `Actual value: None`, `element(s) not found`.
- **Test phát hiện:** `tests/ui/test_shop.py::test_search_unknown_keyword_shows_no_results_message`
- **Bằng chứng:** `docs/screenshots/BUG-003.png`

  ![BUG-003](screenshots/BUG-003.png)

- **Ghi chú:** cùng lỗi này làm đỏ `tests/ui/test_network.py::test_home_with_empty_product_list_shows_no_results`. Test đó giả lập API trả danh sách rỗng ngay ở trang chủ (không qua tìm kiếm), nên không có cả dòng đếm: người dùng thấy một vùng trống, không có thông báo nào.

---

## BUG-004 - Kéo thanh lọc giá, request không gửi giá trần

- **Chức năng:** Lọc theo giá
- **Môi trường:** https://with-bugs.practicesoftwaretesting.com (xanh trên PROD)
- **Các bước tái hiện:**
  1. Mở https://with-bugs.practicesoftwaretesting.com, mở DevTools, tab **Network**, lọc `products`.
  2. Bấm vào nút tròn bên phải của thanh **Price Range** (đang ở 100).
  3. Nhấn phím **←** 3 lần. Nút hiện **97**.
  4. Xem các request `/products` vừa phát sinh.
- **Kết quả mong đợi:** Mỗi lần nhấn gửi một request có khoảng giá đầy đủ, lần cuối là `between=price,1,97`. Danh sách chỉ còn sản phẩm giá ≤ 97. PROD gửi `between: "price,1,99"`, `"price,1,98"`, `"price,1,97"`.
- **Kết quả thực tế:** Cả 3 request đều là `GET /products?between=price,1&page=0`, **thiếu giá trần**, nên danh sách không lọc theo 97. Test chờ response có `price,1,97` và hết giờ: `TimeoutError: Timeout 30000ms exceeded while waiting for event "response"`.
- **Test phát hiện:** `tests/ui/test_shop.py::test_price_slider_lower_max_reloads_cheaper_products`
- **Bằng chứng:** `docs/screenshots/BUG-004.png` (tab Network trong Trace Viewer, URL `products?between=price,1&page=0`)

  ![BUG-004](screenshots/BUG-004.png)

- **Ghi chú:** không có test đỏ nào khác do lỗi này.

---

## BUG-005 - Đăng nhập với form trống không hiện lỗi bắt buộc

- **Chức năng:** Đăng nhập
- **Môi trường:** https://with-bugs.practicesoftwaretesting.com (xanh trên PROD)
- **Các bước tái hiện:**
  1. Mở https://with-bugs.practicesoftwaretesting.com/#/auth/login.
  2. Để trống Email và Password.
  3. Bấm **Login**.
- **Kết quả mong đợi:** Dưới ô Email hiện **"Email is required"**, dưới ô Password hiện **"Password is required"** (PROD hiện đúng hai dòng này và không gửi form).
- **Kết quả thực tế:** Không có lỗi nào dưới hai ô (`email-error`, `password-error` không tồn tại). Form vẫn được gửi đi và chỉ hiện thông báo chung **"Invalid email or password"**. Lỗi: `Locator expected to contain text 'Email is required'`, `Actual value: None`, `element(s) not found`.
- **Test phát hiện:** `tests/ui/test_shop.py::test_login_empty_form_shows_required_errors`
- **Bằng chứng:** `docs/screenshots/BUG-005.png`

  ![BUG-005](screenshots/BUG-005.png)

- **Ghi chú:** test dừng ở assertion đầu tiên (Email). Khi tái hiện bằng tay, lỗi của Password cũng không hiện.

---

## BUG-006 - Đã chọn Subject vẫn báo "Subject is required", không gửi được form liên hệ

- **Chức năng:** Form liên hệ
- **Môi trường:** https://with-bugs.practicesoftwaretesting.com (xanh trên PROD)
- **Các bước tái hiện:**
  1. Mở https://with-bugs.practicesoftwaretesting.com/#/contact.
  2. Nhập First name `QA`, Last name `Bot`, Email `qa@example.com`.
  3. Chọn Subject **Customer service**.
  4. Nhập Message `Automated test message, long enough to pass validation.`
  5. Bấm **Send**.
- **Kết quả mong đợi:** Form được gửi và hiện **"Thanks for your message! We will contact you shortly."** (như PROD).
- **Kết quả thực tế:** Ô Subject vẫn hiện **Customer service** (giá trị `customer-service`), nhưng ngay dưới ô báo **"Subject is required"** và form không được gửi. Lỗi: `Locator expected to contain text 'Thanks for your message!'`, `Actual value: Subject is required`.
- **Test phát hiện:** `tests/ui/test_shop.py::test_contact_empty_attachment_is_sent`
- **Bằng chứng:** `docs/screenshots/BUG-006.png` (thấy cả ô Subject đã chọn và thông báo lỗi)

  ![BUG-006](screenshots/BUG-006.png)

- **Ghi chú:** lỗi xảy ra cả khi không đính kèm tệp, nên không liên quan tới tệp đính kèm. `test_contact_non_empty_attachment_is_rejected` cũng đỏ, nhưng được xếp vào "khác môi trường" vì BUGGY dùng luật đính kèm khác ("txt, pdf, jpg, < 500KB").

---

## BUG-007 - Thêm vào giỏ thành công nhưng hiện thông báo lỗi "Oeps, something went wrong."

- **Chức năng:** Giỏ hàng (trang chi tiết sản phẩm)
- **Môi trường:** https://with-bugs.practicesoftwaretesting.com (xanh trên PROD)
- **Các bước tái hiện:**
  1. Mở https://with-bugs.practicesoftwaretesting.com.
  2. Bấm vào sản phẩm **Claw Hammer**.
  3. Nhập số lượng **3**, bấm **Add to cart**.
  4. Xem thông báo hiện ở góc trên bên phải và số trên biểu tượng giỏ hàng.
- **Kết quả mong đợi:** Thông báo thành công **"Product added to shopping cart."** (như PROD) và badge giỏ hàng hiện **3**.
- **Kết quả thực tế:** Badge giỏ hàng vẫn tăng lên **3** (sản phẩm đã vào giỏ), nhưng thông báo là **"Oeps, something went wrong."** trên nền đỏ (`ngb-toast`, class `bg-danger`), rồi tự tắt. Người dùng được báo lỗi dù thao tác đã thành công. Lỗi: `Locator expected to have text 'Product added to shopping cart.'`, trong log có `unexpected value " Oeps, something went wrong. "`.
- **Test phát hiện:** `tests/ui/test_smoke.py::test_add_claw_hammer_to_cart`
- **Bằng chứng:** `docs/screenshots/BUG-007.png` (thấy toast lỗi và badge giỏ hàng)

  ![BUG-007](screenshots/BUG-007.png)

- **Ghi chú:** trước đây test chỉ kiểm badge nên vẫn xanh trên BUGGY. Lỗi được bắt sau khi siết assertion để kiểm nội dung thông báo (bài đọc buổi 4, mục 4.4). Ảnh BUG-001 cũng thấy cùng thông báo này.
