from selenium import webdriver
from selenium.webdriver.chrome.service import Service
import time

def main():
    url = "https://research.com/scientists-rankings/computer-science"
    webdriver_path = "/usr/local/bin/chromedriver"

    service = Service(executable_path = webdriver_path)

    driver = webdriver.Chrome(service = service)
    driver.get(url)
    
    return

if __name__ == "__main__":
    main()