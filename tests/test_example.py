"""
Example Playwright tests to demonstrate functionality
"""
import pytest
from playwright.sync_api import Page
from utils.browser_utils import BrowserUtils


class TestExampleWebsite:
    """Example test class for website automation"""
    
    @pytest.mark.smoke
    def test_google_homepage(self, page: Page):
        """Test Google homepage loads and search works"""
        # Navigate to Google
        page.goto("https://www.google.com")
        
        # Verify page title
        assert "Google" in page.title()
        
        # Find search box and enter search term
        search_box = page.locator('textarea[name="q"]')
        search_box.fill("Playwright automation")
        
        # Press Enter to search
        search_box.press("Enter")
        
        # Wait for results to load
        page.wait_for_selector("#search")
        
        # Verify search results are displayed
        results = page.locator("#search")
        assert results.is_visible()
        
        # Take a screenshot of the results
        BrowserUtils.take_screenshot(page, "google_search_results")
    
    def test_example_form_interaction(self, page: Page):
        """Test form interactions on a demo website"""
        # Navigate to a form demo site
        page.goto("https://demoqa.com/text-box")
        
        # Fill out the form
        BrowserUtils.wait_and_fill(page, "#userName", "John Doe")
        BrowserUtils.wait_and_fill(page, "#userEmail", "john.doe@example.com")
        BrowserUtils.wait_and_fill(page, "#currentAddress", "123 Main Street")
        BrowserUtils.wait_and_fill(page, "#permanentAddress", "456 Oak Avenue")
        
        # Submit the form
        BrowserUtils.wait_and_click(page, "#submit")
        
        # Verify output is displayed
        output = page.locator("#output")
        assert output.is_visible()
        
        # Take screenshot of the form result
        BrowserUtils.take_screenshot(page, "form_submission_result")
    
    @pytest.mark.slow
    def test_navigation_and_interaction(self, page: Page):
        """Test navigation between pages and interactions"""
        # Start with a demo site
        page.goto("https://playwright.dev")
        
        # Click on "Get Started" link
        get_started_link = page.locator('text="Get started"').first
        if get_started_link.is_visible():
            get_started_link.click()
            
            # Wait for navigation
            BrowserUtils.wait_for_page_load(page)
            
            # Verify we're on the docs page
            assert "installation" in page.url().lower() or "intro" in page.url().lower()
        
        # Take a screenshot
        BrowserUtils.take_screenshot(page, "playwright_docs_page")
    
    def test_element_visibility_check(self, page: Page):
        """Test checking element visibility"""
        page.goto("https://example.com")
        
        # Check if main heading is visible
        heading_visible = BrowserUtils.is_element_visible(page, "h1")
        assert heading_visible, "Main heading should be visible"
        
        # Get text content of the heading
        heading_text = BrowserUtils.get_element_text(page, "h1")
        assert len(heading_text) > 0, "Heading should have text content"
        
        print(f"Page heading: {heading_text}")


class TestAdvancedFeatures:
    """Advanced Playwright testing features"""
    
    def test_multiple_tabs(self, context, page: Page):
        """Test handling multiple browser tabs"""
        # Start with one page
        page.goto("https://example.com")
        
        # Open a new tab by clicking a link that opens in new tab
        # For demo purposes, we'll create a new page manually
        new_page = context.new_page()
        new_page.goto("https://httpbin.org/get")
        
        # Verify both pages are accessible
        assert "Example Domain" in page.title()
        assert "httpbin" in new_page.url()
        
        # Close the new tab
        new_page.close()
    
    @pytest.mark.skip_headless
    def test_file_download(self, page: Page):
        """Test file download functionality"""
        page.goto("https://file-examples.com/index.php/sample-documents-download/sample-pdf-download/")
        
        # Find a download link
        download_link = page.locator('a[href*=".pdf"]').first
        
        if download_link.is_visible():
            # Start waiting for download before clicking
            with page.expect_download() as download_info:
                download_link.click()
            
            download = download_info.value
            
            # Verify download
            assert download.suggested_filename.endswith('.pdf')
            print(f"Downloaded file: {download.suggested_filename}")
    
    def test_mobile_viewport(self, context, browser):
        """Test mobile viewport simulation"""
        # Create a mobile context
        mobile_context = browser.new_context(
            viewport={'width': 375, 'height': 667},
            user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 14_7_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.1.2 Mobile/15E148 Safari/604.1'
        )
        
        mobile_page = mobile_context.new_page()
        mobile_page.goto("https://example.com")
        
        # Take screenshot in mobile view
        BrowserUtils.take_screenshot(mobile_page, "mobile_view")
        
        mobile_context.close()
