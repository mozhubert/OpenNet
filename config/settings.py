"""Test configuration settings."""
import os
from pathlib import Path

# Base paths
BASE_DIR = Path(__file__).parent.parent
SCREENSHOTS_DIR = BASE_DIR / "screenshots"
SCREENSHOTS_DIR.mkdir(exist_ok=True)

# Test settings
# Use twitch.tv - Chrome mobile emulator will automatically serve mobile version
BASE_URL = "https://www.twitch.tv"
# When using Chrome mobile emulation, Twitch will automatically detect mobile device
# and serve the mobile-optimized version
IMPLICIT_WAIT = 2  # Reduced for faster execution
EXPLICIT_WAIT = 5
PAGE_LOAD_TIMEOUT = 10  # Increased to avoid timeout, but navigate_to won't wait for it

# Mobile emulator settings
MOBILE_DEVICE = {
    "deviceName": "iPhone 12 Pro",  # Can be changed to other devices
    "userAgent": "Mozilla/5.0 (iPhone; CPU iPhone OS 14_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.0.3 Mobile/15E148 Safari/604.1"
}

# Chrome options for mobile emulation
CHROME_OPTIONS = [
    "--disable-blink-features=AutomationControlled",
    "--disable-dev-shm-usage",
    "--no-sandbox",
    "--disable-gpu",
    "--window-size=390,844",  # iPhone 12 Pro dimensions
]

# Screenshot settings
SCREENSHOT_FORMAT = "png"
SCREENSHOT_QUALITY = 100

