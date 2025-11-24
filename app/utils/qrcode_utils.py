import qrcode
import os

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def generate_qr_for_item(item_id: int, auth_code: str) -> str:
    qr_content = f"{auth_code}"
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'static', 'qr')
    out_dir = os.path.abspath(out_dir)
    ensure_dir(out_dir)
    filename = f"item_{item_id}.png"
    path = os.path.join(out_dir, filename)
    img = qrcode.make(qr_content)
    img.save(path)
    return f"qr/{filename}"
