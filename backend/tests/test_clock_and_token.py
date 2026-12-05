"""deprecated된 datetime.utcnow()를 바꾼 뒤에도 저장·응답 형식과 토큰 만료가 그대로인지 확인."""
import re
from datetime import UTC, datetime, timedelta

from app.core.clock import utc_now
from app.core.config import settings
from app.core.security import create_access_token, decode_token


def test_utc_now_is_naive_utc():
    now = utc_now()
    assert now.tzinfo is None  # DB 컬럼(시간대 없는 DateTime)과 같은 형태
    assert abs(now - datetime.now(UTC).replace(tzinfo=None)) < timedelta(seconds=2)


def test_utc_now_isoformat_has_no_offset():
    # API 응답 created_at은 지금처럼 "+00:00" 없이 나간다
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?", utc_now().isoformat())


def test_access_token_expires_after_configured_minutes():
    exp = decode_token(create_access_token({"sub": "1"}))["exp"]
    expected = datetime.now(UTC) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    assert abs(exp - expected.timestamp()) < 5
