import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(10)


driver.get("https://online-video-cutter.com")


# mousehover on audio
action=webdriver.ActionChains(driver)
action.move_to_element(driver.find_element(By.XPATH,"//span[text()='Audio']")).perform()


driver.find_element(By.XPATH,"//span[text()='Change Speed']").click()