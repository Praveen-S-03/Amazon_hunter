from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time
import json
import pandas

# Initialize list for storing products
final_product_list = []
product_list = ["Shampoo","Soap","Toothpaste","ToothBrush","Deodorant","Moisturizers","Facewash","hair oil","Sunscreens",
                "speakers", "watches","computer accessories", "headphones", "LED lights",
                "Diapers", "wipes", "feeding bottles", "baby lotions", "gift sets"]

# Start Chrome browser
url = "https://www.amazon.in/"
c_o = webdriver.ChromeOptions()
c_o.add_experimental_option("detach", True)
c_o.add_argument("--start-maximized")
driver = webdriver.Chrome(options=c_o)
driver.get(url)

time.sleep(2)
#try block
try:
    continue_bar = driver.find_element(By.CLASS_NAME,value="a-button-text")
    continue_bar.click()
except Exception:
    pass   # Popup not found — continue normally

wait = WebDriverWait(driver, 3)

search_bar = wait.until(
    EC.presence_of_element_located((By.ID, "twotabsearchtextbox"))
)

# Search for "Shampoo"
for product in product_list:
    search_bar = driver.find_element(By.ID, "twotabsearchtextbox")
    search_bar.clear()
    search_bar.send_keys(product)
    search_bar.send_keys(Keys.ENTER)
    time.sleep(3)
    # Scroll to load more results (optional)
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(2)
    product_name_list = driver.find_elements(By.CSS_SELECTOR, "h2.a-size-base-plus.a-spacing-none.a-color-base.a-text-normal")
    price_list = driver.find_elements(By.CSS_SELECTOR, "span.a-price-whole")
    rating_list = driver.find_elements(By.CSS_SELECTOR, "span.a-size-small.a-size-small.a-color-base")

    for product_name, price, rating in zip(product_name_list, price_list, rating_list):
        final_product_list.append({
            "Product Category":product,
            "Product Name": product_name.text,
            "Price": price.text,
            "Rating": rating.text
        })
    print(f"Successfully Scarped for {product}")

driver.close()
print("Scraping Completed")
with open("products.json", "w",) as datafile:
    json.dump(final_product_list, datafile, indent=4)
print("File saved as products.json")
df = pandas.DataFrame(final_product_list)
df.to_csv("products.csv")
print("File saved as products.csv")
