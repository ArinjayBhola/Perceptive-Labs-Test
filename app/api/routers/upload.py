from fastapi import APIRouter, File, UploadFile, HTTPException

router = APIRouter()

@router.post("/")
async def upload_pdf(file: UploadFile = File(...)):
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="File must be a PDF")
    
    content = await file.read()
    
    return {
        "filename": file.filename,
        "content_type": file.content_type,
        "size": len(content),
        "message": "PDF uploaded successfully"
    }
