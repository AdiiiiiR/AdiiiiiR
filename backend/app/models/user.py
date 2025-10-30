import uuid
from sqlalchemy import Column, String, Boolean, DateTime, Date, Enum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from .base import Base

class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String, unique=True, nullable=False, index=True)
    password_hash = Column(String, nullable=True)
    full_name = Column(String, nullable=False)
    phone_number = Column(String, nullable=True)
    date_of_birth = Column(Date, nullable=True)
    gender = Column(Enum('male', 'female', 'other', 'prefer_not_to_say', name='gender_enum'), nullable=True)
    user_type = Column(Enum('patient', 'doctor', name='user_type_enum'), nullable=False, index=True)
    oauth_provider = Column(Enum('google', 'apple', 'email', name='oauth_provider_enum'), nullable=True, index=True)
    oauth_id = Column(String, nullable=True)
    profile_picture_url = Column(String, nullable=True)
    is_email_verified = Column(Boolean, default=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
