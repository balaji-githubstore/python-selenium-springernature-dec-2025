# document.querySelector("page-builder-miaw-ui[deployment-dev-name='page_builder_miaw_ui']").shadowRoot.querySelector("button[data-testid='minimize-button']").click()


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


# don't use it for automation

# driver.execute_script("""  document.querySelector("page-builder-miaw-ui[deployment-dev-name='page_builder_miaw_ui']")
# .shadowRoot.querySelector("button[data-testid='minimize-button']").click() """)

shadow_ele1= driver.find_element(By.CSS_SELECTOR,"page-builder-miaw-ui[deployment-dev-name='page_builder_miaw_ui']").shadow_root
shadow_ele1.find_element(By.CSS_SELECTOR,"button[data-testid='minimize-button']").click()


time.sleep(5)

driver.quit()