import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

import requests
from bs4 import BeautifulSoup

# Define Chrome options
chrome_options = Options()
chrome_options.add_argument("--headless")
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("log-level=3")
# Add more options here if needed


# Initialize Chrome WebDriver
# driver = webdriver.Chrome(options=chrome_options)
# driver.get("https://www.uab.edu/home/")

# html = driver.page_source
# driver.quit()

res = requests.get("https://www.uab.edu/home/")

# print(res.text)

html = res.text

soup = BeautifulSoup(html, "html.parser")

p = soup.find_all('div')

for para in p:
    print(para.text)

links = soup.find_all('a', href=True)

for link in links:
    print(link['href'])
    open(f"./output/")
    # print(link.get('href'))