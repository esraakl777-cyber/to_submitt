from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime
from services.db import Base
from config.constants import DEFAULT_MEMBER_STATUS


class User(Base):
    """
    Base User model using SQLAlchemy joined-table inheritance.
    All user types (Member, Trainer, Admin) inherit from this base class.
    Common fields are stored in the 'users' table.
    
    Note: RECEPTION is a role/permission level, not a separate model/table.
    RECEPTION users reuse this User model with limited permissions (check-in only).
    This avoids creating redundant tables while maintaining clean role-based authorization.
    Supported roles: 'member', 'trainer', 'admin', 'reception'
    """
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    role = Column(String(50), nullable=False)  # Discriminator column (includes 'reception')
    full_name = Column(String(100), nullable=False)
    email = Column(String(120), unique=True, nullable=False, index=True)
    phone = Column(String(20), nullable=False)
    status = Column(String(20), nullable=False, default=DEFAULT_MEMBER_STATUS.value)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    # Configure polymorphic inheritance
    __mapper_args__ = {
        "polymorphic_identity": "user",
        "polymorphic_on": role,
        "with_polymorphic": "*",
    }

    # Common methods for all user types
    def is_active(self) -> bool:
        """Check if the user account is active."""
        return self.status == "active"

    def get_role(self) -> str:
        """Get the user's role/type."""
        return self.role

    def can_login(self) -> bool:
        """Check if user can log in (basic permission)."""
        return self.is_active()

    def get_display_name(self) -> str:
        """Get formatted display name. Can be overridden by subclasses."""
        return f"{self.full_name} ({self.role.upper()})"

    def to_dict(self):
        """Convert user to dictionary. Can be extended by subclasses."""
        return {
            "id": self.id,
            "role": self.role,
            "full_name": self.full_name,
            "email": self.email,
            "phone": self.phone,
            "status": self.status,
            "created_at": self.created_at.isoformat() if self.created_at else None,
        }
