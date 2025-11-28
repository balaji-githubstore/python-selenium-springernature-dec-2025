import time


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.chrome.service import Service

# set the driver path - in case if not downloaded automatically based on platform, browser, browserversion
service_obj=Service(executable_path=r"C:\Users\HI\Downloads\chromedriver-win64\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service_obj)
driver.maximize_window()
driver.implicitly_wait(20)

driver.get("https://www.facebook.com/")



# click on create new account
driver.find_element(By.LINK_TEXT,"Create new account").click()

# enter firstname as john
driver.find_element(By.NAME,"firstname").send_keys("john")
# enter lastname as wick
driver.find_element(By.NAME,"lastname").send_keys("wick")


# 20 Dec 2000
select_day=Select(driver.find_element(By.ID,"day"))
select_day.select_by_visible_text("20")

# Select Dec
select_month=Select(driver.find_element(By.ID,"month"))
select_month.select_by_visible_text("Dec")

# select 2000
select_year=Select(driver.find_element(By.XPATH,"//select[@title='Year']"))
select_year.select_by_visible_text("2000")

# click on custom radio button
driver.find_element(By.XPATH,"//input[@value='-1']").click()

time.sleep(5)

driver.quit()