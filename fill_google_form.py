"""
Fill Google Form with sample data using Selenium
This script opens the form and fills it with the provided data
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.keys import Keys
import time

FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLSdNV2pI7jglx3rWn0Prq4VQuFU-nZxim9zc_y9RpX35QGEpZg/viewform"

FORM_DATA = {
    "name": "Surendra Purohit",
    "email": "surendra.purohit@example.com",
    "address": "45, MG Road, Chennai, Tamil Nadu, India",
    "phone": "9123456780",
    "college": "XYZ Institute of Technology",
    "dept": "Information Technology",
    "option": "Option 1"
}

def fill_form():
    """Fill the Google Form with data"""
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)
    
    try:
        print(f"🔗 Opening form: {FORM_URL}")
        driver.get(FORM_URL)
        time.sleep(3)
        
        print("\n📋 Analyzing form structure...")
        print("-" * 60)
        
        # Find the form container - Google Forms uses specific div structures
        # Look for divs with role="textbox" or input elements inside divs
        
        # Method 1: Find all input elements
        inputs = driver.find_elements(By.TAG_NAME, "input")
        print(f"Total input elements: {len(inputs)}")
        
        # Method 2: Find all textareas
        textareas = driver.find_elements(By.TAG_NAME, "textarea")
        print(f"Total textarea elements: {len(textareas)}")
        
        # Method 3: Look for elements with role="textbox" or contenteditable
        divs_textbox = driver.find_elements(By.XPATH, "//div[@role='textbox']")
        print(f"Divs with role='textbox': {len(divs_textbox)}")
        
        # Method 4: Look for contenteditable divs
        editable_divs = driver.find_elements(By.XPATH, "//div[@contenteditable='true']")
        print(f"Contenteditable divs: {len(editable_divs)}")
        
        # Prepare values in order
        values = [
            FORM_DATA["name"],
            FORM_DATA["email"],
            FORM_DATA["address"],
            FORM_DATA["phone"],
            FORM_DATA["college"],
            FORM_DATA["dept"],
        ]
        
        filled_count = 0
        
        # Try filling with textareas first
        print("\n\n🔄 Attempting to fill form fields...")
        print("-" * 60)
        
        if len(textareas) >= len(values):
            print(f"Found {len(textareas)} textareas - attempting to fill...")
            for idx, textarea in enumerate(textareas[:len(values)]):
                try:
                    print(f"\n✏️  Filling textarea {idx + 1}...")
                    textarea.click()
                    time.sleep(0.3)
                    textarea.clear()
                    textarea.send_keys(values[idx])
                    time.sleep(0.5)
                    filled_count += 1
                    print(f"    ✅ Filled with: {values[idx]}")
                except Exception as e:
                    print(f"    ❌ Failed: {str(e)}")
        
        # Try filling with role="textbox" divs
        elif len(divs_textbox) >= len(values):
            print(f"Found {len(divs_textbox)} textbox divs - attempting to fill...")
            for idx, div in enumerate(divs_textbox[:len(values)]):
                try:
                    print(f"\n✏️  Filling textbox {idx + 1}...")
                    div.click()
                    time.sleep(0.3)
                    div.send_keys(values[idx])
                    time.sleep(0.5)
                    filled_count += 1
                    print(f"    ✅ Filled with: {values[idx]}")
                except Exception as e:
                    print(f"    ❌ Failed: {str(e)}")
        
        # Try filling with contenteditable divs
        elif len(editable_divs) >= len(values):
            print(f"Found {len(editable_divs)} editable divs - attempting to fill...")
            for idx, div in enumerate(editable_divs[:len(values)]):
                try:
                    print(f"\n✏️  Filling editable div {idx + 1}...")
                    div.click()
                    time.sleep(0.3)
                    # Clear existing content
                    div.send_keys(Keys.CONTROL + "a")
                    div.send_keys(values[idx])
                    time.sleep(0.5)
                    filled_count += 1
                    print(f"    ✅ Filled with: {values[idx]}")
                except Exception as e:
                    print(f"    ❌ Failed: {str(e)}")
        else:
            print("❌ Could not find sufficient fillable fields")
            print(f"   Found: {len(inputs)} inputs, {len(textareas)} textareas, {len(divs_textbox)} textboxes")
        
        print(f"\n{'='*60}")
        print(f"✅ Filled {filled_count} fields successfully!")
        print(f"{'='*60}")
        
        # Keep browser open for user to see and verify
        print("\n⏳ Form is ready in your browser. Please:")
        print("   1. Verify the filled data")
        print("   2. Fill any remaining fields manually")
        print("   3. Click the Submit button")
        print("\n💡 Press Enter in this terminal to close the browser...")
        input()
            
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        print("💡 Press Enter in this terminal to close the browser...")
        input()
    finally:
        driver.quit()
        print("Browser closed.")

if __name__ == "__main__":
    print("="*60)
    print("🚀 Google Form Auto-Filler")
    print("="*60)
    fill_form()
