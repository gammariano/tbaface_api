import os
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv

load_dotenv()

# ดึงค่า DSN จาก .env
DB_DSN = os.getenv("DB_DSN")

# def get_event_participants(event_id: str):
#     """
#     ฟังก์ชันสำหรับดึงข้อมูลผู้เข้าร่วมตาม Event ID แบบ Group
#     """
#     # SQL Query ของคุณ (เปลี่ยนค่า ID ที่ Hardcode เป็น %s เพื่อรอรับค่า)
#     sql_query = """
#         SELECT
#            fre.event_name AS "กิจกรรม",
#            TO_CHAR(fre.event_start_date, 'DD/MM/YYYY') AS "วันที่",
#            frp.first_name AS "ชื่อ",
#            CASE
#                WHEN data.person_id is not null THEN 'เข้าร่วม'
#                ELSE 'ไม่เข้าร่วม'
#            END AS "สถานะ",
#            TO_CHAR(data.last_detect_time, 'DD/MM/YYYY HH24:MI') "เวลาที่สแกน"
#         FROM
#            fr_event fre
#            INNER JOIN fr_event_participant_group frepg ON fre.id = frepg.event_id
#            INNER JOIN fr_participant_group_member frpgm ON frepg.participant_group_id = frpgm.participant_group_id
#            INNER JOIN fr_participant frpart ON frpgm.participant_id = frpart.id
#            INNER JOIN fr_person frp ON frpart.person_id = frp.id
#            INNER JOIN (
#                SELECT
#                    ffd.event_id,
#                    fdt.person_id,
#                    MAX(fdt.detect_time) AS last_detect_time
#                FROM fr_face_detection ffd
#                INNER JOIN fr_detection_times fdt ON fdt.detection_id = ffd.id
#                GROUP BY ffd.event_id, fdt.person_id
#            ) AS data
#            ON data.event_id = fre.id
#            AND data.person_id = frp.id
#         WHERE
#            fre.id = %s  -- ตรงนี้คือจุดที่รับค่า event_id เข้ามาแทน
#         ORDER BY
#            "สถานะ" ASC,
#            data.last_detect_time;
#     """
    
#     try:
#         # เชื่อมต่อ Database
#         conn = psycopg2.connect(DB_DSN)
        
#         # ใช้ RealDictCursor เพื่อให้ผลลัพธ์ออกมาเป็น Dictionary (JSON-ready) เลย
#         cur = conn.cursor(cursor_factory=RealDictCursor)
        
#         # ยิง Query โดยส่ง event_id เข้าไปแทนที่ %s
#         cur.execute(sql_query, (event_id,))
        
#         results = cur.fetchall()
        
#         cur.close()
#         conn.close()
        
#         return results
        
#     except Exception as e:
#         print(f"Error connecting to database: {e}")
#         return None

def get_event_participants(event_id: str):
    """
    ฟังก์ชันสำหรับดึงข้อมูลผู้เข้าร่วมตาม Event ID แบบ Course
    """
    sql_query = """
        SELECT
            fre.event_name AS "กิจกรรม",
            TO_CHAR(fre.event_start_date, 'DD/MM/YYYY') AS "วันที่",
            frp.first_name AS "ชื่อ",
            CASE
                WHEN data.person_id is not null THEN 'เข้าร่วม'
                ELSE 'ไม่เข้าร่วม'
            END AS "สถานะ",
            TO_CHAR(data.last_detect_time, 'DD/MM/YYYY HH24:MI') "เวลาที่สแกน"
        FROM
            fr_event fre
            INNER JOIN fr_event_course frec ON fre.id = frec.event_id
            INNER JOIN fr_course_member frcm ON frec.course_id = frcm.course_id
            INNER JOIN fr_person frp ON frcm.student_code = frp.unique_id
            INNER JOIN (
                SELECT
                    ffd.event_id,
                    fdt.person_id,
                    MAX(fdt.detect_time) AS last_detect_time
                FROM fr_face_detection ffd
                INNER JOIN fr_detection_times fdt ON fdt.detection_id = ffd.id
                GROUP BY ffd.event_id, fdt.person_id
            ) AS data
            ON data.event_id = fre.id
            AND data.person_id = frp.id
        WHERE
            fre.id = %s
        ORDER BY
            "สถานะ" ASC,
            frp.first_name ASC;
    """
    
    try:
        conn = psycopg2.connect(DB_DSN)
        conn.set_client_encoding('UTF8')
        cur = conn.cursor(cursor_factory=RealDictCursor)
        
        cur.execute(sql_query, (event_id,))
        results = cur.fetchall()
        
        cur.close()
        conn.close()
        
        return results
        
    except Exception as e:
        print(f"Error connecting to database: {e}")
        return None


def get_event_stats(event_id: str):
    sql_query = """
        SELECT
            COUNT(*) AS total_eligible,
            COUNT(CASE WHEN data.person_id IS NOT NULL THEN 1 END) AS total_present,
            COUNT(CASE WHEN data.person_id IS NULL THEN 1 END) AS total_absent
        FROM
            fr_event fre
            INNER JOIN fr_event_participant_group frepg ON fre.id = frepg.event_id
            INNER JOIN fr_participant_group_member frpgm ON frepg.participant_group_id = frpgm.participant_group_id
            INNER JOIN fr_participant frpart ON frpgm.participant_id = frpart.id
            INNER JOIN fr_person frp ON frpart.person_id = frp.id
            LEFT JOIN (
                -- 🔴 แก้จุดนี้ครับ: เติม fdt. นำหน้า person_id และ ffd. นำหน้า event_id
                SELECT DISTINCT ffd.event_id, fdt.person_id
                FROM fr_face_detection ffd
                INNER JOIN fr_detection_times fdt ON fdt.detection_id = ffd.id
            ) AS data
            ON data.event_id = fre.id
            AND data.person_id = frp.id
        WHERE
            fre.id = %s;
    """
    
    try:
        conn = psycopg2.connect(DB_DSN)
        conn.set_client_encoding('UTF8')
        cur = conn.cursor(cursor_factory=RealDictCursor)
        
        cur.execute(sql_query, (event_id,))
        result = cur.fetchone()
        
        cur.close()
        conn.close()
        
        # ใส่ [] ครอบเพื่อให้ Power BI เห็นเป็นตาราง
        if result:
            return [result]
        else:
            return []
            
    except Exception as e:
        print(f"Error fetching stats: {e}")
        return None
    

def get_course_event_stats(event_id: str):
    """
    ฟังก์ชันนับจำนวนผู้เข้าร่วม (Stats) สำหรับ Event แบบ Course
    """
    sql_query = """
        SELECT
            COUNT(*) AS total_eligible,                                -- จำนวนนิสิตในคอร์สทั้งหมด
            COUNT(CASE WHEN data.person_id IS NOT NULL THEN 1 END) AS total_present, -- จำนวนที่มา
            COUNT(CASE WHEN data.person_id IS NULL THEN 1 END) AS total_absent       -- จำนวนที่ขาด
        FROM
            fr_event fre
            INNER JOIN fr_event_course frec ON fre.id = frec.event_id
            INNER JOIN fr_course_member frcm ON frec.course_id = frcm.course_id
            INNER JOIN fr_person frp ON frcm.student_code = frp.unique_id
            LEFT JOIN (
                SELECT DISTINCT ffd.event_id, fdt.person_id
                FROM fr_face_detection ffd
                INNER JOIN fr_detection_times fdt ON fdt.detection_id = ffd.id
            ) AS data
            ON data.event_id = fre.id
            AND data.person_id = frp.id
        WHERE
            fre.id = %s;
    """
    
    try:
        conn = psycopg2.connect(DB_DSN)
        conn.set_client_encoding('UTF8')
        cur = conn.cursor(cursor_factory=RealDictCursor)
        
        cur.execute(sql_query, (event_id,))
        result = cur.fetchone()
        
        cur.close()
        conn.close()
        
        # ใส่ [] ครอบเพื่อให้ Power BI มองเห็นเป็นตาราง
        if result:
            return [result]
        else:
            return []
            
    except Exception as e:
        print(f"Error fetching course stats: {e}")
        return None