def extract_contact(image_bytes: bytes):
    """
    Vision OCR + semantic extraction via OpenAI
    """
    return {
        "full_name": "",
        "phones": [],
        "emails": [],
        "company": "",
        "confidence": {}
    }
