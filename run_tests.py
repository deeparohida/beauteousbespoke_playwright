#!/usr/bin/env python3
"""
Test runner script for Playwright automation tests
"""
import os
import sys
import subprocess
from pathlib import Path


def run_tests(test_path=None, markers=None, headless=None, browser=None):
    """
    Run Playwright tests with optional parameters
    
    Args:
        test_path: Specific test file or directory to run
        markers: Pytest markers to filter tests (e.g., 'smoke', 'regression')
        headless: Run in headless mode (True/False)
        browser: Browser to use ('chromium', 'firefox', 'webkit')
    """
    # Set environment variables if provided
    if headless is not None:
        os.environ['HEADLESS'] = str(headless).lower()
    
    if browser:
        os.environ['BROWSER'] = browser
    
    # Build pytest command
    cmd = ['python', '-m', 'pytest']
    
    # Add test path if specified
    if test_path:
        cmd.append(test_path)
    else:
        cmd.append('tests/')
    
    # Add markers if specified
    if markers:
        cmd.extend(['-m', markers])
    
    # Add verbose output
    cmd.append('-v')
    
    # Add HTML report
    cmd.extend(['--html=reports/report.html', '--self-contained-html'])
    
    print(f"Running command: {' '.join(cmd)}")
    print(f"Browser: {os.getenv('BROWSER', 'chromium')}")
    print(f"Headless: {os.getenv('HEADLESS', 'false')}")
    print("-" * 50)
    
    # Run the tests
    result = subprocess.run(cmd)
    return result.returncode


def main():
    """Main function to handle command line arguments"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Run Playwright automation tests')
    parser.add_argument('test_path', nargs='?', help='Specific test file or directory to run')
    parser.add_argument('-m', '--markers', help='Pytest markers to filter tests (smoke, regression, etc.)')
    parser.add_argument('--headless', action='store_true', help='Run tests in headless mode')
    parser.add_argument('--headed', action='store_true', help='Run tests in headed mode')
    parser.add_argument('-b', '--browser', choices=['chromium', 'firefox', 'webkit'], 
                       help='Browser to use for tests')
    
    args = parser.parse_args()
    
    # Handle headless argument
    headless = None
    if args.headless:
        headless = True
    elif args.headed:
        headless = False
    
    # Create reports directory if it doesn't exist
    Path('reports').mkdir(exist_ok=True)
    
    # Run tests
    exit_code = run_tests(
        test_path=args.test_path,
        markers=args.markers,
        headless=headless,
        browser=args.browser
    )
    
    sys.exit(exit_code)


if __name__ == '__main__':
    main()
