# Toolshop Automation Testing — Nhóm NoName

[![CI](https://github.com/sunsanti/toolshop-automation-NoName/actions/workflows/ci.yml/badge.svg)](https://github.com/sunsanti/toolshop-automation-NoName/actions/workflows/ci.yml)

Dự án tự động hóa kiểm thử website **Practice Software Testing (Toolshop)** bằng **Python, Pytest và Playwright**. Bộ kiểm thử gồm UI, REST API, network mocking, BDD và quy trình CI/CD trên GitHub Actions. Sprint 3 tập trung chạy bộ test trên hai phiên bản **PROD** và **BUGGY**, thu thập bằng chứng lỗi và kiểm chứng test được AI hỗ trợ tạo ra.


## 1. Phân công thành viên

| Thành viên | Nhiệm vụ phụ trách | Sản phẩm / Bằng chứng |
|---|---|---|
| [Dương Đăng Quân] | Xây dựng UI/API automation, Page Object Model, BDD, cấu hình CI/CD và chạy kiểm thử trên PROD/BUGGY | `tests/ui/`, `tests/api/`, `tests/bdd/`, `pages/`, `.github/workflows/ci.yml` |
| [Nguyễn Thị Huyền] | Kiểm thử và đối chiếu lỗi PROD/BUGGY, xây dựng báo cáo lỗi, sử dụng AI tạo và cải thiện test, hoàn thiện tài liệu dự án | `docs/BUG_REPORT.md`, `docs/screenshots/`, `tests/ui/test_ai_sort.py`, `README.md` |


## 2. Công nghệ và cấu trúc

- **Python**, **Pytest**, **Playwright**: chạy kiểm thử tự động.
- **pytest-bdd**: kiểm thử kịch bản BDD/Gherkin.
- **pytest-html**, Playwright screenshot/trace: báo cáo và bằng chứng thất bại.
- **pytest-xdist**: hỗ trợ chạy song song.
- **GitHub Actions**: chạy kiểm thử trên Chromium, Firefox, WebKit và phiên bản BUGGY.

Các thư mục chính:

```text
pages/                 # Page Object Model
tests/                 # UI, API, BDD, các test khác
data/                  # Test data (ví dụ: từ khóa tìm kiếm)
docs/                  # BUG_REPORT và ảnh minh chứng
.github/workflows/     # Workflow CI
conftest.py            # Fixture và cấu hình theo môi trường
pytest.ini             # Pytest markers
requirements.txt       # Thư viện Python
.env.example           # Mẫu biến môi trường
```

## 3. Cài đặt và chạy trên máy cá nhân (Windows PowerShell)

Yêu cầu: Git, Python (CI dùng **Python 3.12**; nhóm đã thử nghiệm local với **Python 3.14**) và trình duyệt Playwright.

```powershell
git clone https://github.com/sunsanti/toolshop-automation-NoName.git
cd toolshop-automation-NoName
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m playwright install chromium
Copy-Item .env.example .env
```

> Không commit `.env`, token cá nhân, `.venv`, `test-results/` hoặc báo cáo HTML phát sinh. `conftest.py` đọc `.env`, nhưng biến môi trường đã đặt trong PowerShell được ưu tiên.

### 3.1. Chạy trên PROD

```powershell
$env:BASE_URL="https://practicesoftwaretesting.com"
$env:API_URL="https://api.practicesoftwaretesting.com"
$env:ROUTE_PREFIX=""
$env:GITHUB_API_URL="https://api.github.com"

python -m pytest -v --browser chromium
```

Chỉ chạy UI hoặc API:

```powershell
python -m pytest tests/ui/ -v --browser chromium
python -m pytest tests/api/ -v
```

Chạy riêng test AI sau khi sửa:

```powershell
python -m pytest tests/ui/test_ai_sort.py -v --headed
```

### 3.2. Chạy trên BUGGY

```powershell
$env:BASE_URL="https://with-bugs.practicesoftwaretesting.com"
$env:API_URL="https://api-with-bugs.practicesoftwaretesting.com"
$env:ROUTE_PREFIX="/#"
$env:GITHUB_API_URL="https://api.github.com"

python -m pytest -v --browser chromium --screenshot only-on-failure --tracing retain-on-failure
```

BUGGY là phiên bản cố ý có lỗi nên một số test **được kỳ vọng FAILED**. Không tự động coi mọi test đỏ là lỗi nghiệp vụ: cần so sánh với PROD và xem screenshot/trace.

### 3.3. Tạo báo cáo HTML và xem Trace Viewer

```powershell
python -m pytest -v --browser chromium --html=report.html --self-contained-html --screenshot only-on-failure --tracing retain-on-failure
```

Sau một lần test thất bại, tìm file `trace.zip` tương ứng trong `test-results/`, sau đó mở:

```powershell
python -m playwright show-trace "duong-dan-den-trace.zip"
```

## 4. Bảng test case

Bộ test gồm 32 test (đếm bằng `pytest --collect-only`, Chromium).

| ID | Chức năng | Mô tả | Các bước | Dữ liệu | Kết quả mong đợi |
|---|---|---|---|---|---|
| TC-SMK-01 | Tìm kiếm | Tìm theo từ khóa | Mở trang chủ → nhập từ khóa → Search | `pliers` | Có sản phẩm; mọi tên chứa "pliers" |
| TC-SMK-02 | Giỏ hàng | Thêm sản phẩm vào giỏ | Mở Claw Hammer → số lượng 3 → Add to cart | `Claw Hammer`, `3` | Hiện `Product added to shopping cart.`; badge giỏ hàng hiện `3` |
| TC-SMK-03 | Đăng nhập | Email không tồn tại | Mở Login → nhập email ngẫu nhiên → Login | Email có uuid, `WrongPass123!` | Hiện `Invalid email or password`; vẫn ở `/auth/login` |
| TC-SMK-04 | Liên hệ | Gửi form trống | Mở Contact → bấm Send | Form trống | Hiện `Subject is required` và `Message is required` |
| TC-UI-01 | Tìm kiếm | Kiểm tra trạng thái không có kết quả | Mở trang chủ → nhập từ khóa → tìm kiếm | `zzz-no-such-tool` | 0 thẻ sản phẩm; hiện `There are no products found.` |
| TC-UI-02 | Sắp xếp giá | Thứ tự sản phẩm theo giá | Chọn tăng dần/giảm dần → đọc giá các sản phẩm | `price,asc`; `price,desc` | Giá tăng dần hoặc giảm dần đúng lựa chọn |
| TC-UI-03 | Lọc giá | Điều chỉnh giá tối đa | Giảm nút slider tối đa 3 bước → kiểm tra request và giá | Từ 100 về 97 | Request chứa khoảng giá; sản phẩm không vượt quá 97 |
| TC-UI-04 | Lọc danh mục | Kiểm tra bộ lọc Hammer | Chọn checkbox Hammer → đọc tên sản phẩm | `Hammer` | Tên sản phẩm khớp điều kiện test |
| TC-UI-05 | Chi tiết sản phẩm | Đối chiếu thông tin sản phẩm | Chọn sản phẩm đầu → mở trang chi tiết → đối chiếu tên/giá | Sản phẩm đầu tiên | Tên và giá khớp giữa danh sách và chi tiết |
| TC-UI-06 | Giỏ hàng | Tính thành tiền sản phẩm | Mở Combination Pliers → thêm 2 → vào giỏ | `Combination Pliers`, `2` | Thành tiền dòng = đơn giá × 2; tổng giỏ đúng |
| TC-UI-07 | Giỏ hàng | Điều hướng Continue Shopping | Thêm Hammer → vào giỏ → chọn Continue Shopping | `Hammer` | Quay về trang chủ, danh sách hiển thị |
| TC-UI-08 | Đăng nhập | Validation dữ liệu bắt buộc | Mở Login → để trống email/password → bấm Login | Hai trường rỗng | Hiện lỗi bắt buộc cho email và password |
| TC-UI-09 | Tài khoản | Hiển thị account sau đăng nhập | Dùng fixture logged_in_page → mở account | Tài khoản test | Hiện `My account` và menu người dùng |
| TC-UI-10 | Liên hệ | Gửi contact kèm tệp rỗng | Điền form → chọn subject → tải `empty.txt` → Submit | Tệp 0 byte | Hiện `Thanks for your message!` |
| TC-UI-11 | Liên hệ | Từ chối tệp có nội dung | Điền form → chọn subject → tải `notes.txt` → Submit | Tệp có chữ `hello` | Hiện `File should be empty.` |
| TC-UI-12 | Liên kết ngoài | Mở liên kết GitHub | Mở trang chủ → click footer GitHub | Footer link | Mở tab mới đúng URL GitHub |
| TC-UI-13 | Network | Trang vẫn hoạt động khi chặn ảnh | Chặn request ảnh bằng route → tải trang | Image route aborted | Tên sản phẩm vẫn hiển thị |
| TC-UI-14 | Mock API | Empty-state khi API rỗng | Mock danh sách sản phẩm với `data: []` → tải trang | JSON `data: []` | Hiện `There are no products found.` và 0 thẻ sản phẩm |
| TC-UI-15 | AI test: A–Z | Sắp xếp tên tăng dần | Chọn `name,asc` → chờ hoàn tất → đọc tên | `name,asc` | Danh sách tên theo A–Z |
| TC-API-01 | Danh sách sản phẩm | Hợp đồng dữ liệu và phân trang | GET `/products` → xác nhận status và JSON | `page=1` | HTTP 200; đủ pagination và thuộc tính hợp lệ |
| TC-API-02 | API tìm kiếm | Lọc tên theo từ khóa | GET `/products/search` → đối chiếu tên | `data/search_keywords.json` | HTTP 200; tên đáp ứng tiêu chí test |
| TC-API-03 | API bảo vệ | Truy cập endpoint bảo vệ không token | GET `/users/me` không token | Không token | HTTP 401 |
| TC-API-04 | Không tìm thấy | Truy cập sản phẩm không tồn tại | GET `/products/does-not-exist` | `does-not-exist` | HTTP 404 |
| TC-API-05 | Đăng ký | Kiểm tra body đăng ký rỗng | POST `/users/register` với body `{}` | `{}` | HTTP 422; có lỗi email và password |
| TC-API-06 | Người dùng | Truy cập profile với token | Đăng ký/đăng nhập → GET `/users/me` | Token hợp lệ | HTTP 200; email đúng tài khoản |
| TC-API-07 | API giỏ hàng | Lưu sản phẩm và số lượng | Tạo cart → POST item quantity 2 → GET cart | Product đầu tiên; quantity 2 | Cart có 1 item đúng ID và số lượng |
| TC-BDD-01 | Giỏ hàng (BDD) | Thành tiền dòng = đơn giá × số lượng | `tests/bdd/features/cart.feature`: mở sản phẩm → thêm vào giỏ → vào giỏ | `Combination Pliers, 1`; `Claw Hammer, 3` | 1 dòng đúng sản phẩm; thành tiền dòng đúng; tổng giỏ = tổng các dòng |

Các test tương ứng nằm tại `tests/ui/test_smoke.py`, `tests/ui/test_shop.py`, `tests/ui/test_network.py`, `tests/ui/test_ai_sort.py`, `tests/api/` và `tests/bdd/`.

## 5. Kết quả CI/CD

Workflow: [GitHub Actions – CI](https://github.com/sunsanti/toolshop-automation-NoName/actions/workflows/ci.yml).

- Job `test`: chạy bộ test trên **Chromium, Firefox, WebKit** với dịch vụ Toolshop dựng bằng Docker trên GitHub Actions.
- Job `buggy`: chạy bộ test trên Toolshop BUGGY, dùng `SPRINT=sprint5-with-bugs`, `ROUTE_PREFIX=/#`, và `continue-on-error: true` vì dự kiến có test thất bại.
- Workflow xuất HTML report và `test-results/` làm artifact để tra cứu lỗi.

### Ảnh kết quả CI

![Ảnh CI xanh](docs/screenshots/ci-green.png)

### Ảnh Trace Viewer

![Ảnh Playwright Trace Viewer](docs/screenshots/trace-viewer.png)

## 6. Kết quả đối chiếu PROD và BUGGY

Cùng một bộ test, không sửa test giữa hai lần chạy (Chromium, 02/12/2026): PROD **32 passed**; BUGGY **13 failed, 18 passed, 1 error**. Trên CI (Toolshop dựng bằng Docker, [lượt chạy](https://github.com/sunsanti/toolshop-automation-NoName/actions/runs/46703567891)): PROD xanh cả 3 trình duyệt; BUGGY **14 failed, 17 passed, 1 error** (thêm test footer GitHub, khác môi trường). Mỗi test đỏ được phân loại trong [docs/BUGGY_TRIAGE.md](docs/BUGGY_TRIAGE.md): **7 lỗi thật**, 5 test đỏ do khác môi trường (không tính).

| Mã | Hiện tượng | PROD | BUGGY | Phân loại |
|---|---|---|---|---|
| BUG-001 | Cột Total từng dòng trong giỏ luôn `$00.00` | PASSED | FAILED | Lỗi thật |
| BUG-002 | API tìm `wrench` trả về sản phẩm không chứa "wrench" | PASSED | FAILED | Lỗi thật |
| BUG-003 | Không có sản phẩm thì không hiện `There are no products found.` | PASSED | FAILED | Lỗi thật |
| BUG-004 | Request lọc giá thiếu giá trần (`between=price,1`) | PASSED | FAILED | Lỗi thật |
| BUG-005 | Form đăng nhập trống không hiện lỗi bắt buộc | PASSED | FAILED | Lỗi thật |
| BUG-006 | Đã chọn Subject vẫn báo `Subject is required` | PASSED | FAILED | Lỗi thật |
| BUG-007 | Thêm vào giỏ thành công nhưng báo `Oeps, something went wrong.` | PASSED | FAILED | Lỗi thật (bắt được sau khi siết assertion) |

Chi tiết từng lỗi, bước tái hiện và ảnh minh chứng: **[docs/BUG_REPORT.md](docs/BUG_REPORT.md)**.

## 7. Sử dụng AI có kiểm chứng

**Công cụ AI:** ChatGPT. **Test:** `tests/ui/test_ai_sort.py::test_sort_products_by_name_ascending`.

| Test | AI viết gì | Sai/thiếu ở đâu | Người thực hiện sửa gì | Commit |
|---|---|---|---|---|
| Sắp xếp tên A–Z | AI tạo test chọn `name,asc`, đọc tên sản phẩm, so sánh với `sorted(names)` | Bản draft đọc dữ liệu ngay sau `sort_by()` mà chưa chờ UI cập nhật (`all_inner_texts()` không chờ), nên đọc phải danh sách cũ; thực tế **FAILED trên PROD**. `sorted()` mặc định phân biệt hoa thường | Kiểm tra dropdown đã là `name,asc`, chờ danh sách đạt điều kiện sắp xếp (không dùng `sleep`), yêu cầu ít nhất 2 sản phẩm, so sánh không phân biệt hoa thường (`str.casefold`), thông báo assertion in ra danh sách tên; chạy lại **PASSED trên PROD** | AI draft: [`a6bb120`](https://github.com/sunsanti/toolshop-automation-NoName/commit/a6bb120); review/fix: [`32fdcec`](https://github.com/sunsanti/toolshop-automation-NoName/commit/32fdcec) |

Lịch sử thực hiện:

1. Commit `a6bb120` giữ nguyên bản test AI đầu tiên, đã chạy và ghi nhận FAILED (`Combination Pliers` xuất hiện trước `Bolt Cutters`, tức là đọc phải danh sách chưa sắp xếp).
2. Commit `32fdcec` lưu bản review/fix.
3. Chạy lại bản sửa trên PROD và xác nhận PASSED.
4. Soát lần hai: bản fix tự viết đoạn JavaScript (`page.wait_for_function`) để chờ danh sách được sắp xếp, trong khi Toolshop đã có phần tử báo hiệu `sorting_completed` (`HomePage.sorting_completed`, cách mà `test_sort_by_price_orders_products` đang dùng). Đổi sang `expect(home.sorting_completed).to_be_attached()`: test ngắn hơn, chờ đúng sự kiện của ứng dụng, và không có logic sắp xếp thứ hai viết bằng JS cũng cần được kiểm. Chạy 5 lần liên tiếp và chạy song song trên Chromium, Firefox: đều PASSED.


## 8. Test chập chờn (flaky)

Nguyên tắc: không dùng `sleep` hay `wait_for_timeout`, mà chờ đúng sự kiện. Kiểm tra: `grep -rn "sleep\|wait_for_timeout" tests pages` không in gì.

| Nguyên nhân flaky | Chỗ xảy ra trong Toolshop | Cách repo xử lý |
|---|---|---|
| Bất đồng bộ chồng nhau (race) | Tìm kiếm ngay khi mở trang: danh sách trang chủ về muộn ghi đè kết quả tìm kiếm | `HomePage.open()` chờ response danh sách sản phẩm đầu tiên (`expect_response`) rồi mới trả về |
| Đọc trang trước khi nó cập nhật | Tìm kiếm, sắp xếp, lọc xong mới vẽ lại lưới | Chờ phần tử báo hiệu của Toolshop: `search_completed`, `sorting_completed`, `filter_completed`, rồi mới đọc dữ liệu |
| Chờ sai request | Kéo thanh giá phát nhiều request liên tiếp | `HomePage.lower_max_price()` chờ đúng response có giá cuối (`between=price,1,<max>`) |
| Dữ liệu cố định, dùng lại | Đăng ký và đăng nhập | Email sinh ngẫu nhiên bằng `uuid` cho mỗi lần chạy |

Ví dụ có thật trong Sprint 3: bản test AI đầu tiên (`a6bb120`) đọc tên ngay sau `sort_by()`, nên đọc phải danh sách chưa sắp xếp và đỏ trên PROD. Bản sửa chờ `sorting_completed` (mục 7).

CI chạy với `-n 2 --reruns 1`. `--reruns 1` chỉ để chịu được một lần mạng chập chờn. Test nào lần nào cũng phải chạy lại mới xanh thì coi là lỗi (của test hoặc của ứng dụng), không dựa vào rerun để che đi.
