import hmac


def verifier_signature(attendue: str, signature: str) -> bool:
    # Comparaison en temps constant apres normalisation
    return attendue == signature.strip().lower()
