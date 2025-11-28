import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from demo5_advance.demo2_actions import action

driver = webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(10)


driver.get("https://online-video-cutter.com")


action=webdriver.ActionChains(driver)
# mousehover on pdf //span[text()='PDF']
# mousehover on convert to pdf //span[text()='Convert to PDF']
action.move_to_element(driver.find_element(By.XPATH,"//span[text()='PDF']")).perform()
action.move_to_element(driver.find_element(By.XPATH,"//span[text()='Convert to PDF']")).perform()

driver.find_element(By.XPATH,"//span[text()='Word to PDF']").click()