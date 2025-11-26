"""WebDriver management utilities."""
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities
from config.settings import CHROME_OPTIONS, MOBILE_DEVICE, IMPLICIT_WAIT, PAGE_LOAD_TIMEOUT


class DriverManager:
    """Manages WebDriver creation and configuration."""
    
    @staticmethod
    def create_mobile_driver():
        """
        Create and configure Chrome WebDriver with mobile emulation.
        
        Returns:
            webdriver.Chrome: Configured Chrome WebDriver instance
        """
        chrome_options = Options()
        
        # Add Chrome options
        for option in CHROME_OPTIONS:
            chrome_options.add_argument(option)
        
        # Set mobile emulation - This is the key for Chrome Mobile Emulator
        # Chrome will automatically serve mobile-optimized pages when mobile emulation is enabled
        mobile_emulation = {
            "deviceName": MOBILE_DEVICE["deviceName"]  # iPhone 12 Pro
        }
        chrome_options.add_experimental_option("mobileEmulation", mobile_emulation)
        
        # Disable automation flags to make it look more like a real mobile browser
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        
        # Set mobile user agent (important for server-side mobile detection)
        chrome_options.add_argument(f'user-agent={MOBILE_DEVICE["userAgent"]}')
        
        # Ensure mobile viewport
        chrome_options.add_argument("--force-device-scale-factor=1")
        
        # Additional mobile emulation settings
        # These ensure Chrome DevTools mobile emulation is properly activated
        chrome_options.add_argument("--enable-features=NetworkService,NetworkServiceInProcess")
        
        # Create driver
        driver = webdriver.Chrome(options=chrome_options)
        
        # Configure timeouts
        driver.implicitly_wait(IMPLICIT_WAIT)
        driver.set_page_load_timeout(PAGE_LOAD_TIMEOUT)
        
        # Maximize window (will be constrained by mobile emulation)
        driver.maximize_window()
        
        return driver
    
    @staticmethod
    def quit_driver(driver):
        """
        Safely quit the WebDriver instance.
        
        Args:
            driver: WebDriver instance to quit
        """
        if driver:
            try:
                driver.quit()
            except Exception as e:
                print(f"Error quitting driver: {e}")

