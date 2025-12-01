import time
from typing import KeysView

from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


driver = webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(10)


driver.get("https://www.malaysiaairlines.com/us/en/home.html")

# click accept cookies
driver.find_element(By.XPATH,"//span[text()='Accept all cookies']").click()

time.sleep(8)

driver.quit()









