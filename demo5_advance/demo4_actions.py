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


action=webdriver.ActionChains(driver)

(action.move_to_element(driver.find_element(By.NAME,"q")).click()
 .key_down(Keys.SHIFT).send_keys("python").key_up(Keys.SHIFT).pause(1)
 .send_keys(Keys.ARROW_DOWN).send_keys(Keys.ARROW_DOWN).send_keys(Keys.ARROW_DOWN).pause(1).send_keys(Keys.ENTER).perform())


time.sleep(5)

driver.quit()