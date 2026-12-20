from io import BytesIO
import base64
from mss import mss
from PIL import Image

def capture_screen_jpeg() -> tuple[str, int, int]:
    """Capture the primary monitor and return a JPEG data URI plus dimensions."""
    with mss() as sct:
        monitor = sct.monitors[1]
        shot = sct.grab(monitor)
        image = Image.frombytes("RGB", shot.size, shot.rgb)
    image.thumbnail((1440, 900))
    buffer = BytesIO()
    image.save(buffer, format="JPEG", quality=75, optimize=True)
    encoded = base64.b64encode(buffer.getvalue()).decode("ascii")
    return f"data:image/jpeg;base64,{encoded}", image.width, image.height
