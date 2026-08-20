from datetime import datetime, timedelta, timezone

import bcrypt
import jwt

from app.core.config import get_settings


def hash_password(plain: str) -> str:
    # 変換：文字列 → bytes → bcryptでハッシュ化 → 文字列に戻す
    hashed = bcrypt.hashpw(plain.encode("utf-8"), bcrypt.gensalt())
    return hashed.decode("utf-8")


def verify_password(plain: str, hashed: str) -> bool:
    # 入力されたパスワードとDB内のハッシュを比較する
    return bcrypt.checkpw(plain.encode("utf-8"), hashed.encode("utf-8"))


def create_access_token(subject: str) -> str:
    settings = get_settings()
    expire = datetime.now(timezone.utc) + timedelta(
        minutes=settings.access_token_expire_minutes
    )
    payload = {"sub": subject, "exp": expire}
    return jwt.encode(payload, settings.secret_key, algorithm=settings.jwt_algorithm)


if __name__ == "__main__":
    # Test thử ngay tại đây (chạy: python -m app.core.security)
    pw = "secret123"
    h = hash_password(pw)
    print("Hash:", h)
    print("Verify đúng:", verify_password(pw, h))
    print("Verify sai:", verify_password("wrong_pass", h))