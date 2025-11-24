from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship, declarative_base
from datetime import datetime

Base = declarative_base()

class Item(Base):
    __tablename__ = "items"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text)
    serial_number = Column(String(255), unique=True, nullable=True)
    auth_code = Column(String(255), unique=True, nullable=False, index=True)
    qr_filename = Column(String(255), nullable=True)
    status = Column(String(50), default="CREATED")
    created_at = Column(DateTime, default=datetime.utcnow)
    last_scanned_at = Column(DateTime, nullable=True)

class StatusHistory(Base):
    __tablename__ = "status_history"
    id = Column(Integer, primary_key=True, index=True)
    item_id = Column(Integer, ForeignKey('items.id', ondelete='CASCADE'))
    status = Column(String(50))
    changed_at = Column(DateTime, default=datetime.utcnow)

    item = relationship("Item", backref="history")
