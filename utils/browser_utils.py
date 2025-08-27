"""
Browser utility functions for Playwright automation
"""
import os
import time
from datetime import datetime
from playwright.sync_api import Page, BrowserContext
from config.playwright_config import PlaywrightConfig


class BrowserUtils:
    """Utility class for common browser operations"""
    
    @staticmethod
    def take_screenshot(page: Page, name: str = None, full_page: bool = True):
        """
        Take a screenshot of the current page
        
        Args:
            page: Playwright page object
            name: Custom name for screenshot (optional)
            full_page: Whether to capture full page or just viewport
        """
        if not name:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            name = f"screenshot_{timestamp}"
        
        # Ensure screenshots directory exists
        os.makedirs("screenshots", exist_ok=True)
        
        screenshot_path = f"screenshots/{name}.png"
        page.screenshot(path=screenshot_path, full_page=full_page)
        print(f"Screenshot saved: {screenshot_path}")
        return screenshot_path
    
    @staticmethod
    def wait_for_page_load(page: Page, timeout: int = None):
        """
        Wait for page to load completely
        
        Args:
            page: Playwright page object
            timeout: Timeout in milliseconds
        """
        timeout = timeout or PlaywrightConfig.DEFAULT_TIMEOUT
        page.wait_for_load_state('networkidle', timeout=timeout)
    
    @staticmethod
    def scroll_to_element(page: Page, selector: str):
        """
        Scroll to a specific element
        
        Args:
            page: Playwright page object
            selector: CSS selector of the element
        """
        page.locator(selector).scroll_into_view_if_needed()
    
    @staticmethod
    def wait_and_click(page: Page, selector: str, timeout: int = None):
        """
        Wait for element and click it
        
        Args:
            page: Playwright page object
            selector: CSS selector of the element
            timeout: Timeout in milliseconds
        """
        timeout = timeout or PlaywrightConfig.DEFAULT_TIMEOUT
        element = page.locator(selector)
        element.wait_for(state="visible", timeout=timeout)
        element.click()
    
    @staticmethod
    def wait_and_fill(page: Page, selector: str, text: str, timeout: int = None):
        """
        Wait for input element and fill it with text
        
        Args:
            page: Playwright page object
            selector: CSS selector of the input element
            text: Text to fill
            timeout: Timeout in milliseconds
        """
        timeout = timeout or PlaywrightConfig.DEFAULT_TIMEOUT
        element = page.locator(selector)
        element.wait_for(state="visible", timeout=timeout)
        element.fill(text)
    
    @staticmethod
    def get_element_text(page: Page, selector: str, timeout: int = None) -> str:
        """
        Get text content of an element
        
        Args:
            page: Playwright page object
            selector: CSS selector of the element
            timeout: Timeout in milliseconds
            
        Returns:
            Text content of the element
        """
        timeout = timeout or PlaywrightConfig.DEFAULT_TIMEOUT
        element = page.locator(selector)
        element.wait_for(state="visible", timeout=timeout)
        return element.text_content()
    
    @staticmethod
    def is_element_visible(page: Page, selector: str, timeout: int = 5000) -> bool:
        """
        Check if element is visible
        
        Args:
            page: Playwright page object
            selector: CSS selector of the element
            timeout: Timeout in milliseconds
            
        Returns:
            True if element is visible, False otherwise
        """
        try:
            page.locator(selector).wait_for(state="visible", timeout=timeout)
            return True
        except:
            return False
    
    @staticmethod
    def switch_to_new_tab(context: BrowserContext, page: Page):
        """
        Switch to newly opened tab
        
        Args:
            context: Browser context
            page: Current page object
            
        Returns:
            New page object
        """
        # Wait for new page to open
        with context.expect_page() as new_page_info:
            pass
        new_page = new_page_info.value
        new_page.wait_for_load_state()
        return new_page
