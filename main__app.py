from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

# 1. Jalankan Chrome otomatis
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
wait = WebDriverWait(driver, 20)

# 2. Buka halaman login MAP
driver.get("https://subsiditepatlpg.mypertamina.id/merchant/app/verification-nik")

# 3. Tunggu field login muncul
username_box = wait.until(
    EC.presence_of_element_located((By.XPATH, "//input[contains(@placeholder, 'nomor ponsel') or contains(@placeholder,'email')]"))
)
pin_box = wait.until(
    EC.presence_of_element_located((By.XPATH, "//input[contains(@placeholder,'PIN')]"))
)

# 4. Isi data login
username_box.send_keys("xxxxx")  # ganti sesuai akunmu
pin_box.send_keys("xxxxxxx")             # ganti sesuai PIN akunmu

# 5. Klik tombol Masuk
login_btn = driver.find_element(By.XPATH, "//button[contains(text(),'Masuk')]")
# login_btn.click()

print("[INFO] Login berhasil, menunggu halaman input NIK...")

# 6. Tunggu sampai masuk ke halaman input NIK
nik_box = wait.until(
    EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Masukkan 16 digit NIK Pelanggan']"))
)

# 7. Baca file daftar NIK
with open("nik_list.txt", "r") as f:
    nik_list = f.read().splitlines()

# 8. Loop semua NIK
for nik in nik_list:
    try:
        # isi input NIK
        nik_box.clear()
        nik_box.send_keys(nik)
        print(f"[INFO] Sedang proses NIK: {nik}")

        # klik tombol mulai transaksi
        btn = driver.find_element(By.XPATH, "//button[contains(text(),'Mulai Transaksi')]")
        btn.click()

        # tunggu proses
        time.sleep(5)

        # balik lagi ke halaman input
        driver.get("https://subsiditepatlpg.mypertamina.id/merchant/app/verification-nik")
        nik_box = wait.until(
            EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Masukkan 16 digit NIK Pelanggan']"))
        )

    except Exception as e:
        print(f"[ERROR] Gagal proses NIK {nik} → {e}")

# 9. Tutup browser setelah selesai
driver.quit()
print("[DONE] Semua NIK sudah diproses.")


