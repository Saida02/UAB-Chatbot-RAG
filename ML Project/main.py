import requests
from bs4 import BeautifulSoup
import os
import time
from urllib.parse import urljoin

# Base URL of the website
BASE_URL = "https://www.uab.edu/students/health/insurance-requirements/student-health-insurance-plan"
OUTPUT_DIR = "output"
PDF_DIR = os.path.join(OUTPUT_DIR, "pdfs")

# Create output directories if they don't exist
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(PDF_DIR, exist_ok=True)

# Set to track visited URLs
visited_urls = set()

def download_pdf(pdf_url):
    try:
        response = requests.get(pdf_url)
        if response.status_code == 200:
            pdf_name = os.path.join(PDF_DIR, pdf_url.split('/')[-1])
            with open(pdf_name, 'wb') as f:
                f.write(response.content)
            print(f"Downloaded PDF: {pdf_name}")
    except Exception as e:
        print(f"Failed to download PDF {pdf_url}: {e}")

def scrape_page(url):
    # Avoid revisiting URLs
    if url in visited_urls:
        return
    visited_urls.add(url)

    try:
        response = requests.get(url)
        if response.status_code == 200:
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extract text and save to a file
            page_text = soup.get_text(separator='\n', strip=True)
            filename = os.path.join(OUTPUT_DIR, url.split('/')[-1] + '.txt')
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(page_text)
            print(f"Saved text from {url} to {filename}")

            # Find all links on the page
            links = soup.find_all('a', href=True)
            for link in soup.find_all('a', href=True):
                # print(link)
                if "uab.edu" in link["href"]:
                    link_url = urljoin(url, link['href'])
                    
                    # Check if it's a PDF link
                    if link_url.lower().endswith('.pdf'):
                        download_pdf(link_url)
                    else:
                        scrape_page(link_url)  # Recursive call to scrape the linked page
            
    except Exception as e:
        print(f"Failed to scrape {url}: {e}")

def main():
    scrape_page(BASE_URL)
    print("Scraping completed.")

if __name__ == "__main__":
    main()