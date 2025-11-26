"""Twitch streamer page object."""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utils.helpers import wait_for_page_load, take_screenshot
import time


class TwitchStreamerPage(BasePage):
    """Page object for Twitch streamer page."""
    
    # Locators
    VIDEO_PLAYER = (By.CSS_SELECTOR, "[data-a-target='player-container']")
    VIDEO_PLAYER_CONTAINER = (By.XPATH, "//*[@id='page-main-content-wrapper']/div/div/div[2]/div[2]/div")
    STREAM_TITLE = (By.CSS_SELECTOR, "[data-a-target='stream-title']")
    CHANNEL_INFO = (By.CSS_SELECTOR, "[data-a-target='user-channel-header-item']")
    
    def __init__(self, driver):
        """
        Initialize Twitch streamer page.
        
        Args:
            driver: WebDriver instance
        """
        super().__init__(driver)
    
    def wait_for_page_to_load(self):
        """
        Wait for the streamer page to fully load.
        After basic page load, waits for video player container to appear.
        Maximum wait time: 5 seconds. Raises exception if timeout.
        """
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        # Wait for basic page load
        wait_for_page_load(self.driver)
        
        # Wait for video player container to appear (max 5 seconds)
        print(f"Waiting for video player container (max 5 seconds): {self.VIDEO_PLAYER_CONTAINER[1]}")
        wait = WebDriverWait(self.driver, 5, poll_frequency=0.1)
        
        try:
            video_container = wait.until(
                EC.presence_of_element_located(self.VIDEO_PLAYER_CONTAINER)
            )
            print("✓ Video player container found")
            time.sleep(5)
        except Exception as e:
            raise Exception(f"Video player container not found within 5 seconds: {e}")
    
    def take_screenshot(self, filename=None):
        """
        Take a screenshot of the streamer page.
        
        Args:
            filename: Optional filename for the screenshot
            
        Returns:
            str: Path to the saved screenshot
        """
        return take_screenshot(self.driver, filename)
    
    def is_video_player_visible(self):
        """
        Check if video player is visible on the page.
        Checks if video player container exists at //*[@id="page-main-content-wrapper"]/div/div/div[2]/div[2]/div
        
        Returns:
            bool: True if video player container is visible
        """
        # Primary check: video player container
        if self.is_element_present(*self.VIDEO_PLAYER_CONTAINER, timeout=3):
            try:
                element = self.driver.find_element(*self.VIDEO_PLAYER_CONTAINER)
                return element.is_displayed()
            except:
                return False
        
        # Fallback: check other video player indicators
        return self.is_element_present(*self.VIDEO_PLAYER, timeout=2)

