from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time

# Opsi Chrome (anti crash)
options = Options()
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

# Inisialisasi driver (AUTO download chromedriver)
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=options)
driver.maximize_window()

# Akses halaman pencarian
driver.get("https://www.uniqlo.com/id/id/search?q=kaos")
time.sleep(5)

# Validasi sederhana
assert "kaos" in driver.page_source.lower()
print("Automation Test Search 'Kaos' : PASS")

driver.quit()
# Tutup browser