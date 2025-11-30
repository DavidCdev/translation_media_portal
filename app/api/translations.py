from fastapi import APIRouter, HTTPException, Depends
from app.models import TranslationCreate, TranslationOut, TranslationEdit, StateUpdate
from fastapi import Request

router = APIRouter()


@router.post("/", response_model=TranslationOut)
async def create_translation(payload: TranslationCreate, request: Request):
    db = request.app.state.db
    rec = db.create_translation(payload.dict())
    return rec


@router.get("/", response_model=list[TranslationOut])
async def list_translations(request: Request):
    db = request.app.state.db
    return db.list_translations()


@router.get("/search", response_model=list[TranslationOut])
async def search_translations(q: str, request: Request):
    db = request.app.state.db
    out = []
    for t in db.list_translations():
        if q.lower() in t["key"].lower() or q.lower() in t["content"].lower() or q.lower() in t["locale"].lower():
            out.append(t)
    return out


@router.post("/{tid}/lock")
async def acquire_lock(tid: int, payload: dict, request: Request):
    owner = payload.get("owner")
    if not owner:
        raise HTTPException(status_code=400, detail="owner required")
    return request.app.state.db.acquire_lock(tid, owner)


@router.post("/{tid}/unlock")
async def release_lock(tid: int, payload: dict, request: Request):
    owner = payload.get("owner")
    if not owner:
        raise HTTPException(status_code=400, detail="owner required")
    return request.app.state.db.release_lock(tid, owner)


@router.get("/{tid}", response_model=TranslationOut)
async def get_translation(tid: int, request: Request):
    db = request.app.state.db
    rec = db.get_translation(tid)
    if not rec:
        raise HTTPException(status_code=404, detail="not found")
    return rec


@router.post("/{tid}/edit", response_model=TranslationOut)
async def edit_translation(tid: int, payload: TranslationEdit, request: Request):
    db = request.app.state.db
    rec = db.update_translation(tid, payload.dict())
    if not rec:
        raise HTTPException(status_code=404, detail="not found")
    return rec


@router.post("/{tid}/state", response_model=TranslationOut)
async def update_state(tid: int, payload: StateUpdate, request: Request):
    db = request.app.state.db
    try:
        rec = db.update_state(tid, payload.state)
    except ValueError:
        raise HTTPException(status_code=400, detail="invalid state")
    if not rec:
        raise HTTPException(status_code=404, detail="not found")
    return rec
