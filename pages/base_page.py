"""Base page class for Page Object Model."""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
from config.settings import EXPLICIT_WAIT
from utils.helpers import handle_popup_if_present


class BasePage:
    """Base class for all page objects."""
    
    def __init__(self, driver):
        """
        Initialize base page.
        
        Args:
            driver: WebDriver instance
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, EXPLICIT_WAIT)
    
    def find_element(self, by, value, timeout=None):
        """
        Find a visible element with explicit wait.
        Waits for element to be visible, not just present.
        
        Args:
            by: Selenium By locator
            value: Locator value
            timeout: Optional timeout override
            
        Returns:
            WebElement: Found visible element
        """
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        return wait.until(EC.visibility_of_element_located((by, value)))
    
    def find_clickable_element(self, by, value, timeout=None):
        """
        Find a clickable element with explicit wait.
        
        Args:
            by: Selenium By locator
            value: Locator value
            timeout: Optional timeout override
            
        Returns:
            WebElement: Found clickable element
        """
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        return wait.until(EC.element_to_be_clickable((by, value)))
    
    def click_element(self, by, value, timeout=None):
        """
        Click an element.
        
        Args:
            by: Selenium By locator
            value: Locator value
            timeout: Optional timeout override
        """
        element = self.find_clickable_element(by, value, timeout)
        element.click()
    
    def send_keys(self, by, value, text, timeout=None):
        """
        Send keys to a visible element.
        Waits for element to be visible before typing.
        
        Args:
            by: Selenium By locator
            value: Locator value
            text: Text to send
            timeout: Optional timeout override
        """
        # Wait for element to be visible and enabled
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        element = wait.until(EC.element_to_be_clickable((by, value)))
        element.clear()
        element.send_keys(text)
    
    def is_element_present(self, by, value, timeout=5):
        """
        Check if element is present on the page.
        
        Args:
            by: Selenium By locator
            value: Locator value
            timeout: Maximum time to wait
            
        Returns:
            bool: True if element is present, False otherwise
        """
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located((by, value))
            )
            return True
        except TimeoutException:
            return False
    
    def wait_for_page_load(self):
        """Wait for page to be fully loaded."""
        from utils.helpers import wait_for_page_load
        wait_for_page_load(self.driver)
    
    def handle_popups(self):
        """Handle any popups or modals that may appear."""
        return handle_popup_if_present(self.driver)
    
    def scroll_down(self, times=1):
        """
        Scroll down the page.
        
        Args:
            times: Number of times to scroll
        """
        from utils.helpers import scroll_page
        scroll_page(self.driver, times=times, direction="down")
    
    def get_current_url(self):
        """Get current page URL."""
        return self.driver.current_url

