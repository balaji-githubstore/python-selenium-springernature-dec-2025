import time

from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(20)

driver.get("https://www.facebook.com/")


ele=driver.find_element(By.ID,"email")
print(type(ele))
# ele.click()
#
# driver.find_element(By.ID,"email").send_keys("hello344334343434@gmail.com")
#
# driver.find_element(By.ID,"pass").send_keys("welcome2344")
#
# # click login
# driver.find_element(By.NAME,"login").click()
#
# driver.quit()
#
# time.sleep(3)

driver.find_element(By.XPATH,"//input[@title='Search for:']").send_keys("diskspace")
driver.find_element(By.XPATH,"//input[@title='Search for:']").send_keys(Keys.Enter)