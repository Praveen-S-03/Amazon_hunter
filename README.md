# Amazon_hunter - 🛒 Amazon Product Scraper (Selenium – Python)
This project is a Selenium-based Amazon India web scraper that automates product searches across multiple categories and extracts structured product data such as product name, price, and rating.
The script simulates real user behavior using a Chrome browser, handles pop-ups gracefully, dynamically loads search results, and exports the collected data into JSON and CSV formats for further analysis.

It is suitable for:
```
E-commerce data analysis
Market research
Price comparison studies
Web scraping practice using Selenium
```

## 📖 Overview

This project is a Python-based web scraping automation tool built using Selenium WebDriver.
It scrapes product information from Amazon India for multiple product categories and saves the data in both JSON and CSV formats.

The scraper collects:
```
Product Category
Product Name
Price
Rating
```
## 🚀 Features

* Automated browser control using Selenium
* Handles Amazon pop-ups automatically
* Searches multiple product categories sequentially
* Scrolls pages to load additional results
* Extracts structured product data
* Saves output in JSON and CSV
* Easily extendable for more fields or categories

## 🧰 Technologies Used
```
Python
Selenium
Chrome WebDriver
Pandas
JSON
```
## 📦 Product Categories Scraped

The script currently scrapes the following categories:
```
Shampoo
Soap
Toothpaste
ToothBrush
Deodorant
Moisturizers
Facewash
Hair Oil
Sunscreens
Speakers
Watches
Computer Accessories
Headphones
LED Lights
Diapers
Wipes
Feeding Bottles
Baby Lotions
Gift Sets
```
You can easily add or remove categories from the product_list.

## ⚙️ Installation & Setup
 
1️⃣ Install Required Libraries
```
pip install selenium pandas
``` 
2️⃣ Download ChromeDriver

* Ensure Google Chrome is installed
* Download the matching ChromeDriver
* Add it to your system PATH or place it in the project directory

## ▶️ How to Run the Script
```
python main.py
```
Once executed:

* Chrome will open automatically
* Products will be searched one by one
* Data will be scraped and saved locally

## 📁 Output Files

After successful execution, two files are generated:
```
products.json → Structured JSON data
products.csv → Tabular CSV data (Excel-friendly)
```
##🧠 How the Script Works
```
Opens Amazon India homepage
Handles any login or location pop-ups
Searches each product keyword
Scrolls the page to load results
Extracts product name, price, and rating
Stores results in a Python list
Exports data to JSON and CSV
```

## ⚠️ Important Notes

* Amazon frequently changes its HTML structure — selectors may need updates
* Excessive scraping may trigger bot detection
* For large-scale scraping, consider:
  * Random delays
  * Rotating user agents
  * Proxy usage
  *Headless mode


## 🔧 Possible Enhancements
```
Add brand filtering
Extract number of reviews
Handle pagination instead of scrolling
Use headless mode for faster scraping
Integrate proxy rotation
Store data in a database
```
## 📜 Disclaimer

+ This project is intended for educational purposes only.
+ Scraping Amazon may violate their Terms of Service.
+ Use responsibly and at your own risk.
