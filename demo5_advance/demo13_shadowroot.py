# document.querySelector("page-builder-miaw-ui[deployment-dev-name='page_builder_miaw_ui']").shadowRoot.querySelector("button[data-testid='minimize-button']").click()


import time


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.shadowroot import ShadowRoot
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(20)

# wait for page load to complete
driver.get("https://www.royalcaribbean.com/account/signin")

# document.querySelector("global-login").shadowRoot.querySelector("sign-in-form").shadowRoot.querySelector("a[aria-label='Create an account']")

shadow_ele1= driver.find_element(By.CSS_SELECTOR,"global-login").shadow_root
shadow_ele2= shadow_ele1.find_element(By.CSS_SELECTOR,"sign-in-form").shadow_root
shadow_ele2.find_element(By.CSS_SELECTOR,"a[aria-label='Create an account']").click()

# automate firstname
# automate lastname
# month - january
# day - 20
# year - 2000
time.sleep(5)

driver.quit()