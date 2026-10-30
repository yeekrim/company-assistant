from datetime import UTC, datetime


def utc_now() -> datetime:
    """현재 UTC 시각을 시간대 정보 없이(naive) 돌려준다.

    deprecated된 datetime.utcnow()와 같은 값이다. DB 컬럼(DateTime, 시간대 없음)과
    API 응답의 isoformat 문자열("2026-10-29T09:38:19.293249", 오프셋 없음)을 그대로 유지하려고
    timezone-aware 시각에서 tzinfo만 뗀다.
    """
    return datetime.now(UTC).replace(tzinfo=None)
