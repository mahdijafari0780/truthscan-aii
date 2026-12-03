from PIL import Image
from io import BytesIO
import hashlib

def analyze_image(data: bytes):
    image = Image.open(BytesIO(data))
    image.verify()

    return {
        "status": "received",
        "format": image.format,
        "sha256": hashlib.sha256(data).hexdigest(),
        "verdict": "inconclusive",
        "ai_probability": None
    }
