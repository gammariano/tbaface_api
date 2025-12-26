import os
import psycopg2
from dotenv import load_dotenv

# โหลดค่าจาก .env
load_dotenv()

dsn = os.getenv("DB_DSN")

print("-" * 30)
print(f"กำลังทดสอบเชื่อมต่อ Database...")
print(f"Target: {dsn.split('@')[1]}") # โชว์แค่ host เพื่อความปลอดภัย
print("-" * 30)

try:
    conn = psycopg2.connect(dsn)
    print("✅ SUCCESS: เชื่อมต่อ Database สำเร็จ!")
    print("ระบบพร้อมสำหรับทำ API แล้ว")
    conn.close()
except psycopg2.OperationalError as e:
    print("❌ FAILED: เชื่อมต่อไม่ได้")
    print("\nสาเหตุที่เป็นไปได้:")
    if "timeout" in str(e):
        print("1. ลืมเปิด VPN หรือ Firewall บล็อกพอร์ต 7432")
    elif "password authentication failed" in str(e):
        print("2. Username หรือ Password ในไฟล์ .env ไม่ถูกต้อง")
    else:
        print(f"Error Message: {e}")
except Exception as e:
    print(f"❌ Error อื่นๆ: {e}")