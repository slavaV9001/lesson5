from time import sleep
from selenium import webdriver
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.common.by import By

driver = webdriver.Firefox(
    service=FirefoxService
    (GeckoDriverManager().install())
)

driver.get('http://the-internet.herokuapp.com/login')
print("Страница открыта")
sleep(1)

driver.find_element(By.ID, "username").send_keys("tomsmith")
print("введен логин 'tomsmith' ")
sleep(1)

driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
print("введен пароль 'SuperSecretPassword!' ")
sleep(1)

driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
sleep(1)

flash_message = driver.find_element(By.ID, "flash").text
print(f"Текст успешного уведомления: {flash_message.strip()}")
sleep(1)

driver.quit()
print("Finish")
