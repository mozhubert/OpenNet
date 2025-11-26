"""Test cases for Twitch streamer search and navigation."""
import pytest,time
from pages.twitch_home_page import TwitchHomePage
from pages.twitch_streamer_page import TwitchStreamerPage
from utils.driver_manager import DriverManager
from datetime import datetime


@pytest.fixture(scope="function")
def driver():
    """
    Pytest fixture to create and manage WebDriver instance.
    
    Yields:
        webdriver.Chrome: Chrome WebDriver instance
    """
    driver = None
    try:
        driver = DriverManager.create_mobile_driver()
        yield driver
    finally:
        DriverManager.quit_driver(driver)


@pytest.fixture(scope="function")
def home_page(driver):
    """
    Pytest fixture to create Twitch home page instance.
    
    Args:
        driver: WebDriver instance from driver fixture
        
    Yields:
        TwitchHomePage: Twitch home page instance
    """
    return TwitchHomePage(driver)


@pytest.fixture(scope="function")
def streamer_page(driver):
    """
    Pytest fixture to create Twitch streamer page instance.
    
    Args:
        driver: WebDriver instance from driver fixture
        
    Yields:
        TwitchStreamerPage: Twitch streamer page instance
    """
    return TwitchStreamerPage(driver)


class TestTwitchStreamer:
    """Test class for Twitch streamer search functionality."""
    
    def test_search_and_select_starcraft_streamer(self, driver, home_page, streamer_page):
        """
        Test case: Search for StarCraft II and select a streamer.
        
        Steps:
        1. Navigate to Twitch
        2. Click search icon
        3. Input "StarCraft II"
        4. Scroll down 2 times
        5. Select one streamer
        6. Wait for page to load and take screenshot
        """
        # Step 1: Navigate to Twitch
        home_page.navigate_to()
        assert "twitch.tv" in driver.current_url.lower(), "Failed to navigate to Twitch"
        
        # Step 2: Click search icon
        home_page.click_search_icon()
        
        # Step 3: Input "StarCraft II"
        search_term = "StarCraft II"
        home_page.search_for(search_term)

        home_page.click_view_all()
        # time.sleep(5)
        
        # Step 4: Scroll down 2 times
        home_page.scroll_search_results(times=2)
        
        # Step 5: Select one streamer
        streamer_url = home_page.select_one_streamer()
        assert streamer_url is not None, "Failed to select a streamer"
        
        # Step 6: Wait for page to load and take screenshot
        streamer_page.wait_for_page_to_load()
        
        # Generate screenshot filename with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        screenshot_filename = f"starcraft_streamer_{timestamp}.png"
        screenshot_path = streamer_page.take_screenshot(screenshot_filename)
        
        # Verify screenshot was taken
        import os
        assert os.path.exists(screenshot_path), f"Screenshot not saved at {screenshot_path}"
        
        # Verify we're on a streamer page
        assert "twitch.tv" in driver.current_url.lower(), "Not on a Twitch page"
        
        print(f"\n✓ Test completed successfully!")
        print(f"✓ Streamer URL: {streamer_url}")
        print(f"✓ Screenshot saved: {screenshot_path}")

