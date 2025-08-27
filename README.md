# Beauteous Bespoke - Playwright Automation

A comprehensive Python Playwright automation framework for web testing and automation.

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- Git

### Installation

1. **Clone the repository** (if not already done):
   ```bash
   git clone <your-repo-url>
   cd Beauteous--bespoke
   ```

2. **Create a virtual environment**:
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Install Playwright browsers**:
   ```bash
   playwright install
   ```

### Environment Configuration

1. Copy the example environment file:
   ```bash
   # Windows
   copy .env.example .env

   # macOS/Linux
   cp .env.example .env
   ```

2. Edit `.env` file to customize your settings:
   ```env
   HEADLESS=false
   BROWSER=chromium
   BASE_URL=https://your-website.com
   ```

## 📁 Project Structure

```
Beauteous--bespoke/
├── config/                 # Configuration files
│   ├── __init__.py
│   └── playwright_config.py # Playwright settings
├── tests/                  # Test files
│   ├── __init__.py
│   ├── conftest.py        # Pytest fixtures
│   └── test_example.py    # Example tests
├── utils/                  # Utility functions
│   ├── __init__.py
│   └── browser_utils.py   # Browser helper functions
├── reports/               # Test reports (generated)
├── screenshots/           # Screenshots (generated)
├── videos/               # Video recordings (generated)
├── .env.example          # Environment variables template
├── .gitignore           # Git ignore rules
├── pytest.ini          # Pytest configuration
├── requirements.txt     # Python dependencies
├── run_tests.py        # Test runner script
└── README.md           # This file
```

## 🧪 Running Tests

### Using the Test Runner Script

```bash
# Run all tests
python run_tests.py

# Run specific test file
python run_tests.py tests/test_example.py

# Run tests with specific markers
python run_tests.py -m smoke

# Run in headless mode
python run_tests.py --headless

# Run with different browser
python run_tests.py -b firefox
```

### Using Pytest Directly

```bash
# Run all tests
pytest tests/

# Run with verbose output
pytest tests/ -v

# Run specific test
pytest tests/test_example.py::TestExampleWebsite::test_google_homepage

# Run with markers
pytest tests/ -m smoke

# Generate HTML report
pytest tests/ --html=reports/report.html
```

## 🎯 Test Markers

- `@pytest.mark.smoke` - Quick smoke tests
- `@pytest.mark.regression` - Regression tests
- `@pytest.mark.slow` - Slow-running tests
- `@pytest.mark.skip_headless` - Skip in headless mode

## 🔧 Configuration Options

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `HEADLESS` | Run browser in headless mode | `false` |
| `BROWSER` | Browser to use (chromium/firefox/webkit) | `chromium` |
| `SLOW_MO` | Delay between actions (ms) | `0` |
| `VIEWPORT_WIDTH` | Browser viewport width | `1280` |
| `VIEWPORT_HEIGHT` | Browser viewport height | `720` |
| `DEFAULT_TIMEOUT` | Default timeout (ms) | `30000` |
| `NAVIGATION_TIMEOUT` | Navigation timeout (ms) | `30000` |
| `SCREENSHOT_ON_FAILURE` | Take screenshot on test failure | `true` |
| `VIDEO_RECORDING` | Record videos of tests | `false` |
| `BASE_URL` | Base URL for your application | `https://example.com` |

### Browser Options

The framework supports all Playwright browsers:
- **Chromium** (Default) - Fast and reliable
- **Firefox** - Good for cross-browser testing
- **WebKit** - Safari engine for macOS testing

## 📝 Writing Tests

### Basic Test Structure

```python
import pytest
from playwright.sync_api import Page
from utils.browser_utils import BrowserUtils

class TestMyWebsite:
    def test_homepage(self, page: Page):
        # Navigate to page
        page.goto("https://example.com")
        
        # Interact with elements
        BrowserUtils.wait_and_click(page, "#login-button")
        BrowserUtils.wait_and_fill(page, "#username", "testuser")
        
        # Assertions
        assert page.title() == "Expected Title"
        
        # Take screenshot
        BrowserUtils.take_screenshot(page, "homepage_test")
```

### Available Utility Functions

```python
# Navigation and waiting
BrowserUtils.wait_for_page_load(page)
BrowserUtils.wait_and_click(page, selector)
BrowserUtils.wait_and_fill(page, selector, text)

# Element interaction
BrowserUtils.scroll_to_element(page, selector)
BrowserUtils.get_element_text(page, selector)
BrowserUtils.is_element_visible(page, selector)

# Screenshots and tabs
BrowserUtils.take_screenshot(page, name, full_page=True)
BrowserUtils.switch_to_new_tab(context, page)
```

## 📊 Test Reports

Test reports are automatically generated in the `reports/` directory:

- **HTML Report**: `reports/report.html` - Detailed test results with screenshots
- **Screenshots**: `screenshots/` - Automatic screenshots on failures
- **Videos**: `videos/` - Test execution videos (if enabled)

## 🐛 Debugging

### Running Tests in Debug Mode

```bash
# Run with visible browser
python run_tests.py --headed

# Add delays between actions
# Set SLOW_MO=1000 in .env file

# Enable video recording
# Set VIDEO_RECORDING=true in .env file
```

### Common Issues

1. **Browser not found**: Run `playwright install`
2. **Timeout errors**: Increase timeout values in `.env`
3. **Element not found**: Check selectors and wait conditions

## 🔄 CI/CD Integration

### GitHub Actions Example

```yaml
name: Playwright Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v3
    - uses: actions/setup-python@v3
      with:
        python-version: '3.8'
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
        playwright install
    - name: Run tests
      run: python run_tests.py --headless
```

## 📚 Additional Resources

- [Playwright Documentation](https://playwright.dev/python/)
- [Pytest Documentation](https://docs.pytest.org/)
- [Playwright Best Practices](https://playwright.dev/python/best-practices)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Ensure all tests pass
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

**Happy Testing! 🎭✨**
