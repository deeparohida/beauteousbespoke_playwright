#!/usr/bin/env python3
"""
Setup script for Playwright automation project
"""
import os
import subprocess
import sys
from pathlib import Path


def run_command(command, description):
    """Run a command and handle errors"""
    print(f"\n🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}")
        if e.stdout:
            print(f"STDOUT: {e.stdout}")
        if e.stderr:
            print(f"STDERR: {e.stderr}")
        return False


def create_env_file():
    """Create .env file from template if it doesn't exist"""
    if not Path('.env').exists():
        if Path('.env.example').exists():
            try:
                with open('.env.example', 'r') as src, open('.env', 'w') as dst:
                    dst.write(src.read())
                print("✅ Created .env file from template")
                return True
            except Exception as e:
                print(f"❌ Failed to create .env file: {e}")
                return False
        else:
            print("⚠️  .env.example not found, skipping .env creation")
            return True
    else:
        print("✅ .env file already exists")
        return True


def main():
    """Main setup function"""
    print("🎭 Playwright Automation Project Setup")
    print("=" * 50)
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        sys.exit(1)
    
    print(f"✅ Python {sys.version.split()[0]} detected")
    
    # Create necessary directories
    directories = ['reports', 'screenshots', 'videos']
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
    print(f"✅ Created directories: {', '.join(directories)}")
    
    # Create .env file
    if not create_env_file():
        print("⚠️  Continue without .env file? Some features may not work correctly.")
    
    # Install requirements
    if not run_command("pip install -r requirements.txt", "Installing Python dependencies"):
        print("❌ Failed to install dependencies. Please run 'pip install -r requirements.txt' manually")
        sys.exit(1)
    
    # Install Playwright browsers
    if not run_command("playwright install", "Installing Playwright browsers"):
        print("❌ Failed to install Playwright browsers. Please run 'playwright install' manually")
        sys.exit(1)
    
    # Run a quick test to verify setup
    print("\n🧪 Running setup verification test...")
    test_result = run_command("python -c \"from playwright.sync_api import sync_playwright; print('Playwright import successful')\"", 
                             "Verifying Playwright installation")
    
    if test_result:
        print("\n🎉 Setup completed successfully!")
        print("\n📋 Next steps:")
        print("1. Review and modify .env file for your settings")
        print("2. Run your first test: python run_tests.py tests/test_example.py")
        print("3. Check the generated report in reports/report.html")
        print("\n📚 For more information, see README.md")
    else:
        print("\n⚠️  Setup completed with warnings. Please check the error messages above.")


if __name__ == '__main__':
    main()
