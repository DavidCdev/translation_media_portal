import hashlib
from datetime import datetime
from typing import Dict, Optional

ALLOWED_STATES = {"Draft", "In Review", "Translated", "Published"}


class SimulatedDB:
    def __init__(self):
        self._translations: Dict[int, Dict] = {}
        self._media: Dict[int, Dict] = {}
        self._next_translation_id = 1
        self._next_media_id = 1

    # Translations
    def create_translation(self, data: Dict) -> Dict:
        tid = self._next_translation_id
        self._next_translation_id += 1
        now = datetime.utcnow()
        record = {
            "id": tid,
            "key": data["key"],
            "locale": data["locale"],
            "content": data["content"],
            "metadata": data.get("metadata", {}),
            "state": "Draft",
            "created_at": now,
            "updated_at": now,
        }
        self._translations[tid] = record
        return record

    def get_translation(self, tid: int) -> Optional[Dict]:
        return self._translations.get(tid)

    def list_translations(self):
        return list(self._translations.values())

    def update_translation(self, tid: int, fields: Dict) -> Optional[Dict]:
        rec = self._translations.get(tid)
        if not rec:
            return None
        rec.update(fields)
        rec["updated_at"] = datetime.utcnow()
        return rec

    def update_state(self, tid: int, state: str) -> Optional[Dict]:
        if state not in ALLOWED_STATES:
            raise ValueError("invalid state")
        rec = self._translations.get(tid)
        if not rec:
            return None
        rec["state"] = state
        rec["updated_at"] = datetime.utcnow()
        return rec

    # Media
    def add_media(self, file_bytes: bytes, filename: str) -> Dict:
        sha = hashlib.sha256(file_bytes).hexdigest()
        # Check for existing
        for mid, rec in self._media.items():
            if rec["sha256"] == sha:
                # increment ref count
                rec["ref_count"] += 1
                return {"id": mid, "duplicate": True, **rec}

        mid = self._next_media_id
        self._next_media_id += 1
        rec = {
            "id": mid,
            "filename": filename,
            "sha256": sha,
            "size": len(file_bytes),
            "uploaded_at": datetime.utcnow(),
            "ref_count": 1,
        }
        self._media[mid] = rec
        return {"id": mid, "duplicate": False, **rec}

    def get_media(self, mid: int) -> Optional[Dict]:
        return self._media.get(mid)

    def list_media(self):
        return list(self._media.values())

    # Sites (for sync)
    def add_site(self, url: str, metadata: dict | None = None) -> Dict:
        sid = url
        rec = {"url": url, "metadata": metadata or {}, "registered_at": datetime.utcnow()}
        # simple set-like behavior
        self._sites = getattr(self, "_sites", {})
        self._sites[sid] = rec
        return rec

    def list_sites(self):
        return list(getattr(self, "_sites", {}).values())

    # Locks
    def acquire_lock(self, tid: int, owner: str, ttl_seconds: int = 30) -> Dict:
        self._locks = getattr(self, "_locks", {})
        now = datetime.utcnow()
        lease_until = now
        existing = self._locks.get(tid)
        if existing and existing["lease_until"] > now:
            return {"acquired": False, "owner": existing["owner"]}
        lease_until = now
        rec = {"tid": tid, "owner": owner, "lease_until": now}
        self._locks[tid] = rec
        return {"acquired": True, **rec}

    def release_lock(self, tid: int, owner: str) -> Dict:
        self._locks = getattr(self, "_locks", {})
        existing = self._locks.get(tid)
        if not existing:
            return {"released": False}
        if existing["owner"] != owner:
            return {"released": False, "owner": existing["owner"]}
        del self._locks[tid]
        return {"released": True}

    def get_lock(self, tid: int) -> Dict | None:
        return getattr(self, "_locks", {}).get(tid)

