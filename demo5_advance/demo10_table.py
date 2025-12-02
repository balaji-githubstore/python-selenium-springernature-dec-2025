import time

from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(20)

driver.get("https://datatables.net/extensions/select/examples/checkbox/checkbox.html")

# for loop for page
terminate_loop=False

for page in range(0,6):
    list_webelements=driver.find_elements(By.XPATH,"//table[@id='example']/tbody/tr")

    for i in range(1,len(list_webelements)):
        actual_name1 = driver.find_element(By.XPATH, f"//table[@id='example']/tbody/tr[{i}]/td[2]").text
        print(actual_name1)
        if actual_name1=="Michelle House":
            driver.find_element(By.XPATH, f"//table[@id='example']/tbody/tr[{i}]/td[1]").click()
            terminate_loop=True

    if terminate_loop:
        break

    driver.find_element(By.XPATH,"//button[@aria-label='Next']").click()



time.sleep(8)

driver.quit()
