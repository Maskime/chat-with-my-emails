from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, Text, Index
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .user import Base


class Email(Base):
    __tablename__ = "emails"

    id = Column(Integer, primary_key=True, index=True)
    account_id = Column(Integer, ForeignKey("email_accounts.id"), nullable=False)
    gmail_id = Column(String, unique=True, index=True, nullable=False)
    thread_id = Column(String, index=True)
    subject = Column(String)
    sender_email = Column(String, index=True)
    sender_name = Column(String)
    recipient_emails = Column(Text)  # JSON array as string
    cc_emails = Column(Text)  # JSON array as string
    bcc_emails = Column(Text)  # JSON array as string
    received_date = Column(DateTime(timezone=True), index=True)
    sent_date = Column(DateTime(timezone=True))
    labels = Column(Text)  # JSON array as string
    snippet = Column(Text)
    body_text = Column(Text)
    body_html = Column(Text)
    has_attachments = Column(Boolean, default=False)
    is_read = Column(Boolean, default=False)
    is_starred = Column(Boolean, default=False)
    is_important = Column(Boolean, default=False)
    folder = Column(String, default="INBOX")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    account = relationship("EmailAccount", back_populates="emails")
    chunks = relationship("EmailChunk", back_populates="email", cascade="all, delete-orphan")

    __table_args__ = (
        Index('idx_email_sender_date', 'sender_email', 'received_date'),
        Index('idx_email_thread_date', 'thread_id', 'received_date'),
    )