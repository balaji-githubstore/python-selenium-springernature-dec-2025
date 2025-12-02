import time

from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(20)

driver.get("https://datatables.net/extensions/select/examples/checkbox/checkbox.html")


# click on checkbox when name match with Brenden Wagner
for i in range(1,11):
    actual_name1 = driver.find_element(By.XPATH, f"//table[@id='example']/tbody/tr[{i}]/td[2]").text
    print(actual_name1)
    if actual_name1=="Brenden Wagner":
        driver.find_element(By.XPATH, f"//table[@id='example']/tbody/tr[{i}]/td[1]").click()
        break





