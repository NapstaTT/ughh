from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from .base_page import BasePage
from .locators import ProductPageLocators


class ProductPage(BasePage):
    def add_to_basket(self):
        button = self.browser.find_element(*ProductPageLocators.ADD_TO_BASKET_BUTTON)
        button.click()

    def get_product_name(self):
        return WebDriverWait(self.browser, 10).until(
            EC.visibility_of_element_located(ProductPageLocators.PRODUCT_NAME)
        ).text

    def get_product_price(self):
        return WebDriverWait(self.browser, 10).until(
            EC.visibility_of_element_located(ProductPageLocators.PRODUCT_PRICE)
        ).text

    def should_be_success_message_with_product_name(self, expected_name):
        actual = WebDriverWait(self.browser, 10).until(
            EC.visibility_of_element_located(
                ProductPageLocators.SUCCESS_MESSAGE_PRODUCT_NAME
            )
        ).text
        assert actual == expected_name, (
            f"Название товара в сообщении '{actual}' "
            f"не совпадает с заголовком '{expected_name}'"
        )

    def should_be_basket_total_price(self, expected_price):
        actual = WebDriverWait(self.browser, 10).until(
            EC.visibility_of_element_located(ProductPageLocators.BASKET_TOTAL_PRICE)
        ).text
        assert actual == expected_price, (
            f"Стоимость корзины '{actual}' "
            f"не совпадает с ценой товара '{expected_price}'"
        )

    def should_not_be_success_message(self):
        assert self.is_not_element_present(
            *ProductPageLocators.SUCCESS_MESSAGE
        ), "Success message is presented, but should not be"

    def should_disappear_success_message(self):
        assert self.is_disappeared(
            *ProductPageLocators.SUCCESS_MESSAGE
        ), "Success message did not disappear"