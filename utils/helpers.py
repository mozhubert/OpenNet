"""Helper utilities for test framework."""
import time
from datetime import datetime
from pathlib import Path
from config.settings import SCREENSHOTS_DIR, SCREENSHOT_FORMAT


def take_screenshot(driver, filename=None):
    """
    Take a screenshot and save it to the screenshots directory.
    
    Args:
        driver: WebDriver instance
        filename: Optional filename. If not provided, generates timestamp-based name
        
    Returns:
        str: Path to the saved screenshot
    """
    if filename is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"screenshot_{timestamp}.{SCREENSHOT_FORMAT}"
    
    screenshot_path = SCREENSHOTS_DIR / filename
    driver.save_screenshot(str(screenshot_path))
    return str(screenshot_path)


def scroll_page(driver, times=1, direction="down"):
    """
    Scroll the page a specified number of times.
    Minimal delay between scrolls for browser processing.
    
    Args:
        driver: WebDriver instance
        times: Number of times to scroll
        direction: Scroll direction ("down" or "up")
    """
    scroll_amount = 500 if direction == "down" else -500
    
    for _ in range(times):
        driver.execute_script(f"window.scrollBy(0, {scroll_amount});")
        time.sleep(0.2)  # Minimal delay for browser to process scroll


def wait_for_page_load(driver, timeout=30):
    """
    Wait for page to be fully loaded.
    Returns immediately when ready, no fixed additional wait.
    
    Args:
        driver: WebDriver instance
        timeout: Maximum time to wait in seconds
    """
    start_time = time.time()
    while time.time() - start_time < timeout:
        ready_state = driver.execute_script("return document.readyState")
        if ready_state == "complete":
            # No fixed wait - let next action wait for specific elements
            return True
        time.sleep(0.2)  # Check more frequently
    return False


def handle_popup_if_present(driver, timeout=1):
    """
    Attempt to handle popups/modals that may appear on the page.
    Uses very short timeout to avoid blocking.
    
    Args:
        driver: WebDriver instance
        timeout: Maximum time to wait for popup in seconds (default: 1 second)
        
    Returns:
        bool: True if popup was found and handled, False otherwise
    """
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    
    popup_selectors = [
        (By.CSS_SELECTOR, "button[aria-label*='close' i]"),
        (By.CSS_SELECTOR, "button[aria-label*='dismiss' i]"),
        (By.CSS_SELECTOR, ".modal-close"),
        (By.CSS_SELECTOR, "[data-a-target='close-button']"),
        (By.XPATH, "//button[contains(text(), 'Close')]"),
        (By.XPATH, "//button[contains(text(), 'Got it')]"),
        (By.XPATH, "//button[contains(text(), 'Dismiss')]"),
        (By.XPATH, "//button[contains(@class, 'close')]"),
    ]
    
    # Quick check: Try to find popup immediately without waiting
    for by, selector in popup_selectors:
        try:
            elements = driver.find_elements(by, selector)
            for element in elements:
                if element.is_displayed():
                    try:
                        element.click()
                        time.sleep(0.2)  # Minimal wait for popup to close
                        return True
                    except:
                        continue
        except:
            continue
    
    # If not found immediately, try with short wait (non-blocking)
    try:
        wait = WebDriverWait(driver, timeout, poll_frequency=0.1)
        for by, selector in popup_selectors:
            try:
                element = wait.until(EC.element_to_be_clickable((by, selector)))
                element.click()
                time.sleep(0.2)
                return True
            except:
                continue
    except:
        pass
    
    return False

