from selenium import webdriver
from selenium.webdriver.common.by import By

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com/")

time.sleep(1)
username = driver.find_element(By.ID, "user-name")
username.send_keys("standard_user")
time.sleep(1)
password = driver.find_element(By.NAME, "password")
password.send_keys("secret_sauce")
time.sleep(1)
login_btn = driver.find_element(By.CSS_SELECTOR, "input#login-button")
login_btn.click()

time.sleep(1)
driver.quit()

# Test two
driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com/")

time.sleep(1)
username = driver.find_element(By.ID, "user-name")
username.send_keys("locked_out_user")
time.sleep(1)
password = driver.find_element(By.NAME, "password")
password.send_keys("secret_sauce")
time.sleep(1)
login_btn = driver.find_element(By.CSS_SELECTOR, "input#login-button")
login_btn.click()

time.sleep(1)
driver.quit()
#homework:  problem_user, performance_glitch_user, error_user,visual_user

#problem_user
driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com/")

time.sleep(1)
username = driver.find_element(By.ID, "user-name")
username.send_keys("problem_user")
time.sleep(1)
password = driver.find_element(By.NAME, "password")
password.send_keys("secret_sauce")
time.sleep(1)
login_btn = driver.find_element(By.CSS_SELECTOR, "input#login-button")
login_btn.click()
time.sleep(1)
driver.quit()

#performance_glitch_user
driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com/")

time.sleep(1)
username = driver.find_element(By.ID, "user-name")
username.send_keys("performance_glitch_user")
time.sleep(1)
password = driver.find_element(By.NAME, "password")
password.send_keys("secret_sauce")
time.sleep(1)
login_btn = driver.find_element(By.CSS_SELECTOR, "input#login-button")
login_btn.click()
time.sleep(1)
driver.quit()


#error_user
driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com/")

time.sleep(1)
username = driver.find_element(By.ID, "user-name")
username.send_keys("error_user")
time.sleep(1)
password = driver.find_element(By.NAME, "password")
password.send_keys("secret_sauce")
time.sleep(1)
login_btn = driver.find_element(By.CSS_SELECTOR, "input#login-button")
login_btn.click()
time.sleep(1)
driver.quit()


#visual_user
driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com/")

time.sleep(1)
username = driver.find_element(By.ID, "user-name")
username.send_keys("visual_user")
time.sleep(1)
password = driver.find_element(By.NAME, "password")
password.send_keys("secret_sauce")
time.sleep(1)
login_btn = driver.find_element(By.CSS_SELECTOR, "input#login-button")
login_btn.click()
time.sleep(1)
driver.quit()




