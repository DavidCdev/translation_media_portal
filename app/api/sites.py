from fastapi import APIRouter, Request, HTTPException

router = APIRouter()


@router.post("/")
async def register_site(payload: dict, request: Request):
    url = payload.get("url")
    if not url:
        raise HTTPException(status_code=400, detail="url required")
    rec = request.app.state.db.add_site(url, payload.get("metadata"))
    return rec


@router.get("/")
async def list_sites(request: Request):
    return request.app.state.db.list_sites()


@router.post("/push/{tid}")
async def push_translation(tid: int, payload: dict | None = None, request: Request = None):
    # Simulate manual push — in real life this triggers services.sync
    db = request.app.state.db
    rec = db.get_translation(tid)
    if not rec:
        raise HTTPException(status_code=404, detail="translation not found")
    # find sites
    sites = [s["url"] for s in db.list_sites()]
    from app.services.sync import push_to_sites

    results = await push_to_sites(sites, rec)
    return {"pushed": len(results), "results": results}

