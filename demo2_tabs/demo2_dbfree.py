from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(20)

# wait for page load to complete
driver.get("https://www.db4free.net/")

driver.find_element(By.PARTIAL_LINK_TEXT, "phpMyAdmin").click()

# switch driver to second tab
driver.switch_to.window(driver.window_handles[1])

driver.find_element(By.ID,"input_username").send_keys("admin")
driver.find_element(By.ID,"input_password").send_keys("admin123")
driver.find_element(By.ID,"input_go").click()

# get the error "Access denied for user." and print in console
# (//div[@class='alert alert-danger'])[3]
actual_error=driver.find_element(By.ID,"pma_errors").text
print(actual_error)

driver.close()

# switch the first tab
driver.switch_to.window(driver.window_handles[0])

print(driver.title)


print("code ran...")

