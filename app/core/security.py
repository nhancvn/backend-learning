import bcrypt


def hash_password(plain: str) -> str:
    # 変換：文字列 → bytes → bcryptでハッシュ化 → 文字列に戻す
    hashed = bcrypt.hashpw(plain.encode("utf-8"), bcrypt.gensalt())
    return hashed.decode("utf-8")


def verify_password(plain: str, hashed: str) -> bool:
    # 入力されたパスワードとDB内のハッシュを比較する
    return bcrypt.checkpw(plain.encode("utf-8"), hashed.encode("utf-8"))


if __name__ == "__main__":
    # Test thử ngay tại đây (chạy: python -m app.core.security)
    pw = "secret123"
    h = hash_password(pw)
    print("Hash:", h)
    print("Verify đúng:", verify_password(pw, h))
    print("Verify sai:", verify_password("wrong_pass", h))