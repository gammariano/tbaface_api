from fastapi import FastAPI, HTTPException
from app.service import get_event_participants, get_event_stats, get_course_event_stats

app = FastAPI(
    title="Face Scan Dashboard API",
    description="ระบบ API สำหรับดึงข้อมูลการสแกนใบหน้าเพื่อแสดงผลบน Dashboard",
    version="1.0.0"
)
@app.get("/")
def read_root():
    return {"message": "Face Scan API (SQL Version) is ready!"}

# สร้าง Endpoint ที่รับ event_id เป็น parameter
@app.get("/api/event/{event_id}")
def read_event_data(event_id: str):
    data = get_event_participants(event_id)
    
    if data is None:
        raise HTTPException(status_code=500, detail="Database connection error")
        
    return data

@app.get("/api/event/{event_id}/stats")
def read_event_stats(event_id: str):
    data = get_event_stats(event_id)
    
    if data is None:
        raise HTTPException(status_code=500, detail="Database error")
    
    # ส่งกลับเป็น JSON
    return data

@app.get("/api/event/{event_id}/course-stats")
def read_course_event_stats(event_id: str):
    data = get_course_event_stats(event_id)
    
    if data is None:
        raise HTTPException(status_code=500, detail="Database error")
    
    return data
