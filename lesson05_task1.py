from time import sleep
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

driver = webdriver.Chrome(
    service=ChromeService
    (ChromeDriverManager().install())
)

driver.get('http://uitestingplayground.com/classattr')
button = driver.find_element(By.CSS_SELECTOR, ".btn-primary")

button.click()
print("Синяя кнопка успешно нажата!")

sleep(1)

alert = driver.switch_to.alert
alert.accept()
sleep(1)

driver.quit()
