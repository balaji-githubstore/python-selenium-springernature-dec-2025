import time


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(20)

# wait for page load to complete
driver.get("https://www.medibuddy.in/")

# find_element - checks for presence of locator in 0.5s/500ms
driver.find_element(By.LINK_TEXT,"Login").click()

# find_element - checks for presence of locator in 0.5s/500ms
driver.find_element(By.XPATH,"//div[text()='I have a Corporate Account']").click()

driver.find_element(By.LINK_TEXT,"Login").click()

