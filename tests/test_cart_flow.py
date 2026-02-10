from pages.login_page import LoginPage
from pages.products_page import ProductsPage


def test_add_products_to_cart(driver):
    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")

    products = ProductsPage(driver)
    products.add_random_products(2)

    cart_count = products.get_cart_count()
    assert cart_count == "2"