import time


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(20)

# wait for page load to complete
driver.get("https://www.salesforce.com/in/form/signup/sales-ee/")


# //input[@name='UserEmail']/following::div[@class='checkbox-ui']
driver.find_element(By.XPATH,"(//div[@class='checkbox-ui'])[2]").click()