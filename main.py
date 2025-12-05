from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time
import csv
from datetime import datetime

# SETUP 
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
# Anti-Detection Settings
options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36")
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option('useAutomationExtension', False)

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# THE TARGET LIST (insert multiple products) 
# Don't forget to use comma (,) to seprate links.
products_to_track = [
    "https://www.amazon.in/dp/B0FQFYYPZF",  
    "https://www.amazon.in/dp/B0FQG1K1FM",  
    "https://www.amazon.in/dp/B0FQFJGP8S"
]        

# THE LOOP 
for url in products_to_track:
    driver.get(url)
    time.sleep(10)
    
    try:
        # Title
        title = driver.find_element(By.ID, "productTitle").text.strip()
        
        # Price
        try:
            price_element = driver.find_element(By.CSS_SELECTOR, "span.a-price span.a-offscreen")
            price = price_element.get_attribute("textContent")
        except:
            price = "NA" 

        # Time
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        print(f"Found: {title[:30]}... | Price: {price}") 

        # SAVE TO CSV
        with open("price_history.csv", mode='a', newline='', encoding='utf-8-sig') as file:
            writer = csv.writer(file)
            
            
            if file.tell() == 0:
                writer.writerow(["Date", "Product Name", "Price", "Link"])
            
            
            writer.writerow([now, title, price, url])

    except Exception as e:
        print(f"Error with link: {url} \nReason: {e}")

print("All products checked! Mission Complete.")
driver.quit()