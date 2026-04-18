"""
Extract Google Form field entry IDs so we can prefill the form correctly
"""
import re
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time
import json

FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLSdNV2pI7jglx3rWn0Prq4VQuFU-nZxim9zc_y9RpX35QGEpZg/viewform"

def extract_form_fields():
    """Extract all form fields and their entry IDs"""
    driver = webdriver.Chrome()
    try:
        driver.get(FORM_URL)
        time.sleep(3)
        
        # Get page source to find entry IDs
        page_source = driver.page_source
        
        # Find all entry IDs in the form
        entry_pattern = r'name="entry\.(\d+)"'
        entries = re.findall(entry_pattern, page_source)
        
        print(f"\n✅ Found {len(entries)} form fields with entry IDs:")
        print("-" * 50)
        
        # Try to match each entry with a field label
        fields = driver.find_elements(By.CLASS_NAME, "M7eMe")  # Google Forms field class
        
        field_mapping = {}
        for i, entry_id in enumerate(entries):
            try:
                # Try to find the label for this entry
                label_elem = driver.find_element(By.XPATH, f"//div[contains(@data-item-id, '{entry_id}')]//div[@class='M7eMe']")
                label = label_elem.text if label_elem else f"Field {i+1}"
            except:
                label = f"Field {i+1}"
            
            field_mapping[label] = entry_id
            print(f"{i+1}. {label}")
            print(f"   Entry ID: entry.{entry_id}")
            print()
        
        # Save to JSON file
        with open('form_fields.json', 'w') as f:
            json.dump(field_mapping, f, indent=2)
        
        print("-" * 50)
        print("✅ Saved to form_fields.json")
        
        return field_mapping
        
    finally:
        driver.quit()

if __name__ == "__main__":
    extract_form_fields()
