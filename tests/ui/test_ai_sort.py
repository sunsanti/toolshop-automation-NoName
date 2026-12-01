
import pytest
from pages.home_page import HomePage

pytestmark = pytest.mark.ui


def test_sort_products_by_name_ascending(page):
    """Kiểm tra sản phẩm được sắp xếp theo tên A-Z."""
    home = HomePage(page).open()

    home.sort_by("name,asc")

    names = home.product_names.all_inner_texts()

    assert len(names) > 0
    assert names == sorted(names)
