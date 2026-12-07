from datetime import datetime, timezone
from sqlalchemy import Column, DateTime, Integer, String, JSON
from .database import Base
class Analysis(Base):
    __tablename__ = "analyses"
    id = Column(Integer, primary_key=True)
    filename = Column(String(255), nullable=False)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)
    result = Column(JSON, nullable=False)
