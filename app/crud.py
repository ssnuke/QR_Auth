import secrets, os
from sqlalchemy.orm import Session
from . import models, schemas
from .utils.qrcode_utils import generate_qr_for_item
from datetime import datetime

def create_item(db: Session, item_in: schemas.ItemCreate) -> models.Item:
    auth_code = secrets.token_urlsafe(32)
    db_item = models.Item(
        name=item_in.name,
        description=item_in.description,
        serial_number=item_in.serial_number,
        auth_code=auth_code,
    )
    db.add(db_item)
    db.commit()
    db.refresh(db_item)

    qr_filename = generate_qr_for_item(db_item.id, db_item.auth_code)
    db_item.qr_filename = qr_filename
    db.commit()
    db.refresh(db_item)
    return db_item

def get_item(db: Session, item_id: int):
    return db.query(models.Item).filter(models.Item.id == item_id).first()

def verify_item(db: Session, auth_code: str):
    item = db.query(models.Item).filter(models.Item.auth_code == auth_code).first()
    if not item:
        return None
    item.last_scanned_at = datetime.utcnow()
    db.commit()
    db.refresh(item)
    return item

def update_status(db: Session, item_id: int, status: str):
    item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if not item:
        return None
    item.status = status
    db.commit()
    hist = models.StatusHistory(item_id=item.id, status=status)
    db.add(hist)
    db.commit()
    db.refresh(item)
    return item
