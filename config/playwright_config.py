"""
Playwright configuration for test automation
"""
import os
from playwright.sync_api import Playwright

class PlaywrightConfig:
    """Configuration class for Playwright settings"""
    
    # Browser settings
    HEADLESS = os.getenv('HEADLESS', 'false').lower() == 'true'
    BROWSER = os.getenv('BROWSER', 'chromium')  # chromium, firefox, webkit
    SLOW_MO = int(os.getenv('SLOW_MO', '0'))  # Delay in milliseconds
    
    # Viewport settings
    VIEWPORT_WIDTH = int(os.getenv('VIEWPORT_WIDTH', '1280'))
    VIEWPORT_HEIGHT = int(os.getenv('VIEWPORT_HEIGHT', '720'))
    
    # Timeouts (in milliseconds)
    DEFAULT_TIMEOUT = int(os.getenv('DEFAULT_TIMEOUT', '30000'))
    NAVIGATION_TIMEOUT = int(os.getenv('NAVIGATION_TIMEOUT', '30000'))
    
    # Screenshots and videos
    SCREENSHOT_ON_FAILURE = os.getenv('SCREENSHOT_ON_FAILURE', 'true').lower() == 'true'
    VIDEO_RECORDING = os.getenv('VIDEO_RECORDING', 'false').lower() == 'true'
    
    # Base URLs
    BASE_URL = os.getenv('BASE_URL', 'https://example.com')
    
    @classmethod
    def get_browser_options(cls):
        """Get browser launch options"""
        return {
            'headless': cls.HEADLESS,
            'slow_mo': cls.SLOW_MO,
            'args': [
                '--disable-web-security',
                '--disable-features=VizDisplayCompositor',
                '--no-sandbox',
                '--disable-dev-shm-usage'
            ]
        }
    
    @classmethod
    def get_context_options(cls):
        """Get browser context options"""
        options = {
            'viewport': {
                'width': cls.VIEWPORT_WIDTH,
                'height': cls.VIEWPORT_HEIGHT
            },
            'ignore_https_errors': True,
            'base_url': cls.BASE_URL
        }
        
        if cls.VIDEO_RECORDING:
            options['record_video_dir'] = 'videos/'
            
        return options
