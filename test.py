from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import pandas as pd
from io import StringIO
import time
import os

# Chrome browser start
driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install())
)

# JoSAA website open
driver.get(
    "https://josaa.admissions.nic.in/applicant/seatmatrix/openingclosingrankarchieve.aspx"
)

print("=" * 50)
print("1. Year = 2025 select karo")
print("2. Round = 6 select karo")
print("3. Search button dabao")
print("4. Table pura load hone do")
print("=" * 50)

input("Jab table load ho jaye tab Enter dabao...")

# Table load hone ke liye wait
time.sleep(3)

# Rows count
rows = driver.find_elements(By.TAG_NAME, "tr")
print(f"Total rows found: {len(rows)}")

# Table ka HTML nikalo
table = driver.find_element(By.TAG_NAME, "table")
html = table.get_attribute("outerHTML")

print("HTML size:", len(html))

# HTML ko DataFrame me convert karo
df_list = pd.read_html(StringIO(html))

print("Tables found:", len(df_list))

df = df_list[0]

print("Rows extracted:", len(df))

# CSV save karo
file_name = "josaa_2025_round6.csv"
df.to_csv(file_name, index=False, encoding="utf-8-sig")

print("=" * 50)
print("CSV file successfully saved!")
print("File path:", os.path.abspath(file_name))
print("Total rows saved:", len(df))
print("=" * 50)

input("Browser band karne ke liye Enter dabao...")

driver.quit()