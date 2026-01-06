from datetime import datetime
from collections import defaultdict


def summary(db, since: datetime | None = None) -> dict:
    translations = db.list_translations()
    if since:
        translations = [t for t in translations if t["created_at"] >= since]

    per_locale = defaultdict(int)
    times = []
    backlog = 0

    for t in translations:
        per_locale[t["locale"]] += 1
        if t["state"] in ("In Review", "Draft"):
            backlog += 1
        if t["state"] in ("Translated", "Published"):
            # approximate time to translate
            delta = (t["updated_at"] - t["created_at"]).total_seconds()
            times.append(delta)

    avg_time = sum(times) / len(times) if times else None

    return {
        "total": len(translations),
        "per_locale": dict(per_locale),
        "avg_time_to_translate_seconds": avg_time,
        "backlog": backlog,
    }

