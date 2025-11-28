import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(20)


driver.get("https://netbanking.hdfcbank.com/netbanking/IpinResetUsingOTP.htm")

# click on go
driver.find_element(By.XPATH,"//img[@alt='Go']").click()


# wait for alert present
wait=WebDriverWait(driver,30)
wait.until(expected_conditions.alert_is_present())


actual_alert_text=driver.switch_to.alert.text
print(actual_alert_text)


driver.switch_to.alert.accept()

# will start at 11:25 AM IST













time.sleep(5)

driver.quit()