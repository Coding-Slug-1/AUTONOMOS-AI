from fastapi import APIRouter, UploadFile, File, HTTPException
from backend.services.excel_service import excel_service
from sqlalchemy.orm import Session
from backend.models.database import SessionLocal
import os
import shutil

router = APIRouter()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/inventory")
async def upload_inventory_file(file: UploadFile = File(...)):
    """Upload inventory Excel file"""
    if not file.filename.endswith(('.xlsx', '.xls')):
        raise HTTPException(status_code=400, detail="Only Excel files are allowed")

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        db = SessionLocal()
        data = excel_service.process_inventory_file(file_path)
        excel_service.save_inventory_data(db, data)
        db.close()

        return {"success": True, "message": f"Processed {len(data)} inventory items", "file": file.filename}
    except Exception as e:
        if os.path.exists(file_path):
            os.remove(file_path)
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/employees")
async def upload_employees_file(file: UploadFile = File(...)):
    """Upload employees Excel file"""
    if not file.filename.endswith(('.xlsx', '.xls')):
        raise HTTPException(status_code=400, detail="Only Excel files are allowed")

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        db = SessionLocal()
        data = excel_service.process_employees_file(file_path)
        excel_service.save_employees_data(db, data)
        db.close()

        return {"success": True, "message": f"Processed {len(data)} employees", "file": file.filename}
    except Exception as e:
        if os.path.exists(file_path):
            os.remove(file_path)
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/vendors")
async def upload_vendors_file(file: UploadFile = File(...)):
    """Upload vendors Excel file"""
    if not file.filename.endswith(('.xlsx', '.xls')):
        raise HTTPException(status_code=400, detail="Only Excel files are allowed")

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        db = SessionLocal()
        data = excel_service.process_vendors_file(file_path)
        excel_service.save_vendors_data(db, data)
        db.close()

        return {"success": True, "message": f"Processed {len(data)} vendors", "file": file.filename}
    except Exception as e:
        if os.path.exists(file_path):
            os.remove(file_path)
        raise HTTPException(status_code=500, detail=str(e))
