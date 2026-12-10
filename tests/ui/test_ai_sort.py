import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage

pytestmark = pytest.mark.ui


def test_sort_products_by_name_ascending(page):
    """Goal: sorting by name A-Z.
    Precondition: home page is open with the product list loaded.
    Expected: product names on the first page are in A-Z order (case-insensitive)."""
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()

    home.sort_by("name,asc")
    expect(home.sort_select).to_have_value("name,asc")
    # Toolshop adds this marker once the sorted list is rendered: wait on it, no polling JS.
    expect(home.sorting_completed).to_be_attached()

    names = home.product_names.all_inner_texts()
    assert len(names) >= 2, f"need at least 2 products to check order: {names}"
    assert names == sorted(names, key=str.casefold), f"Products are not sorted A-Z: {names}"
