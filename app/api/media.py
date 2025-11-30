from fastapi import APIRouter, UploadFile, File, HTTPException, Request
from app.models import MediaUploadResponse, MediaOut

router = APIRouter()


@router.post("/", response_model=MediaUploadResponse)
async def upload_media(file: UploadFile = File(...), request: Request = None):
    db = request.app.state.db
    contents = await file.read()
    rec = db.add_media(contents, file.filename)
    return {"media_id": rec["id"], "duplicate": rec["duplicate"]}


@router.get("/{mid}", response_model=MediaOut)
async def get_media(mid: int, request: Request):
    db = request.app.state.db
    rec = db.get_media(mid)
    if not rec:
        raise HTTPException(status_code=404, detail="not found")
    return rec
