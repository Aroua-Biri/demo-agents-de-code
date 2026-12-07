import hmac


def verifier_signature(attendue: str, signature: str) -> bool:
    return hmac.compare_digest(attendue, signature)
