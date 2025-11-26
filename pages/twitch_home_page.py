"""Twitch home page object."""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from config.settings import BASE_URL


class TwitchHomePage(BasePage):
    """Page object for Twitch home page."""
    
    # Locators for mobile version - primary selectors
    # Mobile version has search bar at the top
    # Primary selector (most common)
    SEARCH_INPUT = (By.CSS_SELECTOR, "input[type='search']")
    # Use the exact XPath provided by user: //*[@id="root"]/div[2]/a[2]
    SEARCH_ICON = (By.XPATH, "//*[@id='root']/div[2]/a[2]")
    # Search results container - check for section elements inside
    SEARCH_RESULTS_CONTAINER = (By.XPATH, "//*[@id='page-main-content-wrapper']/div/div")
    SEARCH_RESULTS_SECTION = (By.XPATH, "//*[@id='page-main-content-wrapper']/div/div/section")
    # Legacy selector for backward compatibility
    SEARCH_RESULTS = (By.CSS_SELECTOR, "[data-a-target='search-result-item']")
    # Streamer cards - located in the streamer list container
    # Each streamer is in div[N]/button where N is the streamer index (1-based)
    STREAMER_LIST_CONTAINER = (By.XPATH, "//*[@id='page-main-content-wrapper']/div/div/div[1]/div/div")
    # Base xpath for streamer buttons: div[N]/button where N is the streamer index
    STREAMER_BUTTON_BASE_XPATH = "//*[@id='page-main-content-wrapper']/div/div/div[1]/div/div/div"
    STREAMER_CARD = (By.XPATH, "//*[@id='page-main-content-wrapper']/div/div/div[1]/div/div/div/button")
    STREAMER_CARD_FALLBACK = [
        (By.XPATH, "//*[@id='page-main-content-wrapper']/div/div/div[1]/div/div/div//button"),
        (By.XPATH, "//*[@id='page-main-content-wrapper']/div/div/div[1]/div/div/div//a"),
        (By.CSS_SELECTOR, "[data-a-target='search-result-item'] a"),
    ]
    # "檢視全部" (View All) button in first section
    VIEW_ALL_BUTTON = (By.XPATH, "//*[@id='page-main-content-wrapper']/div/div/section[1]/div[1]/a")
    
    # Fallback locators for mobile (tried in order)
    SEARCH_INPUT_FALLBACK = [
        (By.XPATH, "//input[@type='search']"),
        (By.XPATH, "//input[contains(@placeholder, '搜尋')]"),
        (By.XPATH, "//input[contains(@placeholder, 'Search')]"),
        (By.XPATH, "//input[contains(@placeholder, 'search')]"),
        (By.CSS_SELECTOR, "input[data-a-target='tw-input']"),
        (By.XPATH, "//input[contains(@data-a-target, 'input')]"),
        (By.XPATH, "//input[@type='text' and contains(@placeholder, 'Search')]"),
        (By.XPATH, "//input[@type='text' and contains(@placeholder, '搜尋')]"),
        (By.CSS_SELECTOR, "input[type='text']"),
    ]
    SEARCH_ICON_FALLBACK = [
        (By.XPATH, "//*[@id='root']/div[2]/a[2]"),  # Exact XPath from user (also primary)
        (By.CSS_SELECTOR, "a[data-a-target='top-nav-search-link']"),
        (By.XPATH, "//a[contains(@href, 'search')]"),
        (By.XPATH, "//button[contains(@aria-label, '搜尋')]"),
        (By.XPATH, "//button[contains(@aria-label, 'Search')]"),
        (By.XPATH, "//button[contains(@aria-label, 'search')]"),
        (By.CSS_SELECTOR, "button[data-a-target='search-box-button']"),
        (By.XPATH, "//button[contains(@class, 'search')]"),
        (By.XPATH, "//a[contains(@class, 'search')]"),
    ]
    
    def __init__(self, driver):
        """
        Initialize Twitch home page.
        
        Args:
            driver: WebDriver instance
        """
        super().__init__(driver)
    
    def navigate_to(self):
        """Navigate to Twitch mobile home page.
        Waits only for search icon to be visible, then returns immediately.
        """
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        # Navigate to Twitch - mobile emulation will automatically serve mobile version
        print("Navigating to Twitch...")
        self.driver.get(BASE_URL)
        print("✓ Navigated to Twitch home page")
        
        # Wait ONLY for search icon to be visible - this is the key element we need
        # Once search icon is visible, we can proceed immediately
        search_icon_xpath = "//*[@id='root']/div[2]/a[2]"
        print(f"Waiting for search icon to be visible: {search_icon_xpath}")
        
        try:
            # Wait for search icon with fast polling
            wait = WebDriverWait(self.driver, 10, poll_frequency=0.05)
            wait.until(EC.visibility_of_element_located((By.XPATH, search_icon_xpath)))
            print("✓ Search icon is visible - navigation complete!")
        except Exception as e:
            # If search icon not found, try quick popup handling and continue
            print(f"⚠ Search icon not immediately visible: {e}")
            try:
                self.handle_popups()
            except:
                pass
            # Continue anyway - click_search_icon will handle waiting
            print("✓ Navigation complete (will wait for icon in click_search_icon)")
    
    def click_search_icon(self):
        """
        Click the search icon immediately when it becomes visible.
        Uses the exact XPath: //*[@id="root"]/div[2]/a[2]
        Element is in footer, no scrolling needed.
        Optimized: First check if element is already visible, then wait if needed.
        """
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        import time
        
        print("\n=== Clicking Search Icon (Fast) ===")
        
        xpath = "//*[@id='root']/div[2]/a[2]"
        
        
        # Strategy: First quickly check if element is already visible
        # If yes, click immediately. If no, then wait with fast polling.
        try:
            # Quick check: Is element already visible?
            try:
                icon_element = self.driver.find_element(By.XPATH, xpath)
                if icon_element.is_displayed():
                    print("✓ Search icon already visible - clicking immediately!")
                    self.driver.execute_script("arguments[0].click();", icon_element)
                    print("✓ Clicked using JavaScript")
                    # Quick check for search input
                    self._wait_for_search_input_fast()
                    return
            except:
                pass  # Element not found yet, will wait below
            
            # If not immediately visible, wait with very fast polling
            print(f"Waiting for search icon to appear: {xpath}")
            wait = WebDriverWait(self.driver, 5, poll_frequency=0.05)  # Check every 0.05 seconds (50ms)
            icon_element = wait.until(EC.visibility_of_element_located((By.XPATH, xpath)))
            
            print("✓ Search icon is visible - clicking immediately...")
            self.driver.execute_script("arguments[0].click();", icon_element)
            print("✓ Clicked using JavaScript")
            
            # Wait for search input with fast polling
            self._wait_for_search_input_fast()
            return
                
        except Exception as e:
            print(f"✗ Failed to click search icon: {e}")
            
            # Try fallback: look for search input directly
            print("Trying fallback: looking for search input directly...")
            for locator in [self.SEARCH_INPUT] + self.SEARCH_INPUT_FALLBACK[:3]:
                try:
                    search_input = WebDriverWait(self.driver, 2, poll_frequency=0.05).until(
                        EC.visibility_of_element_located(locator)
                    )
                    print(f"✓ Found search input directly: {locator}")
                    search_input.click()
                    return
                except:
                    continue
        
        # If we get here, something went wrong
        raise Exception("Could not click search icon.")
    
    def _wait_for_search_input_fast(self):
        """Helper method to quickly wait for search input to appear."""
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        # Quick check first
        for input_locator in [self.SEARCH_INPUT] + self.SEARCH_INPUT_FALLBACK[:3]:
            try:
                input_elem = self.driver.find_element(*input_locator)
                if input_elem.is_displayed():
                    print("✓✓✓ SUCCESS! Search input is visible! ✓✓✓")
                    return
            except:
                continue
        
        # If not immediately visible, wait with fast polling
        for input_locator in [self.SEARCH_INPUT] + self.SEARCH_INPUT_FALLBACK[:3]:
            try:
                input_elem = WebDriverWait(self.driver, 3, poll_frequency=0.05).until(
                    EC.visibility_of_element_located(input_locator)
                )
                print("✓✓✓ SUCCESS! Search input is now visible! ✓✓✓")
                return
            except:
                continue
        
        print("⚠ Search input not found, but click was executed")
    
    def search_for(self, search_term):
        """
        Search for a term in mobile version.
        Waits for search input to be visible, then types and waits for results.
        
        Args:
            search_term: Term to search for
        """
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        # Wait for search input to be visible, then type immediately
        search_input = None
        for locator in [self.SEARCH_INPUT] + self.SEARCH_INPUT_FALLBACK:
            try:
                search_input = WebDriverWait(self.driver, 10).until(
                    EC.visibility_of_element_located(locator)
                )
                print(f"✓ Search input found and visible")
                break
            except:
                continue
        
        if not search_input:
            raise Exception("Could not find visible search input field")
        
        # Type search term immediately
        search_input.clear()
        search_input.send_keys(search_term)
        print(f"✓ Typed search term: {search_term}")
        
        # Wait for search results to appear - check for section elements
        try:
            wait = WebDriverWait(self.driver, 2, poll_frequency=0.1)
            wait.until(
                lambda driver: len(driver.find_elements(*self.SEARCH_RESULTS_SECTION)) > 0
            )
            print("✓ Search results appeared (sections found)")
        except:
            # If no results appear, try pressing Enter
            try:
                from selenium.webdriver.common.keys import Keys
                search_input.send_keys(Keys.RETURN)
                print("✓ Pressed Enter to submit search")
                # Wait for results after Enter - check for section elements
                wait = WebDriverWait(self.driver, 5, poll_frequency=0.1)
                wait.until(
                    lambda driver: len(driver.find_elements(*self.SEARCH_RESULTS_SECTION)) > 0
                )
                print("✓ Search results appeared after Enter (sections found)")
            except Exception as e:
                print(f"⚠ Search results may not have appeared: {e}")
    
    def click_view_all(self):
        """
        Click the "檢視全部" (View All) button in the first search results section.
        This should be called after search results are displayed.
        """
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        print("\n=== Clicking '檢視全部' (View All) button ===")
        
        # Wait for search results sections to be present first
        try:
            wait = WebDriverWait(self.driver, 5, poll_frequency=0.1)
            wait.until(
                lambda driver: len(driver.find_elements(*self.SEARCH_RESULTS_SECTION)) > 0
            )
            print("✓ Search results sections found")
        except:
            print("⚠ Search results sections not found, but will try to click anyway")
        
        # Wait for "檢視全部" button to be visible and clickable
        try:
            print(f"Waiting for '檢視全部' button: {self.VIEW_ALL_BUTTON[1]}")
            wait = WebDriverWait(self.driver, 5, poll_frequency=0.1)
            view_all_button = wait.until(EC.element_to_be_clickable(self.VIEW_ALL_BUTTON))
            
            print("✓ '檢視全部' button is visible and clickable - clicking...")
            
            # Click using JavaScript (fastest and most reliable)
            try:
                self.driver.execute_script("arguments[0].click();", view_all_button)
                print("✓ Clicked '檢視全部' button using JavaScript")
            except:
                view_all_button.click()
                print("✓ Clicked '檢視全部' button using standard click")
            
            # Wait a moment for page to navigate/update
            import time
            time.sleep(1)
            
            return
            
        except Exception as e:
            print(f"✗ Failed to click '檢視全部' button: {e}")
            raise Exception(f"Could not click '檢視全部' button: {e}")
    
    def scroll_search_results(self, times=2):
        """
        Scroll down in search results.
        Scrolls the page down to load more search results.
        
        Args:
            times: Number of times to scroll
        """
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        import time
        
        print(f"\n=== Scrolling search results ({times} times) ===")
        
        # Wait for search results to be present before scrolling - check for section elements
        try:
            WebDriverWait(self.driver, 3, poll_frequency=0.1).until(
                lambda driver: len(driver.find_elements(*self.SEARCH_RESULTS_SECTION)) > 0
            )
            print("✓ Search results found (sections present)")
        except:
            print("⚠ Search results not found, but will scroll anyway")
        
        # Get current scroll position
        current_scroll = self.driver.execute_script("return window.pageYOffset;")
        print(f"  Current scroll position: {current_scroll}")
        
        # Scroll down multiple times
        for i in range(times):
            print(f"  Scrolling down ({i+1}/{times})...")
            
            # Method 1: Scroll by pixels (most reliable)
            self.driver.execute_script("window.scrollBy(0, 200);")
            time.sleep(0.2)  # Small delay for browser to process
            
            # Verify scroll happened
            new_scroll = self.driver.execute_script("return window.pageYOffset;")
            print(f"    New scroll position: {new_scroll}")
            
            # If scroll didn't work, try alternative methods
            if new_scroll == current_scroll:
                print(f"    ⚠ Scroll didn't change, trying alternative method...")
                # Try scrolling to a specific position
                target_scroll = current_scroll + 300
                self.driver.execute_script(f"window.scrollTo(0, {target_scroll});")
                time.sleep(0.2)
                new_scroll = self.driver.execute_script("return window.pageYOffset;")
            
            current_scroll = new_scroll
        
        # Final scroll position
        final_scroll = self.driver.execute_script("return window.pageYOffset;")
        print(f"✓ Scrolled {times} time(s). Final scroll position: {final_scroll}")
        
        # Small wait for content to load after scrolling
        time.sleep(0.5)
    
    def select_one_streamer(self):
        """
        Select the 3rd streamer from the search results list.
        Streamers are located in //*[@id="page-main-content-wrapper"]/div/div/div[1]/div/div
        Each streamer is in div[N]/button where N is the streamer index (1-based).
        Selects div[3]/button (the 3rd streamer).
        
        Returns:
            str: URL or identifier of the selected streamer
        """
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        import time
        
        streamer_index = 3  # Select the 3rd streamer (div[3]/button)
        print(f"\n=== Selecting streamer #{streamer_index} ===")
        
        # Wait for streamer list container to have at least one streamer
        print("Waiting for streamer list to have values...")
        wait = WebDriverWait(self.driver, 10, poll_frequency=0.1)
        
        # Wait until streamer list container exists and has streamers
        wait.until(
            lambda d: len(d.find_elements(*self.STREAMER_CARD)) > 0
        )
        print("✓ Streamer list container has streamers")
        
        # Construct xpath for the 3rd streamer: div[3]/button
        streamer_xpath = f"{self.STREAMER_BUTTON_BASE_XPATH}[{streamer_index}]/button"
        print(f"Looking for streamer at: {streamer_xpath}")
        
        # Wait for the 3rd streamer button to be visible and clickable
        try:
            streamer_button = wait.until(
                EC.element_to_be_clickable((By.XPATH, streamer_xpath))
            )
            print(f"✓ Streamer #{streamer_index} button found and clickable")
        except:
            # If 3rd streamer doesn't exist, try to find how many streamers are available
            all_streamers = self.driver.find_elements(*self.STREAMER_CARD)
            available_count = len([s for s in all_streamers if s.is_displayed()])
            
            if available_count == 0:
                raise Exception("No visible streamers found in streamer list")
            
            if available_count < streamer_index:
                print(f"⚠ Only {available_count} streamer(s) available, selecting last one (div[{available_count}]/button)")
                streamer_index = available_count
                streamer_xpath = f"{self.STREAMER_BUTTON_BASE_XPATH}[{streamer_index}]/button"
                streamer_button = wait.until(
                    EC.element_to_be_clickable((By.XPATH, streamer_xpath))
                )
            else:
                raise Exception(f"Streamer #{streamer_index} not found or not clickable")
        
        # Get streamer info (if available)
        try:
            streamer_text = streamer_button.text
            print(f"✓ Streamer #{streamer_index} text: {streamer_text}")
        except:
            pass
        
        # Scroll to the streamer button to ensure it's in view
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", streamer_button)
        time.sleep(0.2)
        
        # Click immediately
        try:
            self.driver.execute_script("arguments[0].click();", streamer_button)
            print(f"✓ Clicked streamer #{streamer_index} button using JavaScript")
        except:
            streamer_button.click()
            print(f"✓ Clicked streamer #{streamer_index} button using standard click")
        
        # Return identifier (could be text or other attribute)
        try:
            return streamer_button.text or f"streamer_{streamer_index}"
        except:
            return f"streamer_{streamer_index}"

