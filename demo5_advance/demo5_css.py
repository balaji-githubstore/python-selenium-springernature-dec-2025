import time

from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(20)

driver.get("https://www.facebook.com/")


driver.find_element(By.CSS_SELECTOR,"#email").send_keys("hello344334343434@gmail.com")

driver.find_element(By.CSS_SELECTOR,"#pass").send_keys("welcome2344")

driver.find_element(By.CSS_SELECTOR,"button[name='login']").click()

driver.quit()

time.sleep(3)

