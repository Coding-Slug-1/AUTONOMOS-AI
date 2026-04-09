from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.models.database import get_db
from backend.services.openai_service import openai_service
from backend.services.excel_service import excel_service
from typing import List, Dict

router = APIRouter()

@router.post("/sales-trends")
async def analyze_sales_trends(sales_data: List[Dict], db: Session = Depends(get_db)):
    """Analyze sales trends using AI"""
    try:
        analysis = openai_service.analyze_sales_trends(sales_data)
        return {"success": True, "analysis": analysis}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/upload/inventory")
async def upload_inventory_file(file_path: str, db: Session = Depends(get_db)):
    """Upload and process inventory Excel file"""
    try:
        data = excel_service.process_inventory_file(file_path)
        # Save to database
        excel_service.save_inventory_data(db, data)
        return {"success": True, "message": f"Processed {len(data)} inventory items"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/upload/employees")
async def upload_employees_file(file_path: str, db: Session = Depends(get_db)):
    """Upload and process employees Excel file"""
    try:
        data = excel_service.process_employees_file(file_path)
        # Save to database
        excel_service.save_employees_data(db, data)
        return {"success": True, "message": f"Processed {len(data)} employees"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/upload/vendors")
async def upload_vendors_file(file_path: str, db: Session = Depends(get_db)):
    """Upload and process vendors Excel file"""
    try:
        data = excel_service.process_vendors_file(file_path)
        # Save to database
        excel_service.save_vendors_data(db, data)
        return {"success": True, "message": f"Processed {len(data)} vendors"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
