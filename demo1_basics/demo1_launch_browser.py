import time

from selenium import webdriver
# launch browser
driver=webdriver.Chrome()
driver1=webdriver.Chrome()

driver.get("https://www.facebook.com/")

driver1.get("https://www.google.com/")


print(driver.title)

print(driver1.title)

driver1.quit()

print(driver.current_url)

# get page_source and print
print(driver.page_source)

time.sleep(5)