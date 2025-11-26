# Twitch Test Automation Framework

A scalable and maintainable test automation framework for testing Twitch application using Selenium WebDriver and pytest.

## 🎯 Overview

This framework implements the Page Object Model (POM) pattern to ensure scalability and maintainability. It's designed to test Twitch's web application using Chrome Mobile Emulator.

**Important:** The framework uses the mobile version of Twitch (`m.twitch.tv`) to ensure proper mobile UI with search functionality. The mobile emulator is configured to use iPhone 12 Pro device profile.

## 📋 Test Scenario

The test case performs the following steps:

1. Navigate to Twitch
2. Click the search icon
3. Input "StarCraft II"
4. Scroll down 2 times
5. Select one streamer
6. Wait for page to load and take a screenshot

The framework automatically handles popups/modals that may appear during navigation.

## 🏗️ Framework Structure

```
openNet/
├── config/                 # Configuration settings
│   ├── __init__.py
│   └── settings.py        # Test configuration and constants
├── pages/                  # Page Object Model classes
│   ├── __init__.py
│   ├── base_page.py       # Base page class with common methods
│   ├── twitch_home_page.py    # Twitch home page object
│   └── twitch_streamer_page.py # Twitch streamer page object
├── utils/                  # Utility modules
│   ├── __init__.py
│   ├── driver_manager.py   # WebDriver creation and management
│   └── helpers.py          # Helper functions (screenshots, scrolling, etc.)
├── tests/                  # Test cases
│   ├── __init__.py
│   └── test_twitch_streamer.py  # Main test file
├── screenshots/            # Screenshots directory (auto-created)
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## 🚀 Setup Instructions

### Prerequisites

- Python 3.8 or higher
- Google Chrome browser installed
- ChromeDriver (automatically managed by Selenium 4.6+)

### Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd openNet
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## 🧪 Running Tests

### Run all tests:
```bash
python3 -m pytest
```

### Run with verbose output:
```bash
python3 -m pytest -v
```

### Run with HTML report:
```bash
python3 -m pytest --html=report.html --self-contained-html
```

### Run specific test:
```bash
python3 -m pytest tests/test_twitch_streamer.py::TestTwitchStreamer::test_search_and_select_starcraft_streamer
```

### Using the provided scripts:
```bash
# Linux/Mac
./run_tests.sh

# Windows
run_tests.bat
```

## 📸 Screenshots

Screenshots are automatically saved in the `screenshots/` directory with timestamps. The framework takes a screenshot after navigating to the streamer page.

## 🔧 Configuration

You can modify test settings in `config/settings.py`:

- `BASE_URL`: Twitch base URL
- `IMPLICIT_WAIT`: Implicit wait time in seconds
- `EXPLICIT_WAIT`: Explicit wait time in seconds
- `MOBILE_DEVICE`: Mobile device emulation settings
- `CHROME_OPTIONS`: Chrome browser options

## 🏛️ Framework Design Principles

### 1. **Page Object Model (POM)**
   - Separates page-specific logic from test logic
   - Makes tests more readable and maintainable
   - Reduces code duplication

### 2. **Base Classes**
   - `BasePage` provides common functionality for all pages
   - Centralized wait strategies and element interactions

### 3. **Utility Functions**
   - Reusable helper functions for common operations
   - Screenshot management
   - Popup handling

### 4. **Configuration Management**
   - Centralized settings in `config/settings.py`
   - Easy to modify test parameters

### 5. **Pytest Fixtures**
   - Proper setup and teardown of WebDriver instances
   - Reusable test fixtures

## 🎬 Test Execution Demo

![Test Execution GIF](test_execution.gif)

*Note: Replace this with an actual GIF showing the test running locally*

## 📝 Notes

- The framework automatically handles popups/modals that may appear
- Mobile emulation uses iPhone 12 Pro by default (configurable)
- Screenshots are saved with timestamps for easy tracking
- The framework waits for page elements to load before interactions

## 🐛 Troubleshooting

### ChromeDriver Issues
If you encounter ChromeDriver version mismatch:
- Selenium 4.6+ automatically manages ChromeDriver
- Ensure Chrome browser is up to date

### Element Not Found
- Increase wait times in `config/settings.py`
- Check if Twitch UI has changed (locators may need updating)

### Popup Not Handled
- The framework tries multiple popup selectors
- If a new popup appears, add its selector to `utils/helpers.py`

## 🤝 Contributing

When adding new tests:
1. Create new page objects in `pages/` if needed
2. Add test cases in `tests/`
3. Follow the existing code structure and naming conventions
4. Update this README if adding new features

## 📄 License

This project is for testing purposes.

