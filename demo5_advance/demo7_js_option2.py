import time
from typing import KeysView

from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


driver = webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(10)


driver.get("https://www.malaysiaairlines.com/us/en/home.html")

# click accept cookies
driver.find_element(By.XPATH,"//span[text()='Accept all cookies']").click()

# set from location - chennai
driver.find_element(By.XPATH,"//div[@id='book-flight']//input[@aria-label='From']").send_keys("chennai")
driver.find_element(By.XPATH,"(//div[text()='MAA'])[1]").click()

# set - to location - kuala lumpur

driver.find_element(By.XPATH,"//div[@id='book-flight']//input[@aria-label='To']").send_keys("kuala lumpur")
driver.find_element(By.XPATH,"(//div[text()='KUL'])[2]").click()

# approach 1 - not working
# driver.find_element(By.XPATH,"//div[@id='book-flight']//input[@name='dateDeparture']").send_keys("12 Dec 2025")

# approach 2- try automating calendar

# approach 3 - Option 2 - use javascript to bypass calendar

dep_date_web_element=driver.find_element(By.XPATH,"//div[@id='book-flight']//input[@name='dateDeparture']")
driver.execute_script(""" arguments[0].value='12 Dec 2025' """,dep_date_web_element)

ret_date_web_element=driver.find_element(By.XPATH,"//div[@id='book-flight']//input[@name='dateReturn']")
driver.execute_script(""" arguments[0].value='20 Dec 2025' """,ret_date_web_element)


# below - not requried
# driver.execute_script(""" document.querySelector('#email').value='dssd';
# document.querySelector('#email').value='dssd';document.querySelector('#email').value='dssd';
# document.querySelector('#email').value='dssd';document.querySelector('#email').value='dssd';
# document.querySelector('#email').value='dssd' """)
#
# ele1=driver.find_element(By.XPATH,"//*[@id='email1']")
# ele2=driver.find_element(By.XPATH,"//*[@id='email2']")
#
# driver.execute_script(""" arguments[0].value='dssd';arguments[1].click(); """,ele1,ele2)


time.sleep(8)

driver.quit()









