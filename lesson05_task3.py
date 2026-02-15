from time import sleep
from selenium import webdriver
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.common.by import By

driver = webdriver.Firefox(
    service=FirefoxService
    (GeckoDriverManager().install())
)

driver.get('http://the-internet.herokuapp.com/inputs')
print("Страница открыта")

input_field = driver.find_element(By.TAG_NAME, "input")
input_field.send_keys("Sky")
print("Введено Sky")
sleep(1)

input_field.clear()
print("Отчищено")
sleep(1)

input_field.send_keys("Pro")
print("Введено Pro")
sleep(1)

driver.quit()
print("Finish")
