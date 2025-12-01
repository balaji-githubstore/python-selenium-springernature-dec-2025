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

# set from location - chennai
driver.find_element(By.XPATH,"//div[@id='book-flight']//input[@aria-label='From']").send_keys("chennai")
driver.find_element(By.XPATH,"(//div[text()='MAA'])[1]").click()

# set - to location - kuala lumpur

driver.find_element(By.XPATH,"//div[@id='book-flight']//input[@aria-label='To']").send_keys("kuala lumpur")
driver.find_element(By.XPATH,"(//div[text()='KUL'])[2]").click()

# approach 1 - not working
# driver.find_element(By.XPATH,"//div[@id='book-flight']//input[@name='dateDeparture']").send_keys("12 Dec 2025")

# approach 2- try automating calendar

# approach 3 - Option 1 - use javascript to bypass calendar

driver.execute_script(""" document.querySelector("input[name='dateDeparture']").value='12 Dec 2025' """)


driver.execute_script(""" document.querySelector("input[name='dateReturn']").value='20 Dec 2025' """)

time.sleep(8)

driver.quit()