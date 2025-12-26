import urllib.parse

# ==========================================
# 🔴 แก้ไขข้อมูลตรงนี้ให้ถูกต้องก่อนรันนะครับ
# ==========================================
username = "postgres"
password = "B8v!Wq3!xT@6M$&j"  # <--- ใส่รหัสผ่านจริงๆ ของคุณ
host = "158.108.50.139"
port = "7432"
dbname = "ku_fr"

# ==========================================
# ส่วนของการแปลงรหัส (ไม่ต้องแก้)
# ==========================================
encoded_password = urllib.parse.quote_plus(password)
dsn_string = f"postgresql://{username}:{encoded_password}@{host}:{port}/{dbname}"

print("\n" + "="*60)
print("✅ ก๊อปปี้บรรทัดข้างล่างนี้ ไปใส่ในไฟล์ .env แทนของเดิมได้เลยครับ")
print("="*60 + "\n")
print(f"DB_DSN={dsn_string}")
print("\n" + "="*60)