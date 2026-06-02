from selenium.common.exceptions import StaleElementReferenceException, ElementClickInterceptedException, \
    TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

CLICK_RETRY = 5


class BasePage(object):
    def __init__(self, driver):
        self.driver = driver

    def wait(self, timeout=5):
        return WebDriverWait(self.driver, timeout=timeout)

    def find(self, locator):
        return self.wait().until(EC.presence_of_element_located(locator))

    def click(self, locator):
        for i in range(CLICK_RETRY):
            try:
                self.find(locator)
                self.wait().until(EC.element_to_be_clickable(locator)).click()
                return
            except (StaleElementReferenceException, ElementClickInterceptedException, TimeoutException):
                if i == CLICK_RETRY - 1:
                    raise

    def get_url(self):
        return self.driver.current_url
