
import pytest
from playwright.sync_api import expect
from pages.home_page import HomePage

pytestmark = pytest.mark.ui


def test_sort_products_by_name_ascending(page):
    """Verify products are sorted alphabetically A-Z."""
    home = HomePage(page).open()

    # Ensure the initial product list is visible.
    expect(home.product_names.first).to_be_visible()

    # Select ascending name order.
    home.sort_by("name,asc")
    expect(home.sort_select).to_have_value("name,asc")

    # Wait for the rendered list to become sorted.
    # Do not use a fixed sleep.
    page.wait_for_function(
        """() => {
            const elements = document.querySelectorAll(
                '[data-test="product-name"]'
            );

            const names = Array.from(elements).map(
                element => element.textContent.trim()
            );

            if (names.length < 2) {
                return false;
            }

            return names.every(
                (name, index) =>
                    index === 0 ||
                    names[index - 1].localeCompare(
                        name,
                        undefined,
                        { sensitivity: "base" }
                    ) <= 0
            );
        }""",
        timeout=15000,
    )

    names = home.product_names.all_inner_texts()

    assert len(names) >= 2, "Expected at least 2 products"
    assert names == sorted(names, key=str.casefold), (
        f"Products are not sorted A-Z: {names}"
    )
