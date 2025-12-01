import time
from typing import KeysView

from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


# any pre-setting to browser use ChromeOptions, EdgeOptions, FirefoxOptions 
opt=webdriver.ChromeOptions()
opt.add_argument("start-maximized")
opt.add_argument("--disable-notifications")

opt.add_experimental_option("prefs",{"download.default_directory":"D:\\Balaji"})

# opt.add_experimental_option("mobileEmulation",{"deviceName":"Nexus 5"})

driver = webdriver.Chrome(options=opt)
# driver.maximize_window()
driver.implicitly_wait(10)


driver.get("https://www.malaysiaairlines.com/us/en/home.html")

# click accept cookies
driver.find_element(By.XPATH,"//span[text()='Accept all cookies']").click()

print(driver.title)

time.sleep(8)

driver.quit()









