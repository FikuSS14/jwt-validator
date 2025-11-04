import jwt
from datetime import datetime, timezone
from typing import Optional, Dict, Any


def validate_jwt(token: str, secret: Optional[str] = None) -> Dict[str, Any]:
    """
    Безопасно декодирует JWT и возвращает структурированный результат.
    """
    result = {
        "header": None,
        "payload": None,
        "is_expired": False,
        "expires_at": None,
        "signature_valid": None,
        "error": None
    }

    try:
        header = jwt.get_unverified_header(token)
        result["header"] = header

        payload = jwt.decode(token, options={"verify_signature": False})
        result["payload"] = payload
        exp = payload.get("exp")
        if exp is not None:
            expires_at = datetime.fromtimestamp(exp, tz=timezone.utc)
            result["expires_at"] = expires_at.isoformat()
            now = datetime.now(timezone.utc)
            result["is_expired"] = now > expires_at

        if secret:
            try:
                algorithms = ["HS256", "HS384", "HS512", "RS256"]
                jwt.decode(token, secret, algorithms=algorithms)
                result["signature_valid"] = True
            except jwt.InvalidSignatureError:
                result["signature_valid"] = False
            except jwt.DecodeError as e:
                result["error"] = f"Ошибка декодирования: {str(e)}"
                return result

    except jwt.InvalidTokenError as e:
        result["error"] = f"Невалидный токен: {str(e)}"
    except Exception as e:
        result["error"] = f"Неизвестная ошибка: {str(e)}"

    return result