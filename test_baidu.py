from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Edge()

# 使用一个对自动化测试友好的搜索页面
driver.get("https://www.bing.com")

time.sleep(2)

# Bing 的搜索框 name 属性是 "q"，非常稳定
search_box = driver.find_element(By.NAME, "q")
search_box.send_keys("东北大学")
search_box.send_keys(Keys.RETURN)

time.sleep(2)

assert "东北大学" in driver.page_source
print("✅ 测试通过！脚本运行成功，搜索结果包含了'东北大学'。")
driver.quit()