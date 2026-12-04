
from PIL import Image, UnidentifiedImageError
from io import BytesIO
import hashlib

def analyze_image(data: bytes):
    image = Image.open(BytesIO(data))

    image_format = image.format
    image.verify()

    return {
        "status": "received",
        "format": image_format,
        "sha256": hashlib.sha256(data).hexdigest(),
        "verdict": "inconclusive",
        "ai_probability": None
    }

